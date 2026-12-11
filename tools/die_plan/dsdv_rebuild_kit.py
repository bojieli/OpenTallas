#!/usr/bin/env python3
"""dsdv_rebuild_kit.py -- rebuild an old-stack dsdv kit into a current kit: stack13 + exact pads (0.005 um) + narrow RTL defines.

  dsdv_rebuild_kit.py SRC_KIT OUT_KIT --plan PLAN.json [--type T] [--max-layer M9] [--narrow] [--keep-run]
  dsdv_rebuild_kit.py check KIT                       the result checks only (exit 1 = fail)

What it does (the steps S81-DSDV-REVIVE did by hand for iq_C, 12-10):
  1 copies SRC_KIT to OUT_KIT.  The run/ tree is NOT copied except the synthesis outputs (1_2_yosys.v / .sdc, 1_synth.sdc): every
    odb of the old kit sits on the old LEF and must not be resumed (the flow then restarts at 1_synth / floorplan, kit_wave decides)
  2 stack13.patch(OUT_KIT, plan taps of type T): config.mk STACK13 block, stack13.lef/.lyt/.lydrc/.rcx.rules, make_tracks / setRC / pdn.tcl
    die pad keepouts for the plan taps AND the kit's own clock/reset pins (exact pads: PAD_SAME_UM 0.005), m8_grant.json -> .pre_stack14
  3 --narrow: VERILOG_DEFINES gets -DOT_S81SL_XS4_NARROW -DOT_S81SL_XS4_RHOP=0 -DOT_S81SL_XS4_PHOP=0 when missing; a define change drops the
    synthesised netlist (1_2_yosys.*) so the flow re-synthesises
  4 writes OUT_KIT/dsdv_rebuild_manifest.json (source kit, plan sha, every file changed / added / removed vs SRC_KIT with sha256) and runs check()
Not done here: 1_synth.odb on the new LEF is made by the flow (kit_wave / make do-1_synth), not by this script."""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stack13 as S13  # noqa: E402

NARROW_DEFINES = ["-DOT_S81SL_XS4_NARROW", "-DOT_S81SL_XS4_RHOP=0", "-DOT_S81SL_XS4_PHOP=0"]
KEEP_RUN = re.compile(r"^(run/results/[^/]+/[^/]+/[^/]+/(1_2_yosys\.v|1_2_yosys\.sdc|1_synth\.sdc|1_2_yosys_native_metadata\.json))$")
SKIP_TOP = {"__pycache__"}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def copy_kit(src, out, keep_run=False):
    src, out = Path(src), Path(out)
    if out.exists():
        raise SystemExit("dsdv_rebuild_kit: refusing an existing %s" % out)
    n = 0
    for p in sorted(src.rglob("*")):
        rel = p.relative_to(src)
        if rel.parts and rel.parts[0] in SKIP_TOP:
            continue
        if rel.parts and rel.parts[0] == "run" and not keep_run and not (p.is_file() and KEEP_RUN.match(str(rel))):
            continue
        t = out / rel
        if p.is_dir():
            t.mkdir(parents=True, exist_ok=True)
        elif p.is_file():
            t.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, t)
            n += 1
    return n


def set_narrow(kit):
    """-> (changed, defines): add the three narrow defines to config.mk's VERILOG_DEFINES line when missing"""
    cfg = Path(kit, "config.mk")
    text = cfg.read_text()
    m = re.search(r"(?m)^(export VERILOG_DEFINES\s*=)(.*)$", text)
    if not m:
        raise ValueError("dsdv_rebuild_kit: config.mk has no 'export VERILOG_DEFINES ='")
    have = m.group(2).split()
    add = [d for d in NARROW_DEFINES if d.split("=")[0] not in [h.split("=")[0] for h in have]]
    if not add:
        return False, have
    new = m.group(1) + m.group(2) + " " + " ".join(add)
    st = os.stat(cfg)
    cfg.write_text(text[:m.start()] + new + text[m.end():])
    os.utime(cfg, (st.st_atime, st.st_mtime))
    for p in Path(kit).glob("run/results/*/*/base/1_2_yosys.*"):      # the netlist was made with the old defines: re-synthesise
        p.unlink()
    return True, have + add


