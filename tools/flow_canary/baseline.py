#!/usr/bin/env python3
"""Flow canary regression verdict vs a recorded per-reference BASELINE (COORD CANARY GATING RULING 2026-10-25 14:38).

A flow canary detects FLOW REGRESSIONS.  It gates on the reference partition's result vs its recorded baseline (same
die + item), never on an absolute PASS of the reference design: absolute failures of a reference (s81 t12 / KV io_ft
insertion 226-229 vs 250, QC coll_ftm FF hold -136, HBM TKM taps 522) are DESIGN items owned by their lanes.

Metrics, each in the context it was measured in (a GRT-context number is never compared with a routed one):
  grt     ins_tt / ins_ff      post-CTS gate pin-register mean insertion (postcts_gate_{tt,ff}.json), with its bound
          hold_ff_wns / _ep    OT_HOLD_GATE FF WNS + failing endpoints
          overflow             5_1_grt.log final congestion report, total overflow
          drv                  5_1_grt.json max slew + max cap violation counts
  signoff setup_tt_wns, hold_ff_wns / hold_ff_ep, ins_tt / ins_ff (routed pin-register mean + bound), drv (slew + cap)
Tolerances (ruling): insertion 5 ps (distance from the bound when both runs have one, else absolute change), WNS 10 ps,
hold failing endpoints +5 %, overflow 0 new, DRV 0 new.  Flow-correctness stages (lint, LEC, face cover, rc file,
tcl errors ...) that PASSed in the baseline run must still PASS.  A run that reaches less than the baseline (no GRT /
no sign-off) is a REGRESSION unless it stopped at the flow's own design gate (post-CTS insertion gate or structural
hold gate) with that gate's metrics within tolerance: then the later metrics are NOT REACHED (design stop) and listed.

KNOWN CLASSES (FLOW-SHARED-4 2026-10-27, COORD ruling 2): a baseline may record a pre-existing, owned failure class of a
flow stage (`known.lec`: the LEC tool sha it was measured with, max differing points, the allowed cone-unmatched kinds and
the exact gold-only register keys, owner lane).  A current LEC FAIL whose every failing point lies inside that class
(undecided 0, differs <= max, cone kinds and gold-only keys subsets) is KNOWN, not REGRESSED; the kit flow stops at LEC,
so later metrics are NOT REACHED (a known design stop, owner named).  Any point outside the class is REGRESSED.

Verdicts: NO-REGRESSION, REGRESSION, INFO (this run set the baseline; non-gating), NO-BASELINE (no baseline and this run
cannot set one: Tcl crash or no metric at all; it holds rows).

Baseline store: <canary runs root>/baselines/<die>__<item>.json, written once (atomic create); a reference with no
baseline sets it from its first usable completed run (INFO).  Source preference, recorded per context:
'canary-passed-main' (an absolute canary PASS on main), else 'reference-run' (the golden record's sign-off run, sign-off
context) and 'canary-run-info' (the first completed run, GRT context).  Re-baseline only by hand after a reviewed
design change:  baseline.py set --root R --run RUN [--signoff-ref signoff.json --signoff-ref-kind reference-run] --force
"""
import argparse
import glob
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

SCHEMA = "opentallas.flow_canary.baseline.v1"
TOL = {"ins_ps": 5.0, "wns_ps": 10.0, "hold_ep_frac": 0.05, "overflow": 0, "drv": 0}
# stages whose PASS/FAIL is a flow-correctness fact; grt_gate / route / rcx / signoff / vclk_basis are design results or
# reach, judged through the metrics
FLOW_STAGES = ("lint", "sdc_lint", "selrange", "synth", "lec", "face_guard", "face_cover", "reg_fanout", "rc_file",
               "cts", "tcl_errors")
STRUCT_RE = re.compile(r"^OT_HOLD_STRUCTURAL stage=(\w+): FF hold ws (-?[0-9.]+) ps, (\d+) true failing endpoints", re.M)
MEASURED_BAND_RE = re.compile(r"OT_VCLK_MEASURED_HOLD: FF pin-register mean (-?[0-9.]+) outside bound (-?[0-9.]+) \+- ([0-9.]+) "
                              r"\(sign-off band FAIL")
