#!/usr/bin/env python3
"""serdes_arm/run.py: the serdes post-route capture-skew ECO "arm4" as one command (CODEX-R 12-05 recipe, packaged by SERDES-ECO 12-06).

Origin (measured, 12-05/06): serdes__t1__clb45db5be seed (REDESIGN-SERDES t1_breg_b) routed signoff TT -111.04 ps (13 ep) / FF hold -200.43 ps
(2097 ep) / DRC 0.  CODEX-R arm4 on that routed DB, config.mk byte-identical to the seed: 6 capture-clock delay chains + 3165 data pads
(HB4xp67) inserted on the routed DB, only the touched nets re-routed, then the kit's own finish -> TT -32.14 / FF +7.88 / DRC 0.

  run.py --kit KIT --base RESULTS_BASE --first-signoff SIGNOFF_DIR --out OUT [--name N] [--dry-run] [--image IMG] [--threads N]
         [--rt RT_ROOT] [--stage plan|route|all]

  KIT            the seed kit (mounted /work read-only; config.mk, pg_connect.tcl, nomcap/, macros/, signoff.py)
  RESULTS_BASE   <run>/results/asap7/<design>/base with 5_2_route.odb (no fillers), 6_final.spef, ot_clock_taps.json
  SIGNOFF_DIR    the base sign-off (tt/ep_tt.tsv, ff/ep_ff.tsv, tt/libraries.json, tt|ff/session.tcl, tt|ff/sdcdir)
Stages (the first rounds are CODEX-R's arm1 -> preview -> guarded replan, kept in that order):
  r1  arm1_plan from the base endpoint tables -> seat (seat.py) -> insert (capskew_eco_insert.tcl patched by arm_plan.patch_*) -> placed.odb
  pv  preview of r1: retained_rc.py (routed SPEF of untouched nets) + census.py --predict TT and FF on r1/placed.odb -> top100 predictions;
      census.py on the seed DB (all endpoints) for the routed slacks
  r2  guarded_plan(arm1 rows, routed slacks, predictions) -> seat -> insert on the seed 5_2_route.odb -> placed.odb
  rt  route_changed.tcl (native GRT guides for the ripped nets only) -> route.tcl (detailed_route of them; kept wires stay) -> 5_2_route.odb
  fin finish.sh: seed kit's ORFS finish, generate_abstract, signoff.py on the new route
Heavy (docker, hours): run it through ot-run.  Exit codes: 0 every stage ran and the sign-off verdict is SIGNED, 1 ran but not SIGNED,
2 nothing to plan, 3 a step failed.  OUT/RESULT.json records the stage commands.
NOT proven: the arm4 plan used predictions of CODEX-R's arm2 (a different intermediate), this driver uses the preview of its own r1; the
guarded_plan, insert and seat steps are byte-exact reproductions (tests), the preview and route steps were run only by CODEX-R."""
import argparse
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import arm_plan as AP  # noqa: E402

OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
STAGES = ("r1", "pv", "r2", "rt", "fin")


def docker(image, mounts, args, env=None, user=True):
    cmd = ["docker", "run", "--rm", "--network", "none"]
    if user:
        cmd += ["-u", "%d:%d" % (os.getuid(), os.getgid())]
    for k, v in (env or {}).items():
        cmd += ["-e", "%s=%s" % (k, v)]
    for host, cont, ro in mounts:
        cmd += ["-v", "%s:%s%s" % (host, cont, ":ro" if ro else "")]
    return cmd + [image] + list(args)


