#!/usr/bin/env python3
"""CORE-CLK-COMP (OWNER 2026-12-03): REPORT-ONLY check of every hard core's clock-tap value against its bound Liberty.

The kit already compensates core insertion: tap_balance.tcl (POST_CTS / GRT) hangs a core clock pin at
target - value, `value` read from core_latency.txt (env OT_CORE_LAT).  This module reports, per core clock pin and
corner, the value beside the pin's min/max_clock_tree_path arcs of macros/<view>_{tt,ff}.lib:
  FLAGGED  ZERO (value ~0, lib insertion > threshold) / MISSING (placed core with no row) / NOT_ACTIVE (rows but the
           kit does not export OT_CORE_LAT) / PRECTS_NO_LATENCY (early core tap port without pre-CTS ideal latency)
  INFO     DIFFERS (value outside the lib min..max, or equal to the ETM maximum: NOT a defect) / DECLARED / OK
It never writes a value: no lib number (min, mid or max) is a valid tap target (FUND-CLOCK CB-CORE-SPREAD 12-04: each
costs a boundary path).  The offset has to be solved from the four boundary slacks (TT setup and FF hold, into and out
of the core); that solver does not exist yet, so --apply / OT_CORE_CLOCK_COMP=1 refuse.

    python3 core_clock_comp.py KIT_DIR [...]          report only (exit 0)
Self-contained (it is copied into kits beside kit_preflight.py).
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

TOL_PS = 15.0          # slack around the lib's own min..max before a value is called stale
THRESHOLD_PS = 30.0    # lib insertion above this must be compensated
FF_RATIO = 0.81        # = gen_phys.FF_TT_INSERTION_RATIO when the kit binds no OT_VCLK_FF / _TT
MEAN_HEADER = "# inst pin mean_pin_register_insertion_ps tap (TT; corner/source basis in JSON)\n"
BOUND_HEADER = ("# inst pin ETM_MAX_BOUND_ps tap (legacy diagnostic, NOT a mean/SIGNED contract; early-core-tapped pins carry "
                "the plan tap insertion, CORE-TAP-BUDGET)\n")


def _block(text, i):
    depth, j = 1, i
    while depth and j < len(text):
        depth += (text[j] == '{') - (text[j] == '}')
        j += 1
    return text[i:j - 1]


def lib_insertion(path):
    """(cell, {clock pin: (min_ps, max_ps)}) from the clock_tree_path arcs (rise)."""
    text = Path(path).read_text(errors="replace")
    unit = re.search(r'time_unit\s*:\s*"1\s*(ns|ps)"', text)
    k = 1000.0 if unit and unit[1] == "ns" else 1.0
    cell = re.search(r'\bcell\s*\(\s*"?([^"\s)]+)', text)
    out = {}
    for m in re.finditer(r'\bpin\s*\(\s*"?([^")]+?)"?\s*\)\s*\{', text):
        body = _block(text, m.end())
        if "clock_tree_path" not in body:
            continue
        got = {}
        for t in re.finditer(r"\btiming\s*\(\s*\)\s*\{", body):
            arc = _block(body, t.end())
            kind = re.search(r"timing_type\s*:\s*(min|max)_clock_tree_path\s*;", arc)
            val = re.search(r'cell_rise\s*\([^)]*\)\s*\{.*?values\s*\(\s*"\s*([0-9.eE+-]+)', arc, re.S)
            if kind and val:
                got[kind[1]] = float(val[1]) * k
        if got:
            out[m[1]] = (got.get("min", got.get("max")), got.get("max", got.get("min")))
    return (cell[1] if cell else None), out


def kit_views(kit):
    """{module: {pin: {tt: (min,max), ff: (min,max)|None}, '_lib': tt path}} of the kit's macro libraries."""
    out = {}
    libs = sorted(Path(kit, "macros").glob("*.lib"))
    for tt in libs:
        if re.search(r"_(ff|ss)\.lib$", tt.name):
            continue
        cell, pins = lib_insertion(tt)
        if not cell or not pins:
            continue
        stem = re.sub(r"(_tt|_typ)?\.lib$", "", tt.name)
        ff = tt.with_name(stem + "_ff.lib")
        ffp = lib_insertion(ff)[1] if ff.is_file() else {}
        out[cell] = dict(lib=tt, pins={p: dict(tt=v, ff=ffp.get(p)) for p, v in pins.items()})
    return out


def _pin(view, pin):
    p = view["pins"].get(pin) or view["pins"].get(pin.split("[")[0])
    if p is None and pin == "*" and len(view["pins"]) == 1:
        p = next(iter(view["pins"].values()))
    return p


FLAG = ("ZERO", "MISSING", "NOT_ACTIVE")
REFUSE = ("core_clock_comp: apply is refused: no lib value (min / mid / max) is a valid core tap target "
          "(FUND-CLOCK CB-CORE-SPREAD); the offset must be solved from the kit's four boundary slacks and that solver "
          "does not exist yet.  Report-only: run without --apply / OT_CORE_CLOCK_COMP.")