HOLD_RE = re.compile(r"^OT_HOLD_GATE\s+(PASS|FAIL|INFO)\s+FF\s+wns_ps\s+(-?[0-9.]+)\s+endpoints\s+(\d+)", re.M)
GATE_RE = re.compile(r"^OT_POSTCTS_GATE\s+(TT|FF)\b.*?\bmean\s+(-?[0-9.]+)\s+bound\s+(-?[0-9.]+).*?\b(PASS|FAIL)\s*$",
                     re.M)
OVF_RE = re.compile(r"^Total\s+-?\d+\s+-?\d+\s+-?[0-9.]+%\s+(\d+)\s*/\s*(\d+)\s*/\s*(\d+)", re.M)


def jload(p):
    try:
        return json.loads(Path(p).read_text())
    except Exception:
        return None


def read(p):
    try:
        return Path(p).read_text(errors="replace")
    except Exception:
        return ""


def _num(v):
    try:
        return None if v is None else float(v)
    except (TypeError, ValueError):
        return None


def _first(pattern):
    g = sorted(glob.glob(pattern))
    return g[-1] if g else None


# ---------------------------------------------------------------------------------------------------------- metrics
def signoff_metrics(so):
    """sign-off context metrics from a signoff.json (opentallas.signoff.v1)"""
    if not so:
        return {}
    c = so.get("checks") or {}
    cor = so.get("corners") or {}
    pol = so.get("policy") or {}
    m = {}
    s, h = (c.get("setup_tt") or {}), (c.get("hold_ff") or {})
    if _num(s.get("wns_ps")) is not None:
        m["setup_tt_wns"] = _num(s.get("wns_ps"))
    if _num(h.get("wns_ps")) is not None:
        m["hold_ff_wns"] = _num(h.get("wns_ps"))
        ep = _num(h.get("violators"))
        if ep is None:
            ep = _num((cor.get("ff") or {}).get("sdc_nviol_min"))
        if ep is not None:
            m["hold_ff_ep"] = ep
    bound = pol.get("insertion_bound") or {}
    target = _num((c.get("clock") or {}).get("insertion_target_ps"))
    for k in ("tt", "ff"):
        mean = _num(((cor.get(k) or {}).get("insertion_pinflops") or {}).get("mean"))
        if mean is not None:
            m["ins_" + k] = mean
            b = _num(bound.get(k))
            if b is None and k == "tt":
                b = target
            if b is not None:
                m["ins_" + k + "_bound"] = b
    drv = (c.get("drv") or {}).get("by_corner")
    if isinstance(drv, dict) and drv:
        m["drv"] = sum((_num(v.get("slew")) or 0) + (_num(v.get("cap")) or 0) for v in drv.values() if isinstance(v, dict))
    return m


def grt_metrics(kit):
    kit = Path(kit)
    m = {}
    for k in ("tt", "ff"):
        g = jload(kit / f"postcts_gate_{k}.json")
        if g and _num(g.get("pinreg_mean_ps")) is not None:
            m["ins_" + k] = _num(g["pinreg_mean_ps"])
            if _num(g.get("bound_ps")) is not None:
                m["ins_" + k + "_bound"] = _num(g["bound_ps"])
    if "ins_tt" not in m and "ins_ff" not in m:
        for c, mean, bound, _v in GATE_RE.findall(read(kit / "postcts_gate_TT.log") + "\n" + read(kit / "postcts_gate_FF.log")):
            m["ins_" + c.lower()] = float(mean)
            m["ins_" + c.lower() + "_bound"] = float(bound)
    hg = HOLD_RE.findall(read(kit / "hold_gate.log"))
    if hg:
        m["hold_ff_wns"], m["hold_ff_ep"] = float(hg[-1][1]), float(hg[-1][2])
    log = _first(f"{kit}/run/logs/asap7/*/base/5_1_grt.log")
    if log:
        txt = read(log)
        i = txt.rfind("Final congestion report")
        o = OVF_RE.findall(txt[i:] if i >= 0 else txt)
        if o:
            m["overflow"] = float(o[0][2])
    gj = jload(_first(f"{kit}/run/logs/asap7/*/base/5_1_grt.json") or "/nonexistent")
    if gj and any(k in gj for k in ("globalroute__timing__drv__max_slew", "globalroute__timing__drv__max_cap")):
        m["drv"] = (_num(gj.get("globalroute__timing__drv__max_slew")) or 0) + (_num(gj.get("globalroute__timing__drv__max_cap")) or 0)
    return m


