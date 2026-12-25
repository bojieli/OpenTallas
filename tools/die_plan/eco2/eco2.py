#!/usr/bin/env python3
"""eco2.py -- incremental post-route timing ECO engine (TOOL-ECO 2026-11-29; FABLE-INFRA-GAPS G5 / TOOL-ECO2).

OWNER via COORD 11-29: "build tooling the way commercial tools work" (PrimeTime/Tempus ECO): start from the ROUTED
checkpoint, fix timing in one STA-driven session on the sign-off's own corners, route only what changed, re-extract,
re-sign, loop.  This is a second ENGINE of eco_loop.py (KW-ECO-1), not a second loop: eligibility, near-miss rule,
stage_so (sign-off bundle), metrics / better / improved / no_gain, the kit's own GOAL=post or abstract + signoff.py
sign-off and the record schema are eco_loop's.  What differs is one iteration:

  eco_loop iterate():  t<N> pass (TT setup: GRT session + route-keep rip + full-die DRT + finish + sign-off) then
                       b<N> pass (FF hold: the same again) -> two DRT runs, measured 1.2 .. 27 h per type
  eco2 iterate():      ONE OpenROAD session on the routed DB, BOTH corners (TT setup + FF hold, routed RCX SPEF, golden
                       SDC, uncertainty setup 0 / hold 25) with moves in rising order of disturbance
                       vt -> vtpath -> size -> hold (setup-guarded) -> buf, stopping at the first phase that meets the target;
                       VT-only = no reroute; otherwise only the ECO's dirty nets are ripped and re-routed (GRT
                       set_nets_to_route + DRT with every other net kept); clock network frozen (clk_freeze.tcl);
                       every change written to eco_changes.jsonl (opentallas.eco_change.v1, LEC guidance)
                       -> odb_short_scan of the routed DB (net-to-net metal overlap on the database geometry; a hit = dirty route)
                       -> ORFS do-5_3_fillcell / do-5_route / do-finish (fill + RCX) -> clk_freeze_check.sh (blocking)
                       -> the kit's unchanged sign-off.

  eco2.py run KIT [--max-iter N] [--vt lvt|lvt+slvt] [--mem GB] [--cpus N] [--root DIR]   (heavy: through ot-run)
  eco2.py plan KIT                                                      eligibility + near miss, no run
Opt-in from eco_loop / signoff_chain late ECO: OT_ECO_ENGINE=eco2.  Gates unchanged (R-MINIMAL: DRC 0, TT setup
>= -42 ps, FF hold >= 0 on the kit's own sign-off).
"""
import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
# OT_ECO2_DIE_PLAN: the tools/die_plan whose eco_loop.py (rules, sign-off bundle) this engine uses; default its own tree
DIE_PLAN = Path(os.environ.get("OT_ECO2_DIE_PLAN") or HERE.parent)
sys.path.insert(0, str(DIE_PLAN))
import eco_loop as EL  # noqa: E402

SCHEMA = "opentallas.eco2.v1"
RUN_SH = HERE / "eco2_run.sh"
PHASES = ("vt", "vtpath", "size", "hold", "buf")
FINISH_TARGETS = "do-5_3_fillcell do-5_route do-5_route.sdc do-finish"
CLK_FILES = ("clk_freeze.tcl", "clk_dump_db.tcl", "clk_geom_diff.py", "clk_freeze_check.sh")
# run/ is copied without the big stage DBs: the session reads the seed read-only from the source dir
RUN_EXCLUDE = ("*.odb", "*.spef", "*.gds", "*.gds.gz", "*.def", "*.def.gz", "*.v.gz", "*.rcx*.spef", "6_final.*", "6_1_fill.*")


def base_of(d):
    bs = sorted((Path(d) / "run" / "results" / "asap7").glob("*/base"))
    if len(bs) != 1:
        raise ValueError(f"{d}: want exactly one run/results/asap7/*/base, found {len(bs)}")
    return bs[0]


def golden_sdc(d):
    p = Path(d) / "signoff" / "tt" / "sdcdir" / "golden.sdc"
    return p if p.is_file() else None


