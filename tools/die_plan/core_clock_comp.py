#!/usr/bin/env python3
"""CORE-CLK-COMP (OWNER 2026-12-03): match every hard core's clock-tap offset to its bound Liberty, per corner.

The kit already compensates core insertion: tap_balance.tcl (POST_CTS / GRT) hangs a core clock pin at
target - value, `value` read from core_latency.txt (env OT_CORE_LAT).  That value was typed in the plan, an ETM
MAXIMUM, or absent, so it could be zero or stale.  This module checks it against the bound views and fixes it:

  lib insertion  = the clock pin's min_clock_tree_path / max_clock_tree_path arcs of macros/<view>_{tt,ff}.lib
  STALE          value outside [min - tol, max + tol] at TT              -> replaced
  ETM_MAX        value is the legacy ETM maximum (an extremum, no mean)  -> replaced
  MISSING / ZERO no row (or ~0) while the lib insertion is > threshold   -> row added (generator) / replaced
  OK             a measured / planned value inside the lib bounds        -> kept
  DECLARED       a declared useful-skew lead/lag (core_pin_lead_ps)      -> kept, reported
Replacement = the one offset that minimises the larger of the TT and FF errors: the delay chain that realises it
scales by r = FF/TT, so value = (I_tt + I_ff) / (1 + r) with I = (min + max) / 2; residual = |I_tt - value|.

    python3 core_clock_comp.py KIT_DIR [...]          report only (never fails; exit 0)
    python3 core_clock_comp.py --apply KIT_DIR [...]  rewrite core_latency.{json,txt} (+ _ff) and config.mk of a kit
                                                      that has not run CTS; originals kept as *.precomp
New kits: gen_phys calls kit_pass(): report only by default (core_clock_comp.json, stdout lines, kit_preflight
advisory); gen env OT_CORE_CLOCK_COMP=1 applies it (turning that default on needs a tools/release/tool_ab verdict).
Self-contained (it is copied into kits beside kit_preflight.py).
"""
import argparse
import hashlib
import json
import re
import shutil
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


def one_offset(tt, ff, ratio):
    """(value, residual_tt, residual_ff): the balance value minimising max(|TT error|, |FF error|)."""
    it = sum(tt) / 2.0
    if ff is None:
        return it, 0.0, None
    i_f = sum(ff) / 2.0
    v = (it + i_f) / (1.0 + ratio)
    return v, it - v, i_f - ratio * v


def judge(row, view_pin, ratio=FF_RATIO, tol=TOL_PS, threshold=THRESHOLD_PS):
    """dict(status, value, ...) of one core_latency row (row None = no row) against its lib insertion."""
    tt, ff = view_pin["tt"], view_pin["ff"]
    derived, rt, rf = one_offset(tt, ff, ratio)
    mid = sum(tt) / 2.0
    have = None if row is None else float(row.get("rise_ps", 0.0))
    basis = "" if row is None else str(row.get("basis", ""))
    declared = row is not None and (basis == "declared_lead" or row.get("lead_basis") == "declared_lead"
                                    or row.get("lead_ps"))
    if declared:
        status = "DECLARED"
    elif mid <= threshold:
        status = "OK" if have is None or have <= tt[1] + tol else "STALE"
    elif row is None:
        status = "MISSING"
    elif have <= 0.5:
        status = "ZERO"
    elif basis == "legacy_etm_max_bound" and abs(have - tt[1]) <= 1.0 and abs(have - derived) > tol:
        status = "ETM_MAX"
    elif not tt[0] - tol <= have <= tt[1] + tol:
        status = "STALE"
    else:
        status = "OK"
    fix = status in ("MISSING", "ZERO", "STALE", "ETM_MAX")
    value = round(derived, 2) if fix else have
    ff_mid = None if ff is None else sum(ff) / 2.0
    return dict(status=status, fix=fix, value=value, planned=have, basis=basis or None,
                lib_tt=[round(x, 2) for x in tt], lib_ff=None if ff is None else [round(x, 2) for x in ff],
                derived=round(derived, 2),
                residual_tt=None if value is None else round(mid - value, 1),
                residual_ff=None if value is None or ff_mid is None else round(ff_mid - ratio * value, 1))