def design_stop(kit):
    """the flow stopped itself at a design gate (not a crash): post-CTS insertion gate FAIL or structural hold gate"""
    kit = Path(kit)
    why = []
    if (kit / "FAIL_POSTCTS").is_file():
        why.append("post-CTS insertion gate (FAIL_POSTCTS)")
    hg = HOLD_RE.findall(read(kit / "hold_gate.log"))
    if hg and hg[-1][0] == "FAIL":
        why.append("structural FF hold gate")
    # FLOW-SHARED-6 2026-10-27: kits staged two-mode (OT_HOLD_MM, e.g. HBM since RM37 5b3f0f6b2) run the structural FF
    # hold guard INSIDE the GRT step (tools/orfs_hold_mm.tcl ot_hold_structural_gate) and stop there with
    # 'OT_HOLD_STRUCTURAL stage=grt' before the post-CTS insertion gate runs; no FAIL_POSTCTS marker is written.  That is
    # the same flow-own design gate, so later metrics are NOT REACHED, not 'not measured' REGRESSED.
    log = _first(f"{kit}/run/logs/asap7/*/base/5_1_grt.log")
    st = STRUCT_RE.findall(read(log)) if log else []
    if st:
        why.append("structural FF hold gate at %s (ws %s ps, %s endpoints)" % st[-1])
    # FLOW-HOLD-2 2026-10-29: the measured-frame hold step stops a kit whose FF pin-register mean is outside the sign-off
    # insertion band (the FAIL_POSTCTS band, judged earlier inside GRT) -- the same flow-own design gate.
    mb = MEASURED_BAND_RE.findall(read(log)) if log else []
    if mb:
        why.append("insertion band at measured-frame hold (FF pin-register mean %s vs %s +- %s)" % mb[-1])
    return "; ".join(why)


def lec_summary(kit):
    """the kit LEC receipt (lec/lec.json): verdict, counts, failing-point cone classes and gold-only register keys"""
    d = jload(Path(kit) / "lec" / "lec.json")
    if not d:
        return None
    kinds, keys, xkeys = set(), set(), set()
    for f in d.get("failing") or []:
        k = f.get("cone_unmatched") or []
        kinds.update(k)
        for key in f.get("cone_unmatched_keys") or []:
            (keys if str(key).startswith(("ff:", "pi:", "po:")) else xkeys).add(key)
    lp = Path(kit) / "lec.py"
    sha = None
    if lp.is_file():
        import hashlib
        sha = hashlib.sha256(lp.read_bytes()).hexdigest()
    return dict(verdict=d.get("verdict"), counts=d.get("counts") or {}, kinds=sorted(kinds), gold_only_keys=sorted(keys),
                x_keys=len(xkeys), failing=len(d.get("failing") or []), lec_sha256=sha)


def known_lec(known, lec):
    """(inside, why): is the current LEC result inside the baseline's recorded known class?"""
    if not known or not lec:
        return False, "no known LEC class recorded" if not known else "no lec/lec.json"
    c = lec.get("counts") or {}
    out = []
    if (c.get("undecided") or 0) != 0:
        out.append(f"undecided {c.get('undecided')}")
    if (c.get("differs") or 0) > int(known.get("max_differs") or 0):
        out.append(f"differs {c.get('differs')} > known {known.get('max_differs')}")
    extra_k = sorted(set(lec.get("kinds") or []) - set(known.get("kinds") or []))
    if extra_k:
        out.append(f"cone kinds {extra_k} outside known {known.get('kinds')}")
    extra = sorted(set(lec.get("gold_only_keys") or []) - set(known.get("gold_only_keys") or []))
    if extra:
        out.append(f"{len(extra)} register keys outside the known class (first {extra[:3]})")
    if not (lec.get("failing") or 0) and lec.get("verdict") != "EQUIVALENT":
        out.append(f"verdict {lec.get('verdict')} without failing points")
    if out:
        return False, "; ".join(out)
    return True, (f"known pre-existing LEC class ({known.get('owner')}): differs {c.get('differs')} <= "
                  f"{known.get('max_differs')}, keys {lec.get('gold_only_keys')}")