def stage(src, d, so, run=subprocess.call):
    """the iteration dir: src kit / previous iteration minus big DBs and earlier ECO roots, + clock-check tools.
    -> list of commands run"""
    d = Path(d)
    if d.exists():
        raise ValueError(f"{d} exists (never relaunch into an ECO dir)")
    d.mkdir(parents=True)
    ex = ["--exclude", "/eco_[0-9]*", "--exclude", "/eco_retry_*", "--exclude", "/eco2_*", "--exclude", "/signoff_eco_*", "--exclude", "/lec_routed_*",
          "--exclude", "/lec_async.*", "--exclude", ".ot-run-spill-copy", "--exclude", "/x[0-9]*"]
    for e in RUN_EXCLUDE:
        ex += ["--exclude", "/run/**/" + e]
    # no owner/group transfer: inside the ECO job a source gid with no mapping makes chgrp fail EINVAL -> rsync rc 23
    cmd = ["rsync", "-a", "--no-owner", "--no-group"] + ex + [str(Path(src)) + "/", str(d) + "/"]
    rc = run(cmd)
    if rc:
        raise RuntimeError(f"stage rsync rc {rc}")
    subprocess.call(["chmod", "-R", "u+w", str(d)])
    for f in CLK_FILES:
        s = Path(so) / "tools" / "die_plan" / f
        if s.is_file():
            dst = d / f
            if dst.exists() or dst.is_symlink():
                dst.unlink()
            shutil.copy2(s, dst)
    return [" ".join(map(shlex.quote, cmd))]


def finish_sh(d, cpus, mem, image, dk):
    """ORFS fill + 5_route + finish (RCX, 6_final.*) in the iteration dir, with the kit's own config.mk.
    Kit IR (ORFS 6_report PDNSim) is not run, as in the kit flows' own finish (their 6_report logs: "IR drop analysis
    ... skipped because PWR_NETS_VOLTAGES is undefined"); it is no sign-off input and the ECO leaves the PG geometry
    untouched.  OT_ECO2_KIT_IR=1 keeps the platform's PWR/GND_NETS_VOLTAGES."""
    ir = "" if os.environ.get("OT_ECO2_KIT_IR") == "1" else "PWR_NETS_VOLTAGES= GND_NETS_VOLTAGES= "
    return ["bash", "-c",
            f'{dk} run --rm --name eco2-fin-$$ --cpus={cpus} --memory={mem}g --memory-swap={mem}g -v {shlex.quote(str(d))}:/work '
            f'-w /OpenROAD-flow-scripts/flow {image} bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; '
            f'make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES={cpus} {ir}{FINISH_TARGETS}; rc=\\$?; '
            f'chown -R {os.getuid()}:{os.getgid()} /work; exit \\$rc" > {shlex.quote(str(d))}/run_eco2_finish.log 2>&1']


# the kit copies gen_phys gives every kit for its post-route abstract / merged-GDS DRC step (merged_gds_drc imports
# abstract_exact)
MGD_FILES = ("abstract_exact.py", "abstract_detail.py", "kvpc_exact_m45.py", "merged_gds_drc.py", "merged_gds_drc_pya.py",
             "merged_net_witness.py", "merged_net_witness_odb.py", "view_sources.py")   # COREGDS-R2: the witness modules too (h10 pv0c1de895 "skipped")


def mgd_sh(d, so, cpus, mem, image, dk):
    """merged_gds_drc.py kit --kit /work --local in the ORFS image (the kit's own copy, else the sign-off bundle's)"""
    for f in MGD_FILES:
        if (Path(d) / f).is_file():
            continue
        for src in (Path(so) / "tools" / "die_plan" / f, DIE_PLAN / f):
            if src.is_file():
                shutil.copy2(src, Path(d) / f)
                break
    return ["bash", "-c",
            f'{dk} run --rm --name eco2-mgd-$$ --cpus={cpus} --memory={mem}g --memory-swap={mem}g -v {shlex.quote(str(d))}:/work '
            f'{image} bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; python3 -I /work/merged_gds_drc.py kit --kit /work '
            f'--local; rc=\\$?; chown -R {os.getuid()}:{os.getgid()} /work/merged_gds_drc; exit \\$rc" > {shlex.quote(str(d))}/merged_gds_drc.log 2>&1']