def build_steps(a):
    """-> ordered [(stage, name, argv | callable)]; argv lists are executed, callables write files (plan/hooks).  Pure: nothing runs here."""
    out, kit, base, so = (Path(x).resolve() for x in (a.out, a.kit, a.base, a.first_signoff))
    img, thr = a.image, str(a.threads)
    tools = Path(a.rt).resolve() / "tools" / "die_plan"
    r1, r2, pv = out / "r1", out / "r2", out / "pv"
    ro = [(str(kit), "/work", True)]
    steps = []

    def ins(d, tag):
        return docker(img, [(str(d), "/out", False), (str(base), "/in", True), (str(kit), "/work", True), (str(tools / "post_route_drv"), "/ro", True)],
                      [OPENROAD, "-no_init", "-threads", "8", "-exit", "/out/insert.tcl"],
                      env=dict(E_IN="/in/5_2_route.odb", E_OUT="/out/placed.odb", E_LIST="/out/plan.tsv", E_DIR="/out", E_PGDIR="/work",
                               E_TAPS="/out/taps.txt"))

    def seat(d):
        return docker(img, [(str(d), "/out", False), (str(base), "/in", True)],
                      [OPENROAD, "-python", "-threads", "4", "-exit", "/out/seat.py", "/in/5_2_route.odb", "/out/plan.tsv", "/out/sites.tsv"])

    steps += [("r1", "plan1", lambda: write_round(a, r1, None)), ("r1", "seat1", seat(r1)), ("r1", "hooks1", lambda: write_hooks(a, r1)),
              ("r1", "insert1", ins(r1, "r1"))]
    steps += [("pv", "retained_spef", [sys.executable, "-I", str(HERE / "retained_rc.py"), str(base / "6_final.spef"), str(r1 / "ripped.txt"),
                                       str(r1 / "retained.spef")])]
    for c in ("tt", "ff"):
        steps.append(("pv", "preview_" + c, [sys.executable, "-I", str(HERE / "census.py"), str(kit), c, str(pv), str(r1), "--predict"]))
        steps.append(("pv", "seed_" + c, [sys.executable, "-I", str(HERE / "census.py"), str(kit), c, str(out / "seed"), str(base)]))
    steps += [("r2", "plan2", lambda: write_round(a, r2, r1)), ("r2", "seat2", seat(r2)), ("r2", "hooks2", lambda: write_hooks(a, r2)),
              ("r2", "insert2", ins(r2, "r2"))]
    guides = docker(img, [(str(r2), "/out", False), (str(base), "/in", True), (str(kit), "/work", True), (str(tools / "post_route_drv"), "/ro", True)],
                    [OPENROAD, "-no_init", "-threads", "12", "-exit", "/out/route_changed.tcl"])
    route = docker(img, [(str(r2), "/out", False), (str(base), "/in", True), (str(kit), "/work", True), (str(tools / "post_route_drv"), "/ro", True)],
                   [OPENROAD, "-no_init", "-threads", "12", "-metrics", "/out/5_2_route.json", "-exit", "/out/route.tcl"],
                   env=dict(X_IN="/out/native_guides.odb", X_OUT="/out/5_2_route.odb", X_DIR="/out", X_THREADS="12"))
    steps += [("rt", "grt", guides), ("rt", "route", route),
              ("fin", "finish", ["bash", str(HERE / "finish.sh"), str(kit), str(out / "fin"), str(r2)])]
    return steps


def write_round(a, d, prev):
    """plan.tsv, taps.txt, libs.tcl of one round into d (prev=None: arm1 plan from the base tables; else the guarded replan from r1's preview)"""
    d.mkdir(parents=True, exist_ok=True)
    so, out, base = Path(a.first_signoff), Path(a.out), Path(a.base)
    rows1 = AP.arm1_plan(so / "tt/ep_tt.tsv", so / "ff/ep_ff.tsv")
    if prev is None:
        rows = rows1
    else:
        seed, pv = out / "seed", out / "pv"
        rows = AP.guarded_plan(rows1, AP.min_slack(seed / "census_tt/paths.tsv", "slack_ps"), AP.min_slack(seed / "census_ff/paths.tsv", "slack_ps"),
                               AP.min_slack(pv / "census_tt/top100.tsv", "slack_ps"), AP.min_slack(pv / "census_ff/top100.tsv", "slack_ps"))
    if not rows:
        raise SystemExit(2)
    (d / "plan.tsv").write_text(AP.plan_text(rows))
    (d / "taps.txt").write_text(AP.taps_text(base / "ot_clock_taps.json"))
    (d / "libs.tcl").write_text(AP.libs_text(so / "tt/libraries.json"))
    for f in ("seat.py", "route_changed.tcl", "route.tcl"):
        (d / f).write_text((HERE / f).read_text())
    # ECO-GUARD 12-06: route.tcl calls ot_eco_detailed_route (iteration cap + FIXED-wire guard); the guard travels beside it
    (d / "eco_drt_guard.tcl").write_text((HERE.parent / "post_route_drv" / "eco_drt_guard.tcl").read_text())