def run_metrics(run):
    """metrics of one canary run dir (reads the kit files, so it also works for canary.json written before metrics)"""
    run = Path(run)
    meta = jload(run / "canary_meta.json") or {}
    res = jload(run / "canary.json") or {}
    kit = Path(meta.get("kit") or res.get("kit") or (run / "kit"))
    spec = meta.get("spec") or {}
    sop = sorted(glob.glob(f"{kit}/signoff*/signoff.json"), key=os.path.getmtime)
    lec = lec_summary(kit)
    so = jload(sop[-1]) if sop else None
    stages = {k: (v or {}).get("verdict") for k, v in (res.get("stages") or {}).items()}
    return dict(run=str(run), die=spec.get("die") or res.get("die"), item=spec.get("item") or res.get("item"),
                src=meta.get("src_commit") or res.get("src"), verdict=res.get("verdict"),
                contexts={"grt": grt_metrics(kit), "signoff": signoff_metrics(so)}, stages=stages,
                design_stop=design_stop(kit), signoff_path=sop[-1] if sop else None, lec=lec)


# ------------------------------------------------------------------------------------------------------- comparison
def _cmp(ctx, key, b, c, bm, cm):
    """one metric row: verdict REGRESSED / OK"""
    if key in ("ins_tt", "ins_ff"):
        bb, cb = bm.get(key + "_bound"), cm.get(key + "_bound")
        if bb is not None and cb is not None:
            worse = abs(c - cb) - abs(b - bb)
            how = f"|ins-bound| {abs(b - bb):.2f} -> {abs(c - cb):.2f} (tol {TOL['ins_ps']:g})"
        else:
            worse = abs(c - b)
            how = f"change {c - b:+.2f} (tol {TOL['ins_ps']:g}, no bound)"
        bad = worse > TOL["ins_ps"]
    elif key.endswith("_wns"):
        bad = c < b - TOL["wns_ps"]
        how = f"{c - b:+.2f} ps (tol -{TOL['wns_ps']:g})"
    elif key == "hold_ff_ep":
        bad = c > b * (1 + TOL["hold_ep_frac"])
        how = f"{c:g} vs {b:g} (tol +{TOL['hold_ep_frac'] * 100:g} %)"
    else:  # overflow, drv: 0 new
        bad = c > b
        how = f"{c:g} vs {b:g} (0 new)"
    return dict(ctx=ctx, metric=key, base=b, cur=c, verdict="REGRESSED" if bad else "OK", how=how)