def short_scan(d, step, mem, image, dk):
    """ECO-SHORT 12-05: metal overlap between different nets in the database the session's router WROTE (5_2_route.odb), from
    the database geometry (tools/die_plan/odb_short_scan.py), not from the router's marker count: DRT re-routes FIXED nets in
    its own model from its first NEARDRC iteration on and never writes them back, so its "violations = 0" need not describe
    the database (sle_hc0 pvcaa93304 c72dabec9742: 6 real M2 clock-leaf / data shorts under a zero count).
    -> the scan summary (base/eco2_short_scan.json), or {"status": "NOT_RUN", ...}: a scan that did not run never reads as
    zero and never fails the ECO (the sign-off's route binding measures again).  OT_ECO2_SHORT_SCAN=0 skips it."""
    if os.environ.get("OT_ECO2_SHORT_SCAN") == "0":
        return dict(status="NOT_RUN", reason="OT_ECO2_SHORT_SCAN=0")
    src = DIE_PLAN / "odb_short_scan.py"
    if not src.is_file():
        return dict(status="NOT_RUN", reason=f"{src} missing")
    b = base_of(d)
    tools = Path(d) / "eco2_tools"
    tools.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, tools / src.name)
    out = b / "eco2_short_scan.json"
    if out.exists():
        out.unlink()
    rc = step("short_scan", ["bash", "-c",
                             f'{dk} run --rm --name eco2-scan-$$ --network none --cpus=2 --memory={mem}g --memory-swap={mem}g -u {os.getuid()}:{os.getgid()} '
                             f'-v {shlex.quote(str(b))}:/b -v {shlex.quote(str(tools))}:/t:ro '
                             f'-e OT_SHORT_SCAN_ARGS="/b/5_2_route.odb --out /b/eco2_short_scan.json" {image} bash -lc '
                             f'"source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -python -exit /t/odb_short_scan.py" '
                             f'> {shlex.quote(str(Path(d) / "eco2_short_scan.log"))} 2>&1'])
    try:
        r = json.loads(out.read_text())
    except (OSError, ValueError):
        return dict(status="NOT_RUN", reason=f"odb_short_scan rc {rc}, no report (eco2_short_scan.log)")
    return dict(status="SCANNED", shorts=int(r.get("shorts") or 0), pairs=int(r.get("short_pairs") or 0),
                macro_overlaps=int(r.get("macro_overlaps") or 0), fixed_wired=(r.get("stats") or {}).get("fixed_wired"),
                first=[f"{x['layer']} {x['a']} | {x['b']} @ {x['bbox_um']}" for x in (r.get("sites") or [])[:6]], report=str(out))