def compensate(rows, views, instances=(), ratio=FF_RATIO, tol=TOL_PS, threshold=THRESHOLD_PS):
    """(new rows, findings).  rows = core_latency rows; instances = [(inst, module)] of every placed macro, so a core
    without any row is found (and given one); rows are copied, and only a row that is wrong changes."""
    findings, out, seen = [], [], set()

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
        if vp is None:
            out.append(r)
            continue
        j = judge(r, vp, ratio, tol, threshold)
        record(r["inst"], r.get("module"), r["pin"], view, j)
        if j["fix"]:
            r = dict(r, rise_ps=j["value"], fall_ps=j["value"], basis="lib_one_offset", replaced_ps=j["planned"],
                     replaced_basis=j["basis"], signed=False, release_qualified=False)
            if "corners" in r:
                c = {k: dict(v) for k, v in r["corners"].items()}
                c["tt"].update(mean_ps=j["value"], basis="lib_one_offset")
                c.setdefault("ff", {}).update(mean_ps=round(sum(vp["ff"] or vp["tt"]) / 2.0, 2), basis="lib_mid")
                r["corners"] = c
        out.append(r)
    for inst, module in instances:
        view = views.get(module)
        for pin, vp in sorted((view or {}).get("pins", {}).items()):
            if (inst, pin) in seen or (inst, "*") in seen:
                continue
            j = judge(None, vp, ratio, tol, threshold)
            if j["status"] != "MISSING":
                continue
            record(inst, module, pin, view, j)
            out.append(dict(inst=inst, module=module, pin=pin, rise_ps=j["value"], fall_ps=j["value"], tap="grid",
                            basis="lib_one_offset", signed=False, release_qualified=False, lib=str(view["lib"])))
    return out, findings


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


def write_rows(kit, type_name, target, rows):
    """core_latency.json / .txt (and _ff.txt where the kit carries one) from rows."""
    kit = Path(kit)
    js = kit / "core_latency.json"
    doc = json.loads(js.read_text()) if js.is_file() else dict(type=type_name, edge="rise", target_ps=target)
    doc["rows"] = rows
    txt = kit / "core_latency.txt"
    head = txt.read_text().splitlines(True)[0] if txt.is_file() else BOUND_HEADER
    js.write_text(json.dumps(doc, indent=1) + "\n")
    txt.write_text(head + "".join(f"{r['inst']} {r['pin']} {r['rise_ps']:g} {r['tap']}\n" for r in rows))
    ff = kit / "core_latency_ff.txt"
    if ff.is_file():
        head = ff.read_text().splitlines(True)[0]
        ff.write_text(head + "".join(f"{r['inst']} {r['pin']} {r['corners']['ff']['mean_ps']:g} {r['tap']}\n"
                                     for r in rows if r.get("corners", {}).get("ff")))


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
    _new, findings = compensate(rows, views, instances, kit_ratio(cfg), tol, threshold)
    target = float(cfg.get("OT_TAP_TARGET_PS") or 0) or None
    for f in findings:
        if not active and f["status"] in ("OK", "DECLARED"):
            f.update(status="NOT_APPLIED", fix=True, value=f["derived"])
        if target and f["value"] is not None and f["value"] > target:
            f["over_target_ps"] = round(f["value"] - target, 1)
    have = {f["module"] for f in findings}
    uncovered = sorted(m for m, v in views.items() if m not in have
                       and any(sum(p["tt"]) / 2 > threshold for p in v["pins"].values()))
    flagged = [f for f in findings if f["status"] not in ("OK", "DECLARED")]
    return dict(schema="opentallas.core_clock_comp.v1", kit=str(kit), report_only=True, ot_core_lat=active,
                target_ps=target, cores=len(findings), counts=summary(findings), flagged=len(flagged),
                modules_without_row=uncovered, prects=prects(kit), findings=findings)