def compare(base, cur):
    """(verdict, rows, notes): verdict NO-REGRESSION / REGRESSION of run metrics `cur` vs baseline `base`"""
    rows, notes, bad = [], [], []
    stop = cur.get("design_stop") or ""
    known = (base.get("known") or {}).get("lec")
    lec_known = False
    if known and (cur.get("stages") or {}).get("lec") == "FAIL":
        lec_known, lec_why = known_lec(known, cur.get("lec"))
        if lec_known:
            stop = "; ".join(x for x in (stop, lec_why + " (kit flow stops at LEC)") if x)
        else:
            r = dict(ctx="stage", metric="lec", base=f"known class {known.get('owner')}", cur="FAIL", verdict="REGRESSED",
                     how="outside the known LEC class: " + lec_why)
            rows.append(r)
            bad.append(r)
    compared = 0
    for ctx in ("grt", "signoff"):
        bm = (base.get("contexts") or {}).get(ctx) or {}
        cm = (cur.get("contexts") or {}).get(ctx) or {}
        keys = [k for k in bm if not k.endswith("_bound") and k not in ("from", "src", "run", "kind", "path")]
        for k in keys:
            if bm.get(k) is None:
                continue
            if cm.get(k) is None:
                if stop:      # the flow stopped itself at a design gate; judged by the gate's own metrics below
                    rows.append(dict(ctx=ctx, metric=k, base=bm[k], cur=None, verdict="NOT REACHED",
                                     how="design stop: " + stop))
                else:
                    r = dict(ctx=ctx, metric=k, base=bm[k], cur=None, verdict="REGRESSED",
                             how="not measured; the baseline run measured it")
                    rows.append(r)
                    bad.append(r)
                continue
            r = _cmp(ctx, k, float(bm[k]), float(cm[k]), bm, cm)
            compared += 1
            rows.append(r)
            if r["verdict"] == "REGRESSED":
                bad.append(r)
    for s in FLOW_STAGES:
        b, c = (base.get("stages") or {}).get(s), (cur.get("stages") or {}).get(s)
        if s == "lec" and known:
            if c == "FAIL" and lec_known:
                rows.append(dict(ctx="stage", metric=s, base=b, cur=c, verdict="KNOWN", how=lec_why))
            elif c not in ("PASS", "FAIL"):
                r = dict(ctx="stage", metric=s, base=b, cur=c, verdict="REGRESSED", how="LEC did not run to a verdict")
                rows.append(r)
                bad.append(r)
            continue
        if lec_known and b == "PASS" and c in (None, "NOT RUN", "SKIP", "SKIPPED"):
            rows.append(dict(ctx="stage", metric=s, base=b, cur=c, verdict="NOT REACHED", how="after the known LEC stop"))
            continue
        if b == "PASS" and c not in (None, "PASS"):
            r = dict(ctx="stage", metric=s, base=b, cur=c, verdict="REGRESSED", how="flow stage PASSed in the baseline run")
            rows.append(r)
            bad.append(r)
    if (cur.get("stages") or {}).get("hold_step") == "FAIL":     # FLOW-SHARED-9: never judged as the plain route
        r = dict(ctx="stage", metric="hold_step", base=(base.get("stages") or {}).get("hold_step"), cur="FAIL",
                 verdict="REGRESSED", how="post-route hold step FAILED (KIT/hold_step.json); the plain route is not its result")
        rows.append(r)
        bad.append(r)
    if not compared and not bad and not lec_known:   # a known-class LEC stop reaches no metric by construction
        has_base = any((base.get("contexts") or {}).get(x) for x in ("grt", "signoff"))
        if has_base:
            bad.append(dict(ctx="-", metric="-", verdict="REGRESSED", how="no metric comparable with the baseline"))
            rows.append(bad[-1])
        elif cur.get("verdict") != "PASS":
            bad.append(dict(ctx="-", metric="-", verdict="REGRESSED",
                            how="baseline holds no metrics and this run is no absolute PASS: nothing to compare"))
            rows.append(bad[-1])
    if stop:
        notes.append("design stop: " + stop + " (a DESIGN item of the reference's lane, not a flow regression)")
    return ("REGRESSION" if bad else "NO-REGRESSION"), rows, notes


# ----------------------------------------------------------------------------------------------------------- store
def _safe(s):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", str(s or "none"))


def store_path(root, die, item):
    return Path(root) / "baselines" / f"{_safe(die)}__{_safe(item)}.json"


def load(root, die, item):
    return jload(store_path(root, die, item))


def write(root, rec, force=False):
    """atomic create (never overwrites unless force); returns (written, record now on disk)"""
    p = store_path(root, rec["die"], rec["item"])
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(p.parent), prefix=".tmp_")
    os.fchmod(fd, 0o644)
    with os.fdopen(fd, "w") as f:
        f.write(json.dumps(rec, indent=1) + "\n")
    try:
        if force:
            os.replace(tmp, p)
            return True, rec
        try:
            os.link(tmp, p)
            return True, rec
        except FileExistsError:
            return False, jload(p)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def usable(m):
    """can this completed run set a baseline?  never a Tcl crash; it needs a metric or an absolute canary PASS"""
    if (m.get("stages") or {}).get("tcl_errors") == "FAIL":
        return False, "Tcl errors (flow crash)"
    if any((m.get("contexts") or {}).get(c) for c in ("grt", "signoff")) or m.get("verdict") == "PASS":
        return True, ""
    return False, "no metric measured (flow stopped before GRT)"


def make_record(m, kind, note="", signoff_ref=None, signoff_kind=None, known=None):
    ctx = {}
    for c in ("grt", "signoff"):
        v = dict((m.get("contexts") or {}).get(c) or {})
        if v:
            v["from"] = dict(kind=kind, run=m.get("run"), src=m.get("src"))
        ctx[c] = v
    # the reference run's sign-off record replaces the run's own (preference: canary-passed main > reference run >
    # first run); never for an absolute canary PASS
    if signoff_ref is not None and kind != "canary-passed-main":
        v = signoff_metrics(signoff_ref.get("so"))
        if v:
            v["from"] = dict(kind=signoff_kind or "reference-run", path=signoff_ref.get("path"))
            ctx["signoff"] = v
    return dict(schema=SCHEMA, die=m.get("die"), item=m.get("item"), set_at=time.strftime("%Y-%m-%d %H:%M:%S %Z"),
                source=dict(kind=kind, run=m.get("run"), src=m.get("src"), note=note), verdict=m.get("verdict"),
                contexts=ctx, stages={k: v for k, v in (m.get("stages") or {}).items() if k in FLOW_STAGES},
                tolerances=TOL, **({"known": known} if known else {}))