def refresh_route_record(d, image=None, docker=None):
    """the sign-off reads DRC / antenna from ORFS run/logs/.../5_2_route.json (else reports/.../5_route_drc.rpt); the staged
    copies describe the SEED route.  After an eco2 re-route they are replaced by this route's own DRT report and counts
    (the old ones kept as *.seed beside them)."""
    b = base_of(d)
    nick = b.parent.name
    r = read_result(d)
    lg = Path(d) / "run" / "logs" / "asap7" / nick / "base" / "5_2_route.json"
    rp = Path(d) / "run" / "reports" / "asap7" / nick / "base" / "5_route_drc.rpt"
    lg.parent.mkdir(parents=True, exist_ok=True)
    rp.parent.mkdir(parents=True, exist_ok=True)
    m = {}
    if lg.is_file():
        m = json.loads(lg.read_text())
        os.replace(lg, lg.with_name(lg.name + ".seed"))
    m.update({"detailedroute__route__drc_errors": int(r["drvs"]), "detailedroute__antenna__violating__nets": int(r["antenna_nets"]),
              "eco2__rerouted_nets": int(r.get("rerouted_nets") or 0)})
    lg.write_text(json.dumps(m, indent=2) + "\n")
    if rp.is_file():
        os.replace(rp, rp.with_name(rp.name + ".seed"))
    src = b / "eco2_drc.rpt"
    rp.write_text(src.read_text() if src.is_file() else "")
    # route binding: name the database this session's router wrote, with its report and log; without a log there is no receipt
    log = next((p for p in (Path(d) / "eco2.log", b / "eco2.log") if p.is_file()), None)
    if (b / "5_2_route.odb").is_file() and log is not None:
        try:
            import route_bind as RB
            RB.router_receipt(b / "5_2_route.odb", rp, "eco2 incremental route", log, antenna=int(r["antenna_nets"]), drc=int(r["drvs"]),
                              obstructions=RB.obstruction_count(b / "5_2_route.odb", image or os.environ.get("OT_ORFS_IMAGE", "openroad/orfs:asap7lock"),
                                                              docker=docker))
        except Exception as exc:  # noqa: BLE001 - the sign-off then measures by itself; never an ECO error
            print(f"ECO2_ROUTE_BIND no receipt: {type(exc).__name__}: {exc}", flush=True)
    return dict(json=str(lg), drc_rpt=str(rp), drc=int(r["drvs"]), antenna_nets=int(r["antenna_nets"]))


def _tail(p, n=200):
    try:
        return Path(p).read_text(errors="replace").splitlines()[-n:]
    except OSError:
        return []


def read_result(d):
    p = base_of(d) / "eco2_result.json"
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return None


def vt_kit(d, vt):
    """make the iteration's config.mk a multi-VT one after a VT session on an RVT kit: the finish needs the VT fillers
    (DPL-0050 "No fillers found for SLVTN") and finish + sign-off need the VT libraries, flip-flops included (the vtpath
    phase swaps them too).  A kit already generated multi-VT is left alone.  -> True when lines were appended"""
    cfg = Path(d) / "config.mk"
    if not vt or not cfg.is_file() or re.search(r"^export OT_MULTIVT\s*=", cfg.read_text(), re.M):
        return False
    sys.path.insert(0, str(DIE_PLAN))
    import multivt
    import nomcap
    vts = multivt.parse(vt)
    use_nomcap = "/work/nomcap" in cfg.read_text() and nomcap.enabled()
    lines = multivt.stage(d, vts, env=dict(os.environ, OT_NOMCAP="1" if use_nomcap else "0"))
    if not use_nomcap:
        lines = multivt.config_mk_lines(vts, None)
        (Path(d) / multivt.PLATFORM_TCL).write_text(multivt.platform_tcl())
    for corner, key in multivt.CORNER_KEY:
        for v in vts:
            name = nomcap.SOURCES["SEQ"].format(vt=v, c=corner)
            path = "/work/nomcap/" + nomcap.out_name(name) if use_nomcap else f"$(PLATFORM_DIR)/lib/NLDM/{Path(name).name}"
            lines.insert(-1, f"export {key}_NLDM_LIB_FILES += {path}")
    with open(cfg, "a") as fh:
        fh.write("\n" + "\n".join(lines) + "\n")
    return True


