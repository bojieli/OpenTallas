"""RESTART-LOOP 12-24: grt183_make.sh runs ONE restart loop for the 3_5 diamond-legaliser limit (OT_DPL_DIAMOND_LIMIT_S) and the routability guard (OT_GPL_RB_MAX): after a
guard stop the stage is re-run with the fallbacks of all guards that have fired, the other guard still watching, at most OT_GUARD_MAX_RESTARTS restarts.  Real wrapper, stub make."""
import os
import re
import subprocess
from pathlib import Path

SH = Path(__file__).resolve().parent / "grt183_make.sh"
RESET = "[INFO GPL-0087] Routability end iteration: increase inflation and revert back to snapshot.\n"
CONG = "[INFO GPL-0047] Routability iteration weighted routing congestion: {c}\n"
LOOP = CONG.format(c="1.28") + RESET + CONG.format(c="1.25") + RESET
DIAMOND = "export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {400 400}\n"
# the stub make: call number n (1-based) does what line n of plan.txt says: loop = routability loop in 3_3 and hang; dpl = partial 3_5 odb + 3_5 log and hang;
# clean = clean 3_3 log, 3 s; ok = exit 0; rcN = exit N.  Every call records which fallbacks it got and which stage outputs exist.
STUB = r"""#!/bin/bash
W=%(w)s; B=$W/run/logs/asap7/d/base; R=$W/run/results/asap7/d/base
echo "STUB $*" >> $W/calls.txt
n=$(wc -l < $W/calls.txt); act=$(sed -n "${n}p" $W/plan.txt)
d=0; g=0; case "$*" in *DETAIL_PLACEMENT_ARGS=*) d=1;; esac; case "$*" in *GPL_ROUTABILITY_DRIVEN=0*) g=1;; esac
echo "D=$d G=$g dp=$([ -e $R/3_5_place_dp.odb ] && echo 1 || echo 0) pl=$([ -e $R/3_place.odb ] && echo 1 || echo 0)$([ -e $R/3_place.sdc ] && echo 1 || echo 0) fl=$([ -e $R/3_5_place_dp-failed.odb ] && echo 1 || echo 0) gp=$([ -e $R/3_3_place_gp.odb ] && echo 1 || echo 0) rz=$([ -e $R/3_4_place_resized.odb ] && echo 1 || echo 0)" >> $W/state.txt
case "$act" in
  loop) printf '%%s' '%(loop)s' > $B/3_3_place_gp.tmp.log; sleep 40;;
  dpl) : > $B/3_5_place_dp.tmp.log; echo partial > $R/3_5_place_dp.odb; echo x > $R/3_place.odb; echo x > $R/3_place.sdc; echo evidence > $R/3_5_place_dp-failed.odb; sleep 40;;
  clean) printf '%%s' '%(clean)s' > $B/3_3_place_gp.tmp.log; sleep 3;;
  sleep) sleep 6;;
  dplold) : > $B/3_5_place_dp.tmp.log; printf '%%s' '%(loop)s' > $B/3_3_place_gp.tmp.log; sleep 40;;
  dplshort) : > $B/3_5_place_dp.tmp.log; sleep 8;;
  sleep8) sleep 8;;
  dplsleep) : > $B/3_5_place_dp.tmp.log; sleep 7;;
  loopsleep) printf '%%s' '%(loop)s' > $B/3_3_place_gp.tmp.log; sleep 6;;
  rc*) exit ${act#rc};;
  *) exit 0;;
esac
"""