def golden_ref(spec):
    """the reference run's sign-off record named by the spec golden (local path part of 'source', or inputs copy)"""
    g = (spec or {}).get("golden") or {}
    cands = []
    for tok in re.findall(r"(/srv/\S+?signoff\.json|/srv/\S+?\.json)", g.get("source") or ""):
        cands.append(tok)
    inputs = ((spec or {}).get("vars") or {}).get("inputs")
    if inputs:
        cands.append(str(Path(inputs) / "golden_signoff.json"))
    for p in cands:
        so = jload(p)
        if so and (so.get("checks") or {}):
            return dict(so=so, path=p)
    if g.get("setup_tt_wns") is not None or g.get("hold_ff_wns") is not None:
        checks = {}
        if g.get("setup_tt_wns") is not None:
            checks["setup_tt"] = {"wns_ps": g["setup_tt_wns"]}
        if g.get("hold_ff_wns") is not None:
            checks["hold_ff"] = {"wns_ps": g["hold_ff_wns"]}
        return dict(so={"checks": checks}, path="canaries.json golden (" + (g.get("source") or "")[:120] + ")")
    return None


STALE_SHAS = 3


def identical_other_shas(root, m, bad):
    """{src: run} of the other completed runs of m's die/item at a different source commit whose value of EVERY metric in bad (ctx, metric rows) equals m's"""
    out = {}
    try:
        runs = sorted(glob.glob(str(Path(root) / "*")))
    except Exception:
        return out
    for d in runs:
        if str(d) == str(m.get("run")) or not (Path(d) / "canary.json").is_file() or (jload(Path(d) / "canary.json") or {}).get("die") != m.get("die"):
            continue
        try:
            o = run_metrics(d)
        except Exception:
            continue
        if o.get("item") != m.get("item") or not o.get("src") or o.get("src") == m.get("src") or o["src"] in out:
            continue
        if all(((o.get("contexts") or {}).get(r["ctx"]) or {}).get(r["metric"]) is not None
               and ((o.get("contexts") or {}).get(r["ctx"]) or {}).get(r["metric"]) == ((m.get("contexts") or {}).get(r["ctx"]) or {}).get(r["metric"])
               for r in bad):
            out[o["src"]] = d
    return out


FROZEN_SHAS = 6


def metrics_fresh(run):
    """FLOW-CANARY-R3: True when every kit metric file of the run was written after the run was submitted (canary_meta.json mtime), i.e. this
    run's own flow produced it; False when any is older (copied / reused output of an earlier run: the canary did not really run)."""
    run = Path(run)
    meta = run / "canary_meta.json"
    try:
        t0 = meta.stat().st_mtime_ns
        kit = Path((jload(meta) or {}).get("kit") or (run / "kit"))
    except OSError:
        return True
    files = [kit / "postcts_gate_tt.json", kit / "postcts_gate_ff.json", kit / "hold_gate.log"]
    files += [Path(x) for x in glob.glob(f"{kit}/signoff*/signoff.json")] + [Path(x) for x in glob.glob(f"{kit}/run/logs/asap7/*/base/5_1_grt.*")]
    seen = [f for f in files if f.is_file()]
    return all(f.stat().st_mtime_ns >= t0 for f in seen) if seen else True


def frozen_metrics(root, m, run):
    """FLOW-CANARY-R3: '' or why: this run's metrics are IDENTICAL to those of >= FROZEN_SHAS-1 runs at other source commits AND its metric files
    predate the run (not written by it): the canary is not really running.  Identical numbers from fresh files are a deterministic flow, not this."""
    rows = [dict(ctx=c, metric=k) for c in ("grt", "signoff") for k, v in ((m.get("contexts") or {}).get(c) or {}).items()
            if v is not None and not k.endswith("_bound") and k not in ("from", "src", "run", "kind", "path")]
    if not rows or metrics_fresh(run):
        return ""
    same = identical_other_shas(root, m, rows)
    if len(same) >= FROZEN_SHAS - 1:
        return (f"FROZEN-METRICS: all {len(rows)} metrics identical at {len(same) + 1} source commits ({', '.join(sorted(same)[:4])}) and the "
                "metric files predate this run: the flow did not run; re-run the canary")
    return ""