def iterate(n, src, root, kit, runner, so, mem, cpus, run=subprocess.call, image=EL.IMAGE, prev=None, vt="",
            phases=PHASES, env_extra=None):
    """one eco2 iteration from routed dir src into root/x<n> -> iteration record (eco_loop iteration shape)"""
    d = Path(root) / f"x{n}"
    t0 = time.time()
    it = dict(n=n, dir=str(d), source=str(src), mode="eco2", engine="eco2", variant="+".join(phases), started=t0,
              commands=[], rc={}, pass_dirs=[str(d)], vt=vt or None)
    eimg = EL.kit_image(kit, image)   # P-ECO-IMAGE-NOT-KIT-IMAGE: session/finish/clock/abstract/mgd in the kit's image
    it["image"] = eimg

    def end(status, reason=""):
        it.update(status=status, reason=reason, finished=time.time(), wall_s=round(time.time() - t0, 1))
        return it

    def step(name, cmd, **kw):
        it["commands"].append(" ".join(shlex.quote(str(c)) for c in cmd))
        ts = time.time()
        rc = run([str(c) for c in cmd], **kw)
        it["rc"][name] = rc
        it.setdefault("step_s", {})[name] = round(time.time() - ts, 1)
        return rc

    # OT_ECO2_REUSE_SESSION=<earlier x dir> (iteration 1 only): resume an iteration whose session (change list, incremental
    # route, refreshed route record) completed but whose finish / sign-off failed for a reason outside the session --
    # a copy of it is finished and signed off; the session is not re-run
    reuse = os.environ.get("OT_ECO2_REUSE_SESSION", "") if n == 1 else ""
    if reuse:
        try:
            ok = read_result(reuse) is not None
        except ValueError:
            ok = False
        if not ok:
            return end("ERROR", f"OT_ECO2_REUSE_SESSION {reuse}: no eco2_result.json")
        d.parent.mkdir(parents=True, exist_ok=True)
        rc = step("reuse", ["cp", "-a", "--reflink=auto", reuse, d])
        if rc:
            return end("ERROR", f"copy of {reuse} rc {rc}")
        it["reused_session"] = reuse
    else:
        try:
            it["commands"] += stage(src, d, so)
        except (ValueError, RuntimeError) as e:
            return end("ERROR", f"stage: {e}")
    sb = base_of(src)
    if not golden_sdc(src):
        return end("ERROR", f"{src}: no signoff/tt/sdcdir/golden.sdc (the session times the sign-off's own SDC)")
    db = base_of(d)
    env = dict(os.environ, OT_ECO2_PHASES=" ".join(phases), OT_ECO2_TOOLDIR=str(d / "eco2_tools"),
               OT_ECO2_LOG=str(d / "eco2.log"), OT_ECO2_CLK_FREEZE=str(Path(so) / "tools" / "die_plan" / "clk_freeze.tcl"),
               OT_ECO_IMAGE=eimg)
    if vt:
        env["OT_ECO2_VT"] = vt
    if prev and int(prev.get("drc") or 0) > 0:
        # DRC near miss: the seed's DRT markers name the nets to rip (path inside the session container: KIT = /work)
        rpt = sorted((Path(src) / "run" / "reports" / "asap7").glob("*/base/5_route_drc.rpt"))
        if rpt:
            env["OT_ECO2_DRC_RPT"] = "/work/" + str(rpt[0].relative_to(Path(src)))
    # correlation reference: the source's own sign-off (TT setup / FF hold WNS) -- eco2_session.tcl refuses to optimise
    # timing that differs from it by more than OT_ECO2_CORR_PS
    if prev and prev.get("fails") is not None:
        g = [x for k, x in (("setup_tt", "setup"), ("hold_ff", "hold")) if k in prev["fails"]]
        env["OT_ECO2_GATES"] = " ".join(g) or "setup hold"
    if prev and prev.get("tt") is not None:
        env["OT_ECO2_REF_TT"] = str(prev["tt"])
    if prev and prev.get("ff") is not None:
        env["OT_ECO2_REF_FF"] = str(prev["ff"])
    env.update(env_extra or {})
    if not (sb / "6_final.odb").is_file():
        return end("ERROR", f"{sb}: no 6_final.odb")
    if not (db / "5_1_grt.sdc").is_file():
        return end("ERROR", f"{sb}: no 5_1_grt.sdc (ORFS fillcell / do-5_route.sdc read it)")
    if not reuse:
        # the runner runs from the iteration's own copy: bash reads a script as it goes, so a tool update (rt/current
        # moving, a redeploy) under a multi-hour session would otherwise be read mid-run
        (d / "eco2_tools").mkdir(parents=True, exist_ok=True)
        for f in (RUN_SH.name, "eco2_session.tcl", "eco_changes.tcl", "../pg_connect.tcl", "../pad_keepout.tcl"):   # pad: S81-LEAF-OVF F5
            shutil.copy2(HERE / f, d / "eco2_tools" / Path(f).name)
        shutil.copy2(DIE_PLAN / "seam_tip_final.tcl", d / "eco2_tools" / "seam_tip_final.tcl")
        shutil.copy2(HERE.parent / "abut_nets.tcl", d / "eco2_tools" / "abut_nets.tcl")
        run_sh = d / "eco2_tools" / RUN_SH.name
    rc = 0 if reuse else step("session", ["bash", run_sh, src, db, cpus, mem], env=env)
    if rc:
        hit = EL.oom_evidence(rc, d / "eco2.log")
        if hit:
            return end("ECO_OOM", f"eco2 session OOM-killed at {mem} GB (rc {rc})")
        if rc in EL.STOP_RCS:
            return end("ABORTED", f"eco2 session stopped from outside (rc {rc})")
        rej = [x for x in _tail(d / "eco2.log") if "OT_ECO2 REJECTED" in x]
        if rej:
            # the in-session RCX re-time refused the change: a measured no-gain, not a tool failure
            return end("REJECTED", rej[-1].strip()[:400])
        return end("ERROR", f"eco2 session rc {rc} (eco2.log)")
    r = read_result(d)
    it["eco2"] = r
    if not r:
        return end("ERROR", "eco2 session wrote no eco2_result.json")
    if not any((r.get("changes") or {}).values()) and not r.get("routed"):
        return end("NO_CHANGE", "the session found no legal move (no change list): structural fix, no route")
    if r.get("routed") and not reuse:
        if int(r.get("drvs") or 0) or int(r.get("antenna_nets") or 0):
            return end("NOT_ROUTED_CLEAN", f"incremental route left {r.get('drvs')} DRC / {r.get('antenna_nets')} antenna nets "
                                           "(eco2_drc.rpt): no finish / sign-off on a dirty route")
        sc = it["short_scan"] = short_scan(d, step, mem, eimg, EL.docker())
        if sc.get("shorts"):
            return end("NOT_ROUTED_CLEAN", f"the routed database holds {sc['shorts']} net-to-net metal overlaps the router did not report "
                                           f"(eco2_short_scan.json; {'; '.join(sc['first'][:3])}): no finish / sign-off on a shorted route")
        try:
            it["route_record"] = refresh_route_record(d, eimg, EL.docker())
        except (OSError, ValueError) as e:
            return end("ERROR", f"route record refresh: {e}")
    if not r.get("routed"):
        # no re-route: the sign-off compares the changed database with the source's router checkpoint, so that travels along
        try:
            import route_bind as RB
            RB.keep_routed(sb, db, src)
        except Exception as exc:  # noqa: BLE001
            print(f"ECO2_ROUTE_BIND router checkpoint not carried: {type(exc).__name__}: {exc}", flush=True)
    if (r.get("changes") or {}).get("vt_swap"):
        try:
            it["vt_kit"] = vt_kit(d, vt)
        except (OSError, ValueError, SystemExit) as e:
            return end("ERROR", f"multi-VT kit config: {e}")
    rc = step("finish", finish_sh(d, cpus, mem, eimg, EL.docker()))
    if rc:
        if EL.oom_evidence(rc, d / "run_eco2_finish.log"):
            return end("ECO_OOM", f"eco2 finish OOM-killed at {mem} GB")
        return end("ERROR", f"eco2 fill/finish rc {rc} (run_eco2_finish.log)")
    rc = step("clk_check", ["bash", d / "clk_freeze_check.sh", d, eimg],
              stdout=open(d / "clk_freeze_check.log", "w"), stderr=subprocess.STDOUT)
    if rc:
        return end("ERROR", f"clk_freeze_check.sh rc {rc}: the ECO changed the clock network (clk_geom_diff.json)")
    ts = time.time()
    pr = EL.post_runner(d, runner)
    if pr:
        aside = EL.set_aside_stage_resume(d)
        with EL.eco_signoff_budget():
            step("signoff", ["bash", pr, d, "post", mem, cpus], **({"env": dict(os.environ, OT_ALLOW_RESYNTH="1")} if aside else {}))
    else:
        EL.stage_views_step(d)
        rc = step("abstract", ["bash", "-c", EL.ABSTRACT_SH, "eco_abstract", d, cpus, mem, eimg, EL.docker(),
                               "1" if EL.hold_mm(kit) else "0"])
        if rc:
            return end("ERROR", "do-generate_abstract failed (run_eco_abstract.log)")
        # the kit flow's merged-GDS DRC step (gen_phys run_kit: after finish + abstract, inside the ORFS image); the
        # sign-off gates its verdict for kits that bind an exact-abstract view (NOT-REQUIRED otherwise)
        step("mgd", mgd_sh(d, so, cpus, mem, eimg, EL.docker()))
        with EL.eco_signoff_budget():
            step("signoff", [sys.executable, "-I", d / "signoff.py", "run", "--run-dir", d / "run", "--kit", d,
                             "--out", d / "signoff", "--image", image, "--corners", "tt,ff"],
                 env=dict(os.environ, SIGNOFF_DOCKER=os.environ.get("SIGNOFF_DOCKER", "docker")))
    so_rec = EL.newest_signoff(d, ts - 1)
    if not so_rec:
        return end("ERROR", "sign-off wrote no record")
    it["signoff"] = str(so_rec)
    rec = EL.load(so_rec)
    it["base"] = (rec.get("inputs") or {}).get("base")
    it["metrics"] = EL.metrics(rec, so_rec)
    lec_emit(d, kit, it)
    return end("SIGNED" if it["metrics"]["signed"] else "NOT_SIGNED")