def run(tmp, plan, cfg=DIAMOND, env_extra=None, pre=None, loop=LOOP):
    w = tmp / "w"; (w / "run/logs/asap7/d/base").mkdir(parents=True); (w / "run/results/asap7/d/base").mkdir(parents=True); (tmp / "s").mkdir()
    R = w / "run/results/asap7/d/base"
    for f in ("3_3_place_gp.odb", "3_4_place_resized.odb"):
        (R / f).write_text("x")
    (w / "config.mk").write_text(cfg); (w / "grt183_resume.tcl").write_text("")
    (w / "plan.txt").write_text("\n".join(plan) + "\n")
    (tmp / "s/global_route.tcl").write_text("source_step_tcl PRE GLOBAL_ROUTE\nload_design 4_cts.odb 4_cts.sdc\nerase_non_stage_variables grt\n")
    stub = tmp / "stub.sh"
    stub.write_text(STUB % dict(w=w, loop=loop, clean=CONG.format(c="0.9") + RESET + CONG.format(c="0.9") + RESET)); stub.chmod(0o755)
    if pre:
        pre(w)
    env = dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(tmp / "s"), OT_GRT_STALL_POLL="1", OT_GRT_STALL_KILL_WAIT="1",
               OT_DPL_DIAMOND_LIMIT_S="3", OT_GPL_RB_MAX="2")
    for k in ("OT_GPL_RB_CONG", "OT_GUARD_MAX_RESTARTS"):
        env.pop(k, None)
    env.update(env_extra or {})
    r = subprocess.run(["bash", str(SH), str(stub), "place"], env=env, capture_output=True, text=True, timeout=120)
    rd = lambda n: (w / n).read_text().splitlines() if (w / n).exists() else []
    return r, rd("calls.txt"), rd("state.txt"), w


def test_routability_stop_then_hang_in_3_5_ends_in_a_fallback_run_rc_0_not_143(tmp_path):
    r, calls, state, w = run(tmp_path, ["loop", "dpl", "ok"])
    assert r.returncode == 0, r.stdout + r.stderr
    assert calls == ["STUB place",
                     "STUB place GPL_ROUTABILITY_DRIVEN=0",
                     "STUB place DETAIL_PLACEMENT_ARGS=-max_displacement {400 400} GPL_ROUTABILITY_DRIVEN=0"]
    assert "OT_GPL_RB_GUARD 2 routability resets" in r.stdout and "OT_DPL_DIAMOND_LIMIT" in r.stdout
    assert "OT_GUARD_RESTART 2 rc 0" in r.stdout and "OT_GUARD_RESTART_LIMIT" not in r.stdout
    # the partial 3_5 odb of the killed run is gone in the last run; the 3_3 / 3_4 results stay
    assert state[2] == "D=1 G=1 dp=0 pl=00 fl=1 gp=1 rz=1", state
    assert state[1] == "D=0 G=1 dp=0 pl=00 fl=0 gp=1 rz=1", state


def test_diamond_stop_then_routability_stop_accumulates_both_fallbacks(tmp_path):
    r, calls, state, w = run(tmp_path, ["dpl", "loop", "ok"])
    assert r.returncode == 0, r.stdout + r.stderr
    assert calls[1] == "STUB place DETAIL_PLACEMENT_ARGS=-max_displacement {400 400}"
    assert calls[2] == "STUB place DETAIL_PLACEMENT_ARGS=-max_displacement {400 400} GPL_ROUTABILITY_DRIVEN=0"
    assert state[1].startswith("D=1 G=0 dp=0 pl=00 fl=1 "), state          # partial 3_5 odb removed before the first restart
    assert (w / "run/dpl_diamond_timeout.json").exists() and (w / "run/gpl_routability_guard.json").exists()


QUIET = {"OT_GRT_STALL_RESUME": "0", "OT_GRT_REPAIR_STALL_S": "0", "OT_GRT_REPAIR_LOG_S": "0"}   # every other watcher off: only a guard can make the wrapper watch the stage


def test_a_guard_alone_is_still_watched_when_every_other_watcher_is_off(tmp_path):
    r, calls, _, _ = run(tmp_path, ["dpl", "ok"], env_extra=dict(QUIET, OT_GPL_RB_MAX="0"))
    assert len(calls) == 2 and r.returncode == 0 and "OT_DPL_DIAMOND_LIMIT" in r.stdout, r.stdout + r.stderr
    t2 = tmp_path / "b"; t2.mkdir()
    r, calls, _, _ = run(t2, ["loop", "ok"], env_extra=dict(QUIET, OT_DPL_DIAMOND_LIMIT_S="0"))
    assert len(calls) == 2 and r.returncode == 0 and "OT_GPL_RB_GUARD 2" in r.stdout, r.stdout + r.stderr