def flow_not_started(run):
    """CANARY-SPILL-1122 (COORD 22:0x): '' when the physical flow of a generated canary started, else why not.  route.sh prints
    CANARY_FLOW_RC when the flow command returns; a generated run (GENERATED) whose otrun.log has no such line never ran its flow
    (harness / spill / host failure: route_canary.sh 'No such file', exit 127).  No otrun.log or no GENERATED: '' (not judged here)."""
    run = Path(run)
    try:
        log = (run / "otrun.log").read_text(errors="replace")
    except OSError:
        return ""
    if not (run / "GENERATED").exists() or "CANARY_FLOW_RC" in log:
        return ""
    tail = [l for l in log.splitlines() if re.search(r"No such file|Permission denied|RAN on \S+ .*exit \d+|NOT RUN", l)]
    return "the physical flow never started (no CANARY_FLOW_RC in otrun.log)" + (": " + " | ".join(tail[-3:])[:300] if tail else "")


def verdict(run, root, spec=None, seed=True):
    """regression verdict of one COMPLETED canary run: dict(verdict, why, rows, notes, baseline)"""
    nf = flow_not_started(run)
    if nf:
        # an INFRA run is no evidence about the flow: neither a release (RELEASE) nor a REGRESSION; never seeds a baseline
        return dict(verdict="INFRA", why="INFRA: " + nf + "; re-run the canary", rows=[], notes=[], baseline=None,
                    metrics=dict(die=(jload(Path(run) / "canary.json") or {}).get("die"), item=(jload(Path(run) / "canary.json") or {}).get("item")))
    m = run_metrics(run)
    die, item = m["die"], m["item"]
    base = load(root, die, item)
    if base is None:
        ok, why = usable(m)
        if not ok:
            return dict(verdict="NO-BASELINE", why=f"no baseline for {die}/{item} and this run cannot set one: {why}",
                        rows=[], notes=[], baseline=None, metrics=m)
        if m.get("verdict") == "PASS":
            rec = make_record(m, "canary-passed-main", "first completed run of the reference is an absolute canary PASS")
        else:
            rec = make_record(m, "canary-run-info", "no canary-passed main for this reference: first completed run "
                              "sets the GRT context (INFO, non-gating)",
                              signoff_ref=golden_ref(spec or (jload(Path(run) / "canary_meta.json") or {}).get("spec")),
                              signoff_kind="reference-run")
        if seed:
            _, base = write(root, rec)
        else:
            base = rec
    v, rows, notes = compare(base, m)
    bad = [r for r in rows if r["verdict"] == "REGRESSED"]
    src = base.get("source") or {}
    fz = frozen_metrics(root, m, run)
    if fz:
        return dict(verdict="FROZEN-METRICS", why=fz, rows=rows, notes=notes, baseline=base, metrics=m)
    if bad:
        why = "; ".join(f"{r['ctx']} {r['metric']} {r.get('base')} -> {r.get('cur')} {r['how']}" for r in bad[:4])
        # FLOW-CANARY-R2 11-21 (COORD FABLE-FLOW-1240 f): the same numbers at >= STALE_SHAS other source commits are not a regression of any of
        # them, the baseline no longer describes this flow.  An ERROR class (re-baseline with a reviewed baseline.py set --force), never a FAIL.
        same = identical_other_shas(root, m, bad)
        if len(same) >= STALE_SHAS - 1:
            v = "STALE-BASELINE"
            why = (f"STALE-BASELINE: identical {len(bad)} regressed metric(s) at {len(same) + 1} source commits "
                   f"({', '.join(sorted(same)[:4])}); baseline {src.get('kind')} {src.get('run')} is stale, re-baseline. " + why)
    elif src.get("run") == m["run"]:
        # the run that set the baseline (its own contexts compare equal; a reference-run context still counts)
        v, why = "INFO", f"this run set the baseline ({src.get('kind')}{'' if seed else ', dry'}); non-gating"
    else:
        why = f"within tolerance of baseline {src.get('kind')} {src.get('run')}"
    return dict(verdict=v, why=why, rows=rows, notes=notes, baseline=base, metrics=m)


