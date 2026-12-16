#!/usr/bin/env python3
"""dsdv_rebuild_kit.py -- rebuild an old-stack dsdv kit into a current kit: stack13 + exact pads (0.005 um) + narrow RTL defines.

  dsdv_rebuild_kit.py SRC_KIT OUT_KIT --plan PLAN.json [--type T] [--max-layer M9] [--narrow] [--keep-run]
  (also: [--driver run_kit.sh] [--rt RT])  the flow driver run_kit.sh beside OUT_KIT is installed and must be stage-1 safe (step 5)
  dsdv_rebuild_kit.py check KIT [--keep-run]          the result checks only (exit 1 = fail; a kit still carrying stale state fails)

What it does (the steps S81-DSDV-REVIVE did by hand for iq_C, 12-10):
  1 copies SRC_KIT to OUT_KIT.  The run/ tree is NOT copied except the synthesis outputs (1_2_yosys.v / .sdc, 1_synth.sdc): every
    odb of the old kit sits on the old LEF and must not be resumed (the flow then restarts at 1_synth / floorplan, kit_wave decides)
  2 stack13.patch(OUT_KIT, plan taps of type T): config.mk STACK13 block, stack13.lef/.lyt/.lydrc/.rcx.rules, make_tracks / setRC / pdn.tcl
    die pad keepouts for the plan taps AND the kit's own clock/reset pins (exact pads: PAD_SAME_UM 0.005), m8_grant.json -> .pre_stack14
  3 --narrow: VERILOG_DEFINES gets -DOT_S81SL_XS4_NARROW -DOT_S81SL_XS4_RHOP=0 -DOT_S81SL_XS4_PHOP=0 when missing; a define change drops the
    synthesised netlist (1_2_yosys.*) so the flow re-synthesises
  3b strips run-time state the source carried (resume.json, .resume_from, .kit_resume_inputs.json, .kwrs_done.*, .ot-job-*.json, FAIL_*, armed lec_async.* flags, lec/,
    lec_run.log, the old manifest), one "DSDV_REBUILD STRIP" line each; check() refuses a kit that still has any of them
  4 writes OUT_KIT/dsdv_rebuild_manifest.json (source kit, plan sha, every file changed / added / removed vs SRC_KIT with sha256) and runs check()
  5 flow driver: <dir>/gen/run_kit.sh beside the kit.  --driver PATH, else one already beside OUT_KIT, else <rt>/tools/die_plan/run_kit.sh (--rt / env
    OT_TOOLSTALE_RT) is installed beside OUT_KIT.  A driver is stage-1 safe when it has the OT_S1 token or never runs hold_gate.tcl (spelling-independent); a sibling / --driver that is not is refused ("DSDV_REBUILD REFUSE driver", non-zero).  A pre-12-06 driver ran the post-CTS
    hold gate in a stage-1 push (OpenROAD STA segfault, FAIL_POSTCTS, exit 4) and re-armed lec_async (DSDV-PREFLOOR 12-16: c1x_C__t3, lepe_nh_mus_C__t1)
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
# run-time state a source kit carries top-level; a copy keeps it and the flow then skips synthesis (stale resume.json), exits 11 (armed lec_async.*) or refuses
# (FAIL_*).  copy_kit strips it, check() refuses a kit that still has any (DSDV-PREFLOOR 12-16: t3 t4 t6 lepw_mus restarts)
STALE_TOP = re.compile(r"^(resume\.json|\.resume_from|\.kit_resume_inputs\.json|\.kwrs_done\..*|\.ot-job-.*\.json|FAIL_.*|STAGE1_ADVISORY\.log"
                       r"|lec_run\.log|lec_async\.(?!sh$)[^/]*)$")
OLD_MANIFEST = "dsdv_rebuild_manifest.json"          # the source kit's own: dropped on copy, the new one is written last (not stale in check)
STALE_DIRS = {"lec"}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


DRIVER = "run_kit.sh"
S1_TOKEN = "OT_S1"
S1_MSG = "STAGE1-PROFILE stage 1"


def driver_reason(text):
    """-> None when the driver text is stage-1 safe, else the reason.  TEST THE CONTRACT, NOT A SNAPSHOT: the only failing shape is a driver
    that runs hold_gate.tcl and has no OT_S1 token anywhere (the pre-12-06 driver); any stage-1-aware driver carries OT_S1 in whatever
    escaping or message spelling, the same test stage1_resume.stage1_runner uses.  The STAGE1-PROFILE message is informational only."""
    if "hold_gate.tcl" in text and S1_TOKEN not in text:
        return "OT_S1 token (runs hold_gate.tcl with no stage-1 awareness)"
    return None


def driver_rec(p):
    p = Path(p)
    b = p.read_bytes()
    t = b.decode("utf-8", "replace")
    r = driver_reason(t)
    return dict(path=str(p), sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), stage1_ok=r is None, missing=r, stage1_message_seen=S1_MSG in t)


def refuse_driver(rec):
    print("DSDV_REBUILD REFUSE driver %s md5 %s: stale, missing %s" % (rec["path"], rec["md5"], rec["missing"]), file=sys.stderr)
    raise SystemExit(2)


def pick_driver(src, out, driver=None, rt=None):
    """-> (installed rec or None, source parent driver rec or None); refuses a bad --driver / sibling driver before anything is copied"""
    dst = out.parent / DRIVER
    new = None
    if driver:
        new = driver_rec(driver)
    elif dst.is_file():
        new = driver_rec(dst)
    else:
        rt = rt or os.environ.get("OT_TOOLSTALE_RT")
        c = Path(rt) / "tools/die_plan" / DRIVER if rt else None
        if c is not None and c.is_file():
            new = driver_rec(c)
            if not new["stage1_ok"]:
                new = None
    if new and not new["stage1_ok"]:
        refuse_driver(new)
    s = src.parent / DRIVER
    return new, (driver_rec(s) if s.is_file() else None)


def install_driver(new, out):
    dst = out.parent / DRIVER
    if new and Path(new["path"]).resolve() != dst.resolve():
        shutil.copy2(new["path"], dst)
    if new:
        dst.chmod(dst.stat().st_mode | 0o111)
        new.update(installed=str(dst))
        print("DSDV_REBUILD DRIVER installed %s md5 %s" % (dst, new["md5"]), file=sys.stderr)
    return new


def is_stale_top(rel):
    """rel = path relative to the kit: a top-level stale state file or the lec/ dir (and what is under it)"""
    return bool(rel.parts) and ((len(rel.parts) == 1 and STALE_TOP.match(rel.parts[0]) is not None) or rel.parts[0] in STALE_DIRS)


def copy_kit(src, out, keep_run=False, stripped=None):
    src, out = Path(src), Path(out)
    if out.exists():
        raise SystemExit("dsdv_rebuild_kit: refusing an existing %s" % out)
    n = 0
    stripped = stripped if stripped is not None else []
    for p in sorted(src.rglob("*")):
        rel = p.relative_to(src)
        if rel.parts and rel.parts[0] in SKIP_TOP:
            continue
        if is_stale_top(rel) or str(rel) == OLD_MANIFEST:
            if len(rel.parts) == 1 or rel.parts[0] not in STALE_DIRS:
                stripped.append(str(rel))
                print("DSDV_REBUILD STRIP stale state %s" % rel, file=sys.stderr)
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


def stale_state(kit, keep_run=False):
    """-> sorted list of stale items still in the kit: top-level resume/kwrs/ot-job/FAIL/lec_async state, lec/, and (unless keep_run) any run/ file but the synthesis outputs"""
    kit = Path(kit)
    bad = [p.name for p in kit.iterdir() if is_stale_top(Path(p.name))]
    if not keep_run and (kit / "run").is_dir():
        bad += sorted(str(p.relative_to(kit)) for p in (kit / "run").rglob("*") if p.is_file() and not KEEP_RUN.match(str(p.relative_to(kit))))
    return sorted(bad)


def check(kit, keep_run=False):
    """-> (ok, dict): config.mk has a stack13 block; stack13.lef is there; every clock/reset pin of the kit has a pad hook within 5 nm; no stale state (stale_state)"""
    kit = Path(kit)
    r = {"kit": str(kit)}
    r["stale_state"] = stale_state(kit, keep_run)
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
    d = kit.resolve().parent / DRIVER
    r["driver_stage1_ok"] = driver_rec(d)["stage1_ok"] if d.is_file() else None
    r["ok"] = bool(r["driver_stage1_ok"] is not False and not r["stale_state"] and r["config_has_stack13_block"] and r["stack13_lef"] and r["stack13_kit_json"] and r["clock_pins"] and r["pins_without_hook"] == 0
                   and r["pad_hooks"] >= r["clock_pins"])
    return r["ok"], r


def tree_shas(root):
    root = Path(root)
    return {str(p.relative_to(root)): sha(p) for p in sorted(root.rglob("*")) if p.is_file() and "__pycache__" not in p.parts}


def rebuild(src, out, plan, tn=None, max_layer="M9", narrow=False, keep_run=False, driver=None, rt=None):
    src, out = Path(src).resolve(), Path(out).resolve()
    new, srcdrv = pick_driver(src, out, driver, rt)
    tn = tn or src.name
    before = tree_shas(src)
    stripped = []
    ncopied = copy_kit(src, out, keep_run, stripped)
    if new:
        install_driver(new, out)
    if srcdrv and not srcdrv["stage1_ok"] and new:
        print("DSDV_REBUILD DRIVER stale source %s (%s)" % (srcdrv["md5"], srcdrv["missing"]), file=sys.stderr)
    taps = S13.plan_taps(plan, tn)
    rec = S13.patch(out, taps, max_layer)
    narrow_changed, defines = (set_narrow(out) if narrow else (False, None))
    after = tree_shas(out)
    changed = sorted(k for k in after if k in before and after[k] != before[k])
    added = sorted(k for k in after if k not in before)
    removed = sorted(k for k in before if k not in after and not k.startswith("run/") and k not in stripped)
    ok, chk = check(out, keep_run)
    man = dict(schema="dsdv_rebuild_kit.v1", source_kit=str(src), out_kit=str(out), type=tn, plan=str(plan), plan_sha256=sha(plan),
               max_routing_layer=max_layer, copied_files=ncopied, plan_taps=len(taps), stack13=dict(clock_taps=rec["clock_taps"], reset_pin_pads=rec["reset_pin_pads"]),
               narrow_requested=narrow, narrow_defines_added=narrow_changed, verilog_defines=defines,
               driver=dict(installed=new, source=srcdrv), stripped_stale=stripped, changed=changed, added=added, removed_outside_run=removed, run_tree="kept" if keep_run else "synthesis outputs only", check=chk)
    (out / "dsdv_rebuild_manifest.json").write_text(json.dumps(man, indent=1) + "\n")
    return ok, man


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if a and a[0] == "check":
        ok, r = check(a[1], "--keep-run" in a[2:])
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
    ap.add_argument("--driver")
    ap.add_argument("--rt")
    n = ap.parse_args(a)
    ok, man = rebuild(n.src, n.out, n.plan, n.type, n.max_layer, n.narrow, n.keep_run, n.driver, n.rt)
    c = man["check"]
    print("DSDV_REBUILD %s %s: changed %d added %d; stack13 block %s lef %s; pad hooks %s clock pins %s without hook %s" % (
        "PASS" if ok else "FAIL", n.out, len(man["changed"]), len(man["added"]), c["config_has_stack13_block"], c["stack13_lef"],
        c["pad_hooks"], c["clock_pins"], c["pins_without_hook"]))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