def lec_emit(d, kit, it):
    """TOOL-LECGUIDE: hand the change list to tools/die_plan/lec_guidance.py when it is present (emit API), else keep
    eco_changes.jsonl beside the DB (the LEC lane reads it there)."""
    ch = base_of(d) / "eco_changes.jsonl"
    it["eco_changes"] = str(ch) if ch.is_file() else None
    try:
        sys.path.insert(0, str(DIE_PLAN))
        import lec_guidance  # noqa: F401
    except ImportError:
        return
    try:
        rows = [json.loads(x) for x in ch.read_text().splitlines()[1:]] if ch.is_file() else []
        out = Path(d) / "lec_guidance.jsonl"
        lec_guidance.emit(out, source="eco2", kit=str(kit), changes=rows)
        it["lec_guidance"] = str(out)
    except Exception as e:   # guidance is advisory input to LEC, never a gate here
        it["lec_guidance_error"] = repr(e)


def run_loop(kit, base_signoff, root=None, runner=None, max_iter=None, mem=48, cpus=8, run=subprocess.call,
             tools=EL.HERE, image=EL.IMAGE, vt="", owner_override=False, phases=PHASES):
    max_iter = EL.MAX_ITER if max_iter is None else max_iter
    if max_iter > EL.MAX_ITER:
        raise ValueError(EL.max_iter_refusal(max_iter))
    kit = Path(kit).resolve()
    base_signoff = Path(base_signoff).resolve()
    base_rec = EL.load(base_signoff)
    t0 = time.time()
    root = Path(root or kit / ("eco2_" + time.strftime("%Y%m%d_%H%M%S") + "_" + str(os.getpid()))).resolve()
    res = dict(schema=SCHEMA, kind="eco", engine="eco2", tool="tools/die_plan/eco2/eco2.py", kit=str(kit), root=str(root),
               base_signoff=str(base_signoff), base_metrics=EL.metrics(base_rec, base_signoff) if base_rec else None,
               max_iter=max_iter, vt=vt or None, phases=list(phases), started=t0, iterations=[], host=os.uname().nodename)

    def done(verdict, reason):
        res.update(verdict=verdict, reason=reason, finished=time.time(), wall_s=round(time.time() - t0, 1))
        if root.is_dir():
            (root / "eco_loop.json").write_text(json.dumps(res, indent=1) + "\n")
        return res

    ok, why = EL.eligible(base_rec, base_signoff)
    res["eligibility"] = why
    if not ok:
        return done("NOT_ELIGIBLE", why)
    near, far, warn = EL.near_miss(base_rec, base_signoff)
    res["near_miss"] = dict(near=near, beyond=far, advisory=warn, owner_override=bool(owner_override))
    if not near and not owner_override:
        return done("NOT_NEAR_MISS", "; ".join(far))
    root.mkdir(parents=True, exist_ok=False)
    so = EL.stage_so(kit, root, tools)
    src, prev, best = kit, res["base_metrics"], None
    verdict, stop = "EXHAUSTED", f"{max_iter} iteration(s), still not signed"
    for n in range(1, max_iter + 1):
        it = iterate(n, src, root, kit, runner, so, mem, cpus, run, image, prev=prev, vt=vt, phases=phases)
        res["iterations"].append(it)
        m = it.get("metrics")
        if not m:
            stop = f"iteration {n}: {it.get('status')} {it.get('reason')}"
            if it.get("status") in ("ECO_OOM", "ABORTED"):
                verdict = it["status"]
            break
        if best is None or EL.better(m, best["metrics"]):
            best = it
        if m["signed"]:
            best, verdict, stop = it, "PASS", f"signed off after {n} eco2 iteration(s)"
            break
        if EL.no_gain(res.get("base_metrics"), m, prev):
            res["eco_verdict"] = "ECO-NO-GAIN"
            stop = f"ECO-NO-GAIN at attempt {n}"
            break
        if not EL.improved(prev, m):
            stop = f"no improvement at iteration {n}"
            break
        src, prev = Path(it["dir"]), m
    if best is None:
        last = (res["iterations"][-1].get("status") if res["iterations"] else None)
        if verdict not in ("ECO_OOM", "ABORTED"):
            # REJECTED / NO_CHANGE: the engine ran and measured no gain on the extracted RC (ECO-NO-GAIN), not a failure
            verdict = "EXHAUSTED" if last in ("REJECTED", "NO_CHANGE") else "ERROR"
            if last in ("REJECTED", "NO_CHANGE"):
                res["eco_verdict"] = "ECO-NO-GAIN"
    else:
        res["best"] = dict(n=best["n"], dir=best["dir"], signoff=best["signoff"], base=best["base"], metrics=best["metrics"])
    return done(verdict, stop)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="eco2.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("op", choices=("run", "plan"))
    ap.add_argument("kit")
    ap.add_argument("--signoff", help="base sign-off record (default KIT/signoff/signoff.json)")
    ap.add_argument("--root")
    ap.add_argument("--max-iter", type=int)
    ap.add_argument("--vt", default=os.environ.get("OT_ECO2_VT", ""), choices=("", "lvt", "lvt+slvt"))
    ap.add_argument("--phases", default=" ".join(PHASES))
    ap.add_argument("--mem", type=int, default=48)
    ap.add_argument("--cpus", type=int, default=8)
    ap.add_argument("--runner")
    ap.add_argument("--owner-override", action="store_true")
    a = ap.parse_args(argv)
    kit = Path(a.kit).resolve()
    so = Path(a.signoff) if a.signoff else kit / "signoff" / "signoff.json"
    phases = tuple(a.phases.split())
    bad = [p for p in phases if p not in PHASES]
    if bad:
        ap.error(f"unknown phase(s) {bad}: want {PHASES}")
    if a.op == "plan":
        rec = EL.load(so)
        ok, why = EL.eligible(rec, so)
        near, far, warn = EL.near_miss(rec, so) if ok else (False, [why], [])
        print(json.dumps(dict(kit=str(kit), eligible=ok, why=why, near=near, beyond=far, advisory=warn,
                              metrics=EL.metrics(rec, so) if rec else None), indent=1))
        return 0
    res = run_loop(kit, so, root=a.root, runner=a.runner, max_iter=a.max_iter, mem=a.mem, cpus=a.cpus, vt=a.vt,
                   owner_override=a.owner_override, phases=phases)
    print(EL.summary(res) if hasattr(EL, "summary") else json.dumps(res)[:2000])
    return 0 if res["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