def test_a_guard_whose_fallback_is_applied_does_not_stop_the_restart(tmp_path):
    r, calls, _, _ = run(tmp_path, ["loop", "loopsleep"])        # the restart writes the reset log again: the routability guard is off in it
    assert len(calls) == 2 and r.returncode == 0 and r.stdout.count("OT_GPL_RB_GUARD 2") == 1, r.stdout + r.stderr
    t2 = tmp_path / "b"; t2.mkdir()
    r, calls, _, _ = run(t2, ["dpl", "dplsleep"], env_extra={"OT_GPL_RB_MAX": "0"})
    assert len(calls) == 2 and r.stdout.count("OT_DPL_DIAMOND_LIMIT 3_5") == 1, r.stdout + r.stderr


def test_the_final_runs_rc_is_returned(tmp_path):
    r, calls, _, _ = run(tmp_path, ["loop", "rc5"])
    assert len(calls) == 2 and r.returncode == 5, r.stdout + r.stderr


def test_restart_cap_exceeded_returns_rc_22_with_one_line(tmp_path):
    r, calls, _, _ = run(tmp_path, ["loop", "dpl", "ok"], env_extra={"OT_GUARD_MAX_RESTARTS": "1"})
    assert r.returncode == 22, r.stdout + r.stderr
    assert len(calls) == 2                                                                  # one restart, the second stop is not followed by a third run
    assert r.stdout.count("OT_GUARD_RESTART_LIMIT") == 1


def test_restart_cap_zero_means_no_restart(tmp_path):
    r, calls, _, _ = run(tmp_path, ["loop", "ok"], env_extra={"OT_GUARD_MAX_RESTARTS": "0"})
    assert r.returncode == 22 and len(calls) == 1 and r.stdout.count("OT_GUARD_RESTART_LIMIT") == 1, r.stdout + r.stderr


def test_restart_cap_from_config_mk_and_exactly_enough_restarts_pass(tmp_path):
    r, calls, _, _ = run(tmp_path, ["loop", "dpl", "ok"], cfg=DIAMOND + "export OT_GUARD_MAX_RESTARTS = 2\n")
    assert r.returncode == 0 and len(calls) == 3, r.stdout + r.stderr


def test_default_cap_is_three(tmp_path):
    src = SH.read_text()
    line = [l for l in src.splitlines() if l.startswith("GUARD_MAX=")][0]
    cfg = [l for l in src.splitlines() if l.startswith("cfg_num()")][0]
    cont = src.splitlines()[src.splitlines().index(cfg) + 1]
    (tmp_path / "config.mk").write_text("")
    out = subprocess.run(["bash", "-c", f'W={tmp_path}; unset OT_GUARD_MAX_RESTARTS; {cfg}\n{cont}\n{line}\necho "$GUARD_MAX"'], capture_output=True, text=True).stdout.strip()
    assert out == "3"


def old_log(w, name, text):
    def f(w):
        p = w / "run/logs/asap7/d/base" / name
        p.write_text(text); os.utime(p, (1_000_000, 1_000_000))
    return f


def test_a_stale_routability_log_older_than_t0_does_not_trigger(tmp_path):
    r, calls, _, _ = run(tmp_path, ["sleep"], pre=lambda w: old_log(w, "3_3_place_gp.tmp.log", LOOP)(w))
    assert calls == ["STUB place"] and "OT_GPL_RB_GUARD" not in r.stdout and r.returncode == 0, r.stdout + r.stderr


def test_best_congestion_exactly_at_the_limit_still_stops(tmp_path):
    exact = CONG.format(c="1.10") + RESET + CONG.format(c="1.00") + RESET
    r, calls, _, _ = run(tmp_path, ["loop", "ok"], loop=exact)
    assert len(calls) == 2 and "best weighted routing congestion 1.00" in r.stdout, r.stdout


def test_a_stale_3_5_log_older_than_t0_does_not_trigger(tmp_path):
    r, calls, _, _ = run(tmp_path, ["sleep"], pre=lambda w: old_log(w, "3_5_place_dp.tmp.log", "")(w))
    assert calls == ["STUB place"] and "OT_DPL_DIAMOND_LIMIT" not in r.stdout and r.returncode == 0, r.stdout + r.stderr


def test_clean_log_and_a_run_that_ends_in_time_are_not_killed(tmp_path):
    r, calls, _, _ = run(tmp_path, ["clean"])
    assert calls == ["STUB place"] and r.returncode == 0 and "GUARD" not in r.stdout.replace("OT_GUARD_MAX", "")