def apply(kit, tol=TOL_PS, threshold=THRESHOLD_PS):
    """fix an existing kit in place (before CTS).  Rows are per instance: a module without any row is only reported."""
    kit = Path(kit)
    before = check(kit, tol=tol, threshold=threshold)
    cfg = config(kit)
    js = kit / "core_latency.json"
    if not js.is_file():
        return dict(before, report_only=False, changed=0, note="no core_latency.json: regenerate the kit")
    doc = json.loads(js.read_text())
    new, findings = compensate(doc["rows"], kit_views(kit), (), kit_ratio(cfg), tol, threshold)
    changed = sum(1 for a, b in zip(doc["rows"], new) if a != b)
    inactive = "OT_CORE_LAT" not in cfg and bool(new)
    if changed or inactive:
        for n in ("core_latency.json", "core_latency.txt", "core_latency_ff.txt", "config.mk"):
            if (kit / n).is_file() and not (kit / (n + ".precomp")).exists():
                shutil.copyfile(kit / n, kit / (n + ".precomp"))
        write_rows(kit, doc.get("type"), doc.get("target_ps"), new)
        if inactive:
            with (kit / "config.mk").open("a") as fh:
                fh.write("export OT_CORE_LAT = /work/core_latency.txt\n")
    rec = dict(before, report_only=False, changed=changed, added_ot_core_lat=inactive, findings=findings,
               counts=summary(findings))
    (kit / "core_clock_comp.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def kit_pass(kit, type_name, rows, instances, target, ratio, apply_rows):
    """generator entry (after core_latency_files): -> the rows the kit balances with (unchanged unless apply_rows)."""
    views = kit_views(kit)
    new, findings = compensate(rows, views, instances, ratio)
    if not findings:
        return rows
    counts = summary(findings)
    rec = dict(schema="opentallas.core_clock_comp.v1", kit=str(kit), applied=bool(apply_rows), target_ps=target,
               cores=len(findings), counts=counts, ot_core_lat=bool(new if apply_rows else rows),
               flagged=sum(v for k, v in counts.items() if k not in ("OK", "DECLARED")), modules_without_row=[],
               findings=findings)
    Path(kit, "core_clock_comp.json").write_text(json.dumps(rec, indent=1) + "\n")
    if rec["flagged"]:
        print("\n".join(lines(rec) + [f"  {'APPLIED' if apply_rows else 'REPORT ONLY (OT_CORE_CLOCK_COMP=1 applies)'}"]))
    if not apply_rows or new == rows:
        return rows
    write_rows(kit, type_name, target, new)
    return new


def lines(rec, limit=8):
    out = [f"CORE_CLOCK_COMP {Path(rec['kit']).name}: cores {rec['cores']} {rec['counts']} "
           f"OT_CORE_LAT {'on' if rec['ot_core_lat'] else 'OFF'}"
           + (f"; modules with insertion and no row {rec['modules_without_row']}" if rec["modules_without_row"] else "")]
    pc = rec.get("prects") or {}
    if pc.get("without_latency"):
        out.append(f"  PRECTS_NO_LATENCY {len(pc['without_latency'])} of {pc['early_tap_ports']} early core tap ports "
                   f"have no pre-CTS ideal clock latency ({' '.join(pc['without_latency'][:6])} ...)")
    for f in [f for f in rec["findings"] if f["status"] != "OK" or f.get("over_target_ps")][:limit]:
        out.append(f"  {f['status']} {f['inst']}/{f['pin']} {f['module']} planned {f['planned']} -> {f['value']} "
                   f"lib {f['lib_sha256']} TT {f['lib_tt']} FF {f['lib_ff']} residual TT {f['residual_tt']} "
                   f"FF {f['residual_ff']}" + (f" OVER_TARGET {f['over_target_ps']}" if f.get("over_target_ps") else ""))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kit", nargs="+", type=Path)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--tol", type=float, default=TOL_PS)
    ap.add_argument("--threshold", type=float, default=THRESHOLD_PS)
    ap.add_argument("--json", action="store_true", help="print the full records")
    a = ap.parse_args(argv)
    records = []
    for kit in a.kit:
        if not (kit / "config.mk").is_file():
            print(f"CORE_CLOCK_COMP {kit}: not a kit directory (no config.mk)", file=sys.stderr)
            return 2
        if a.apply and list(kit.glob("run/results/asap7/*/base/4_cts.odb")):
            print(f"CORE_CLOCK_COMP {kit}: 4_cts.odb exists: --apply acts at the next CTS run of this kit", file=sys.stderr)
        rec = apply(kit, a.tol, a.threshold) if a.apply else check(kit, tol=a.tol, threshold=a.threshold)
        records.append(rec)
        if not a.json:
            print("\n".join(lines(rec) + ([f"  APPLIED: {rec['changed']} rows changed"] if a.apply else [])))
    if a.json:
        print(json.dumps(records, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