def judge(row, view_pin, ratio=FF_RATIO, tol=TOL_PS, threshold=THRESHOLD_PS):
    """dict(status, planned, lib values, residuals) of one core_latency row (row None = no row)."""
    tt, ff = view_pin["tt"], view_pin["ff"]
    mid = sum(tt) / 2.0
    have = None if row is None else float(row.get("rise_ps", 0.0))
    basis = "" if row is None else str(row.get("basis", ""))
    declared = row is not None and (basis == "declared_lead" or row.get("lead_basis") == "declared_lead"
                                    or row.get("lead_ps"))
    note = None
    if declared:
        status = "DECLARED"
    elif row is None:
        status = "MISSING" if mid > threshold else "OK"
    elif have <= 0.5 and mid > threshold:
        status = "ZERO"
    elif not tt[0] - tol <= have <= tt[1] + tol:
        status, note = "DIFFERS", "below lib min" if have < tt[0] else "above lib max"
    elif basis == "legacy_etm_max_bound" and abs(have - tt[1]) <= 1.0 and have - mid > tol:
        status, note = "DIFFERS", "is the lib max (ETM bound)"
    else:
        status = "OK"
    rnd = lambda x: None if x is None else round(x, 1)
    return dict(status=status, note=note, planned=have, basis=basis or None,
                lib_tt_min_mid_max=[rnd(tt[0]), rnd(mid), rnd(tt[1])],
                lib_ff_min_mid_max=None if ff is None else [rnd(ff[0]), rnd(sum(ff) / 2.0), rnd(ff[1])],
                minus_mid_tt=None if have is None else rnd(have - mid),
                minus_mid_ff=None if have is None or ff is None else rnd(ratio * have - sum(ff) / 2.0))


def assess(rows, views, instances=(), ratio=FF_RATIO, tol=TOL_PS, threshold=THRESHOLD_PS):
    """findings of core_latency rows; instances = [(inst, module)] of every placed macro, so a core without any row is
    found.  Nothing is changed."""
    findings, seen = [], set()

    def view_of(r):
        v = views.get(r.get("module"))
        if v is None and r.get("lib"):
            name = Path(r["lib"]).name
            v = next((x for x in views.values() if x["lib"].name == name), None)
        return v

    def record(inst, module, pin, view, j):
        findings.append(dict(inst=inst, module=module, pin=pin, lib=view["lib"].name,
                             lib_sha256=hashlib.sha256(view["lib"].read_bytes()).hexdigest()[:16], **j))

    for r in rows:
        view = view_of(r)
        vp = None if view is None else _pin(view, r["pin"])
        seen.add((r["inst"], r["pin"]))
        seen.add((r.get("logical_inst"), r["pin"]))
        if vp is not None:
            record(r["inst"], r.get("module"), r["pin"], view, judge(r, vp, ratio, tol, threshold))
    for inst, module in instances:
        view = views.get(module)
        for pin, vp in sorted((view or {}).get("pins", {}).items()):
            if (inst, pin) in seen or (inst, "*") in seen:
                continue
            j = judge(None, vp, ratio, tol, threshold)
            if j["status"] == "MISSING":
                record(inst, module, pin, view, j)
    return findings


def config(kit):
    f = Path(kit, "config.mk")
    out = {}
    if f.is_file():
        for ln in f.read_text().splitlines():
            m = re.match(r"\s*(?:override\s+)?export\s+(\w+)\s*\??=\s*(.*?)\s*$", ln)
            if m:
                out[m[1]] = m[2]
    return out


def kit_ratio(cfg):
    try:
        r = float(cfg["OT_VCLK_FF"]) / float(cfg["OT_VCLK_TT"])
        return r if 0.0 < r <= 1.0 else FF_RATIO
    except (KeyError, ValueError, ZeroDivisionError):
        return FF_RATIO


def summary(findings):
    n = {}
    for f in findings:
        n[f["status"]] = n.get(f["status"], 0) + 1
    return n


def prects(kit):
    """FUND-KVPV 12-03: early core tap ports (core_taps.txt) with / without the pre-CTS ideal network latency of
    prects_estimate.tcl or constraint.sdc.  Without it OpenSTA's ideal mode puts the core pin clock at -I(lib clock tree): placement and
    pre-CTS repair see paths into the core about target-ish ps too tight and paths out of it too loose."""
    kit = Path(kit)
    taps, est = kit / "core_taps.txt", kit / "prects_estimate.tcl"
    if not taps.is_file():
        return dict(early_tap_ports=0, with_latency=0, without_latency=[])
    ports = list(dict.fromkeys(l.split()[0] for l in taps.read_text().splitlines()
                               if l.strip() and not l.startswith("#")))
    given = set()
    for f in (est, kit / "constraint.sdc"):   # network latency = set_clock_latency without -source (FUND-KVPV CONDITION)
        for ln in (f.read_text().splitlines() if f.is_file() else []):
            m = re.match(r"\s*set_clock_latency\s.*\[get_ports\s+\{?([^}\]]*)", ln)
            if m and "-source" not in ln.split():
                given.update(m[1].split())
    return dict(early_tap_ports=len(ports), with_latency=sum(p in given for p in ports),
                without_latency=[p for p in ports if p not in given])