# ------------------------------------------------------------------------------------------------------------- CLI
def cmd_set(a):
    m = run_metrics(a.run)
    ref = None
    if a.signoff_ref:
        so = jload(a.signoff_ref)
        if not so:
            print(f"cannot read {a.signoff_ref}")
            return 2
        ref = dict(so=so, path=a.signoff_ref)
    rec = make_record(m, a.kind, a.note or "", signoff_ref=ref, signoff_kind=a.signoff_ref_kind)
    wrote, on_disk = write(a.root, rec, force=a.force)
    print(("BASELINE SET " if wrote else "BASELINE EXISTS (use --force) ") + str(store_path(a.root, m["die"], m["item"])))
    print(json.dumps(on_disk if not wrote else rec, indent=1)[:3000])
    return 0 if wrote else 1


def cmd_known_lec(a):
    """record (replace) the known pre-existing LEC class of a baseline from one or more completed runs' lec.json"""
    rec = load(a.root, a.die, a.item)
    if rec is None:
        print(f"no baseline {store_path(a.root, a.die, a.item)}")
        return 2
    kinds, keys, mx, runs = set(), set(), 0, []
    for r in a.run:
        m = run_metrics(r)
        lec = m.get("lec")
        if not lec or (lec.get("counts") or {}).get("undecided"):
            print(f"{r}: no decided lec/lec.json")
            return 2
        kinds.update(lec["kinds"]); keys.update(lec["gold_only_keys"])
        mx = max(mx, int((lec.get("counts") or {}).get("differs") or 0))
        runs.append(dict(run=r, src=m.get("src"), counts=lec.get("counts"), lec_sha256=lec.get("lec_sha256"),
                         gold_only_keys=lec["gold_only_keys"]))
    rec.setdefault("known", {})["lec"] = dict(owner=a.owner, note=a.note or "", max_differs=mx, kinds=sorted(kinds),
                                              gold_only_keys=sorted(keys), runs=runs,
                                              set_at=time.strftime("%Y-%m-%d %H:%M:%S %Z"))
    if a.stage_fail:
        rec.setdefault("stages", {})["lec"] = "FAIL"
    write(a.root, rec, force=True)
    print("KNOWN_LEC SET " + str(store_path(a.root, a.die, a.item)))
    print(json.dumps(rec["known"], indent=1)[:3000])
    return 0


def cmd_show(a):
    for p in sorted(glob.glob(f"{a.root}/baselines/*.json")):
        print(p)
        print(json.dumps(jload(p), indent=1)[:2000])
    return 0


def cmd_verdict(a):
    v = verdict(a.run, a.root, seed=not a.dry)
    print(f"CANARY_REGRESSION {v['verdict']} {a.run}: {v['why']}")
    for r in v["rows"]:
        print(f"  {r['verdict']:12s} {r['ctx']:8s} {r['metric']:14s} base {r.get('base')} cur {r.get('cur')}  {r['how']}")
    for n in v["notes"]:
        print("  note:", n)
    return 0 if v["verdict"] in ("NO-REGRESSION", "INFO") else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("set")
    s.add_argument("--root", required=True)
    s.add_argument("--run", required=True)
    s.add_argument("--kind", required=True, choices=("canary-passed-main", "reference-run", "canary-run-info"))
    s.add_argument("--note")
    s.add_argument("--signoff-ref", help="reference run signoff.json: the sign-off context (replaces the run's own)")
    s.add_argument("--signoff-ref-kind", default="reference-run")
    s.add_argument("--force", action="store_true")
    v = sub.add_parser("verdict")
    v.add_argument("--root", required=True)
    v.add_argument("--run", required=True)
    v.add_argument("--dry", action="store_true", help="never write a baseline")
    k = sub.add_parser("known-lec")
    k.add_argument("--root", required=True)
    k.add_argument("--die", required=True)
    k.add_argument("--item", required=True)
    k.add_argument("--run", required=True, action="append", help="completed canary run(s) under the current lec.py")
    k.add_argument("--owner", required=True)
    k.add_argument("--note")
    k.add_argument("--stage-fail", action="store_true", help="record the baseline LEC stage as FAIL (current tool)")
    w = sub.add_parser("show")
    w.add_argument("--root", required=True)
    a = ap.parse_args(argv)
    return dict(set=cmd_set, verdict=cmd_verdict, show=cmd_show, **{"known-lec": cmd_known_lec})[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
