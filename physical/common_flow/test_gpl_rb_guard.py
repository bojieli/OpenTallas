"""GPL-ROUTABILITY-GUARD 12-24: grt183_make.sh stops a global placement that reset its routability loop OT_GPL_RB_MAX times without reaching congestion < 1.0 and re-runs it
once with GPL_ROUTABILITY_DRIVEN=0 (stub make; the real wrapper script)."""
import os
import subprocess
from pathlib import Path

SH = Path(__file__).resolve().parent / "grt183_make.sh"
RESET = "[INFO GPL-0087] Routability end iteration: increase inflation and revert back to snapshot.\n"
CONG = "[INFO GPL-0047] Routability iteration weighted routing congestion: {c}\n"
STUB = """#!/bin/bash
echo "STUB $*" >> {w}/calls.txt
case "$*" in *GPL_ROUTABILITY_DRIVEN=0*) exit 0;; esac
printf '%s' '{log}' > {w}/run/logs/asap7/d/base/3_3_place_gp.tmp.log
sleep {sleep}
"""


def run(tmp, cfg="", log="", sleep=6, extra_env=None):
    w = tmp / "w"; (w / "run/logs/asap7/d/base").mkdir(parents=True); (tmp / "s").mkdir()
    (w / "config.mk").write_text(cfg)
    (w / "grt183_resume.tcl").write_text("")
    (tmp / "s/global_route.tcl").write_text("source_step_tcl PRE GLOBAL_ROUTE\nload_design 4_cts.odb 4_cts.sdc\nerase_non_stage_variables grt\n")
    stub = tmp / "stub.sh"; stub.write_text(STUB.format(w=w, log=log, sleep=sleep)); stub.chmod(0o755)
    env = dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(tmp / "s"), OT_GRT_STALL_POLL="1", OT_GRT_STALL_KILL_WAIT="1")
    for k in ("OT_GPL_RB_MAX", "OT_GPL_RB_CONG", "OT_DPL_DIAMOND_LIMIT_S"):
        env.pop(k, None)
    env.update(extra_env or {})
    r = subprocess.run(["bash", str(SH), str(stub), "place"], env=env, capture_output=True, text=True, timeout=90)
    calls = (w / "calls.txt").read_text().splitlines() if (w / "calls.txt").exists() else []
    return r, calls, w


LOOP = CONG.format(c="1.28") + RESET + CONG.format(c="1.25") + RESET


def test_two_resets_without_congestion_below_one_stop_the_stage_and_rerun_with_the_loop_off(tmp_path):
    r, calls, w = run(tmp_path, log=LOOP)
    assert r.returncode == 0, r.stdout + r.stderr
    assert calls == ["STUB place", "STUB place GPL_ROUTABILITY_DRIVEN=0"]
    assert "OT_GPL_RB_GUARD 2 routability resets, best weighted routing congestion 1.25" in r.stdout
    assert '"resets": 2' in (w / "run/gpl_routability_guard.json").read_text()


def test_one_reset_is_not_enough(tmp_path):
    r, calls, _ = run(tmp_path, log=CONG.format(c="1.28") + RESET, sleep=4)
    assert calls == ["STUB place"]


def test_a_congestion_below_one_means_the_loop_works_and_is_left_alone(tmp_path):
    r, calls, _ = run(tmp_path, log=CONG.format(c="1.28") + RESET + CONG.format(c="0.97") + RESET, sleep=4)
    assert calls == ["STUB place"]


def test_the_limit_can_be_changed_or_switched_off(tmp_path):
    r, calls, _ = run(tmp_path, log=LOOP, sleep=4, extra_env={"OT_GPL_RB_MAX": "3"})
    assert calls == ["STUB place"]
    t = tmp_path / "b"; t.mkdir()
    r, calls, _ = run(t, cfg="export OT_GPL_RB_MAX = 0\n", log=LOOP, sleep=4)
    assert calls == ["STUB place"]


def test_a_kit_that_already_has_the_loop_off_is_not_touched(tmp_path):
    r, calls, _ = run(tmp_path, cfg="export GPL_ROUTABILITY_DRIVEN = 0\n", log=LOOP, sleep=4)
    assert calls == ["STUB place"]


def test_the_rerun_runs_the_kits_pre_global_place_hooks_again(tmp_path):
    """COORD 12-24: the restart is from scratch, so a kit's rowless hook (PRE_GLOBAL_PLACE_TCL in config.mk) must run in the re-run as well.  The stub make reads config.mk like the
    flow does and records each hook run; the wrapper must leave config.mk and the hook file in place."""
    w = tmp_path / "w"; (w / "run/logs/asap7/d/base").mkdir(parents=True); (tmp_path / "s").mkdir()
    (w / "config.mk").write_text("export PRE_GLOBAL_PLACE_TCL = /work/rowless_hook.tcl\n")
    (w / "rowless_hook.tcl").write_text("# hook\n"); (w / "grt183_resume.tcl").write_text("")
    (tmp_path / "s/global_route.tcl").write_text("source_step_tcl PRE GLOBAL_ROUTE\nload_design 4_cts.odb 4_cts.sdc\nerase_non_stage_variables grt\n")
    stub = tmp_path / "stub.sh"
    stub.write_text("#!/bin/bash\n"
                    'grep -q PRE_GLOBAL_PLACE_TCL %(w)s/config.mk && [ -f %(w)s/rowless_hook.tcl ] && echo "HOOK $*" >> %(w)s/hooks.txt\n'
                    'case "$*" in *GPL_ROUTABILITY_DRIVEN=0*) exit 0;; esac\n'
                    "printf '%%s' '%(log)s' > %(w)s/run/logs/asap7/d/base/3_3_place_gp.tmp.log\nsleep 6\n" % dict(w=w, log=LOOP.replace("%", "%%")))
    stub.chmod(0o755)
    env = dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(tmp_path / "s"), OT_GRT_STALL_POLL="1", OT_GRT_STALL_KILL_WAIT="1")
    for k in ("OT_GPL_RB_MAX", "OT_GPL_RB_CONG", "OT_DPL_DIAMOND_LIMIT_S"):
        env.pop(k, None)
    r = subprocess.run(["bash", str(SH), str(stub), "place"], env=env, capture_output=True, text=True, timeout=90)
    assert r.returncode == 0, r.stdout + r.stderr
    assert (w / "hooks.txt").read_text().splitlines() == ["HOOK place", "HOOK place GPL_ROUTABILITY_DRIVEN=0"]
    assert "PRE_GLOBAL_PLACE_TCL" in (w / "config.mk").read_text() and (w / "rowless_hook.tcl").exists()