def check(kit, instances=(), tol=TOL_PS, threshold=THRESHOLD_PS):
    """report-only record of one kit directory."""
    kit = Path(kit)
    cfg = config(kit)
    js = kit / "core_latency.json"
    rows = json.loads(js.read_text())["rows"] if js.is_file() else []
    active = "OT_CORE_LAT" in cfg
    views = kit_views(kit)
    findings = assess(rows, views, instances, kit_ratio(cfg), tol, threshold)
    if not active:
        for f in findings:
            if f["status"] != "MISSING" and f["lib_tt_min_mid_max"][1] > threshold:
                f["status"] = "NOT_ACTIVE"
    target = float(cfg.get("OT_TAP_TARGET_PS") or 0) or None
    for f in findings:
        if target and f["planned"] is not None and f["planned"] > target:
            f["over_target_ps"] = round(f["planned"] - target, 1)
    have = {f["module"] for f in findings}
    uncovered = sorted(m for m, v in views.items() if m not in have
                       and any(sum(p["tt"]) / 2 > threshold for p in v["pins"].values()))
    flagged = [f for f in findings if f["status"] in FLAG]
    return dict(schema="opentallas.core_clock_comp.v1", kit=str(kit), report_only=True, ot_core_lat=active,
                target_ps=target, cores=len(findings), counts=summary(findings), flagged=len(flagged),
                modules_without_row=uncovered, prects=prects(kit), findings=findings)


def kit_pass(kit, rows, instances, target, ratio, apply_requested=False):
    """generator entry (after core_latency_files): writes core_clock_comp.json, prints flagged cores; changes nothing."""
    if apply_requested:
        raise ValueError(REFUSE)
    views = kit_views(kit)
    findings = assess(rows, views, instances, ratio)
    if not findings:
        return
    counts = summary(findings)
    rec = dict(schema="opentallas.core_clock_comp.v1", kit=str(kit), report_only=True, target_ps=target,
               cores=len(findings), counts=counts, ot_core_lat=bool(rows),
               flagged=sum(v for k, v in counts.items() if k in FLAG), modules_without_row=[], findings=findings)
    Path(kit, "core_clock_comp.json").write_text(json.dumps(rec, indent=1) + "\n")
    if rec["flagged"]:
        print("\n".join(lines(rec)))


def lines(rec, limit=8):
    out = [f"CORE_CLOCK_COMP {Path(rec['kit']).name}: cores {rec['cores']} {rec['counts']} "
           f"OT_CORE_LAT {'on' if rec['ot_core_lat'] else 'OFF'}"
           + (f"; info: staged libs with insertion and no row (placement not checked) {rec['modules_without_row']}" if rec["modules_without_row"] else "")]
    pc = rec.get("prects") or {}
    if pc.get("without_latency"):
        out.append(f"  PRECTS_NO_LATENCY {len(pc['without_latency'])} of {pc['early_tap_ports']} early core tap ports "
                   f"have no pre-CTS ideal clock latency ({' '.join(pc['without_latency'][:6])} ...)")
    shown = sorted((f for f in rec["findings"] if f["status"] in FLAG + ("DIFFERS", "DECLARED")),
                   key=lambda f: f["status"] not in FLAG)
    for f in shown[:limit]:
        out.append(f"  {'FLAG' if f['status'] in FLAG else 'info'} {f['status']} {f['inst']}/{f['pin']} {f['module']} "
                   f"value {f['planned']}{' (' + f['note'] + ')' if f['note'] else ''} lib {f['lib_sha256']} TT min/mid/max "
                   f"{f['lib_tt_min_mid_max']} FF {f['lib_ff_min_mid_max']} value-mid TT {f['minus_mid_tt']} FF {f['minus_mid_ff']}"
                   + (f" OVER_TARGET {f['over_target_ps']}" if f.get("over_target_ps") else ""))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kit", nargs="+", type=Path)
    ap.add_argument("--apply", action="store_true", help="refused (see module text)")
    ap.add_argument("--tol", type=float, default=TOL_PS)
    ap.add_argument("--threshold", type=float, default=THRESHOLD_PS)
    ap.add_argument("--json", action="store_true", help="print the full records")
    a = ap.parse_args(argv)
    if a.apply:
        print(REFUSE, file=sys.stderr)
        return 3
    records = []
    for kit in a.kit:
        if not (kit / "config.mk").is_file():
            print(f"CORE_CLOCK_COMP {kit}: not a kit directory (no config.mk)", file=sys.stderr)
            return 2
        records.append(check(kit, tol=a.tol, threshold=a.threshold))
        if not a.json:
            print("\n".join(lines(records[-1])))
    if a.json:
        print(json.dumps(records, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