# --- the limit itself: default and the exact boundary, on the real functions of the script with a fake clock ---
def _funcs():
    src = SH.read_text().splitlines()
    a = next(i for i, l in enumerate(src) if l.startswith("dpl_kit_args()"))
    b = next(i for i in range(a, len(src)) if src[i] == "}" and src[i - 1].lstrip().startswith("return 0") and "dstop=1" in src[i - 2])
    cfg = next(i for i, l in enumerate(src) if l.startswith("cfg_num()"))
    lim = next(l for l in src if l.startswith("DPL_LIM="))
    return "\n".join(src[cfg:cfg + 2]) + "\n" + lim + "\n" + "\n".join(src[a:b + 1])


def _probe(tmp, now, first, cfg=DIAMOND, env=""):
    w = tmp / "w"; (w / "run/logs/asap7/d/base").mkdir(parents=True, exist_ok=True)
    (w / "config.mk").write_text(cfg)
    log = w / "run/logs/asap7/d/base/3_5_place_dp.tmp.log"; log.write_text("")
    os.utime(log, (2_000_000_000, 2_000_000_000))
    script = f"""W={w}; T0=1; RUN_T0=1; dpl_fb=""; dstop=""; dpl_t0=""; {env}
{_funcs()}
sleep() {{ :; }}; kill() {{ :; }}
CLK={first}; date() {{ if [ "$1" = +%s ]; then echo $CLK; else command date "$@"; fi; }}
dpl_check 99999 >/dev/null; r1=$?
CLK={now}; dpl_check 99999 >/dev/null; r2=$?
echo "$DPL_LIM $r1 $r2 $dstop"
"""
    return subprocess.run(["bash", "-c", script], capture_output=True, text=True).stdout.split()


def test_default_limit_is_3600_seconds(tmp_path):
    assert _probe(tmp_path, 1000, 1000, env="unset OT_DPL_DIAMOND_LIMIT_S;")[0] == "3600"


def test_boundary_just_below_the_limit_does_not_stop_at_the_limit_stops(tmp_path):
    below = _probe(tmp_path, 1000 + 3599, 1000, env="unset OT_DPL_DIAMOND_LIMIT_S;")
    assert below[:3] == ["3600", "1", "1"] and len(below) == 3                            # no stop, dstop empty
    at = _probe(tmp_path, 1000 + 3600, 1000, env="unset OT_DPL_DIAMOND_LIMIT_S;")
    assert at[:3] == ["3600", "1", "0"] and at[3] == "1"
    above = _probe(tmp_path, 1000 + 7200, 1000, env="unset OT_DPL_DIAMOND_LIMIT_S;")
    assert above[2] == "0"


def test_a_3_5_log_left_by_an_earlier_run_does_not_count_in_the_restart(tmp_path):
    """run 1 leaves a 3_5 log and is stopped by the routability guard; the restart must not read that log as its own (per-run T0, not the wrapper's T0)."""
    r, calls, _, _ = run(tmp_path, ["dplold", "sleep8"], env_extra={"OT_DPL_DIAMOND_LIMIT_S": "3"})
    assert len(calls) == 2 and r.returncode == 0 and "OT_DPL_DIAMOND_LIMIT 3_5" not in r.stdout and "OT_GPL_RB_GUARD 2" in r.stdout, r.stdout + r.stderr


def test_make_command_line_variable_cannot_beat_override():
    """the premise of the override rule, on the real make"""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "Makefile").write_text("override export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer\nall:\n\t@echo $(DETAIL_PLACEMENT_ARGS)\n")
        out = subprocess.run(["make", "-s", "-C", d, "DETAIL_PLACEMENT_ARGS=-max_displacement"], capture_output=True, text=True).stdout.strip()
    assert out == "-use_diamond_legalizer"


def test_a_kit_with_override_export_is_not_limited_and_says_so(tmp_path):
    r, calls, _, _ = run(tmp_path, ["dplshort"], cfg="override export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {400 400}\n", env_extra={"OT_GPL_RB_MAX": "0"})
    assert len(calls) == 1
    assert "OT_DPL_DIAMOND_LIMIT 3_5" not in r.stdout and r.stdout.count("OT_DPL_DIAMOND_LIMIT off: the kit sets DETAIL_PLACEMENT_ARGS with 'override'") == 1