def write_hooks(a, d):
    tools = Path(a.rt).resolve() / "tools" / "die_plan"
    tcl = AP.patch_sites(AP.patch_insert((tools / "post_route_drv" / "capskew_eco_insert.tcl").read_text()))
    AP.check_sites([r.split("\t") for r in (d / "plan.tsv").read_text().splitlines()], d / "sites.tsv")
    (d / "insert.tcl").write_text(tcl)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("kit", "base", "first-signoff", "out"):
        ap.add_argument("--" + k, required=True)
    ap.add_argument("--name", default="serdes_arm")
    ap.add_argument("--image", default="openroad/orfs:asap7lock")
    ap.add_argument("--threads", type=int, default=12)
    ap.add_argument("--rt", default=str(HERE.parent.parent.parent))
    ap.add_argument("--stage", default="all", choices=("plan", "route", "all"))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    steps = build_steps(a)
    if a.stage == "plan":
        steps = [s for s in steps if s[0] == "r1" and s[1] in ("plan1",)]
    elif a.stage == "route":
        steps = [s for s in steps if s[0] in ("r2", "rt")]
    log = []
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for stage, name, act in steps:
        if callable(act):
            log.append(dict(stage=stage, step=name, kind="python"))
            if a.dry_run:
                continue
            try:
                act()
            except SystemExit as e:
                return finish(out, log, e.code if isinstance(e.code, int) else 3, name)
            continue
        log.append(dict(stage=stage, step=name, cmd=" ".join(shlex.quote(c) for c in act)))
        if a.dry_run:
            continue
        for sub in ("r1", "r2", "pv", "seed", "fin"):
            (out / sub).mkdir(exist_ok=True)
        rc = subprocess.call(act, stdout=open(out / (name + ".log"), "w"), stderr=subprocess.STDOUT)
        if rc and name != "finish":
            return finish(out, log, 3, "%s rc %d" % (name, rc))
        if rc and name == "finish":
            return finish(out, log, 1, "finish/sign-off rc %d" % rc)
    return finish(out, log, 0, "dry-run" if a.dry_run else "all stages ran")


def finish(out, log, code, why):
    res = dict(schema="opentallas.serdes_arm.v1", exit=code, why=why, steps=log)
    fin = out / "fin" / "kit"
    odbs = sorted(fin.glob("run/results/asap7/*/base/6_final.odb")) if fin.is_dir() else []
    so = fin / "signoff" / "signoff.json"
    if odbs and so.is_file():          # the shape eco_loop.capskew_fallback adopts (capskew_eco_run.py: so_out/signoff.json + final_routed_db)
        res["final_routed_db"] = str(odbs[-1])
        try:
            rec = json.loads(so.read_text())
            if code == 0 and rec.get("verdict") not in ("SIGNED", "LOCAL_PASS_NEEDS_PARENT"):
                code = res["exit"] = 1
            res["signoff_verdict"] = rec.get("verdict")
        except ValueError:
            pass
        link = out / "so_out"
        if not link.exists():
            os.symlink(so.parent, link)
    (out / "RESULT.json").write_text(json.dumps(res, indent=1) + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