def check(kit):
    """-> (ok, dict): config.mk has a stack13 block; stack13.lef is there; every clock/reset pin of the kit has a pad hook within 5 nm"""
    kit = Path(kit)
    r = {"kit": str(kit)}
    cfg = (kit / "config.mk").read_text() if (kit / "config.mk").is_file() else ""
    r["config_has_stack13_block"] = "# STACK13 BEGIN" in cfg and "TECH_LEF = /work/stack13.lef" in cfg
    r["stack13_lef"] = (kit / "stack13.lef").is_file()
    r["stack13_kit_json"] = (kit / "stack13_kit.json").is_file()
    r["pad_hooks"] = r["clock_pins"] = r["pins_without_hook"] = None
    if r["stack13_kit_json"]:
        rec = json.loads((kit / "stack13_kit.json").read_text())
        taps = [tuple(t) for t in rec.get("taps", [])]
        pins = S13.clock_pin_points(kit, None) + S13.reset_pin_points(kit, None)
        miss = [p for p in pins if not any(abs(p[0] - a) < S13.PAD_SAME_UM and abs(p[1] - b) < S13.PAD_SAME_UM for a, b in taps)]
        r.update(pad_hooks=len(taps), clock_pins=len(pins), pins_without_hook=len(miss), first_missing=miss[:5])
    r["ok"] = bool(r["config_has_stack13_block"] and r["stack13_lef"] and r["stack13_kit_json"] and r["clock_pins"] and r["pins_without_hook"] == 0
                   and r["pad_hooks"] >= r["clock_pins"])
    return r["ok"], r


def tree_shas(root):
    root = Path(root)
    return {str(p.relative_to(root)): sha(p) for p in sorted(root.rglob("*")) if p.is_file() and "__pycache__" not in p.parts}


def rebuild(src, out, plan, tn=None, max_layer="M9", narrow=False, keep_run=False):
    src, out = Path(src).resolve(), Path(out).resolve()
    tn = tn or src.name
    before = tree_shas(src)
    ncopied = copy_kit(src, out, keep_run)
    taps = S13.plan_taps(plan, tn)
    rec = S13.patch(out, taps, max_layer)
    narrow_changed, defines = (set_narrow(out) if narrow else (False, None))
    after = tree_shas(out)
    changed = sorted(k for k in after if k in before and after[k] != before[k])
    added = sorted(k for k in after if k not in before)
    removed = sorted(k for k in before if k not in after and not k.startswith("run/"))
    ok, chk = check(out)
    man = dict(schema="dsdv_rebuild_kit.v1", source_kit=str(src), out_kit=str(out), type=tn, plan=str(plan), plan_sha256=sha(plan),
               max_routing_layer=max_layer, copied_files=ncopied, plan_taps=len(taps), stack13=dict(clock_taps=rec["clock_taps"], reset_pin_pads=rec["reset_pin_pads"]),
               narrow_requested=narrow, narrow_defines_added=narrow_changed, verilog_defines=defines,
               changed=changed, added=added, removed_outside_run=removed, run_tree="kept" if keep_run else "synthesis outputs only", check=chk)
    (out / "dsdv_rebuild_manifest.json").write_text(json.dumps(man, indent=1) + "\n")
    return ok, man


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if a and a[0] == "check":
        ok, r = check(a[1])
        print("DSDV_REBUILD_CHECK %s %s" % ("PASS" if ok else "FAIL", json.dumps(r)))
        return 0 if ok else 1
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--type")
    ap.add_argument("--max-layer", default="M9")
    ap.add_argument("--narrow", action="store_true")
    ap.add_argument("--keep-run", action="store_true")
    n = ap.parse_args(a)
    ok, man = rebuild(n.src, n.out, n.plan, n.type, n.max_layer, n.narrow, n.keep_run)
    c = man["check"]
    print("DSDV_REBUILD %s %s: changed %d added %d; stack13 block %s lef %s; pad hooks %s clock pins %s without hook %s" % (
        "PASS" if ok else "FAIL", n.out, len(man["changed"]), len(man["added"]), c["config_has_stack13_block"], c["stack13_lef"],
        c["pad_hooks"], c["clock_pins"], c["pins_without_hook"]))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
