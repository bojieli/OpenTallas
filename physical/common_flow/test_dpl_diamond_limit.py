"""DPL-DIAMOND-LIMIT 12-24: grt183_make.sh stops a place stage whose diamond detailed_placement runs past OT_DPL_DIAMOND_LIMIT_S and re-runs it once with the kit's args
minus -use_diamond_legalizer (stub make; the real wrapper script)."""
import os
import subprocess
from pathlib import Path

import pytest

SH = Path(__file__).resolve().parent / "grt183_make.sh"
STUB = """#!/bin/bash
echo "STUB $*" >> {w}/calls.txt
case "$*" in *DETAIL_PLACEMENT_ARGS=*) : > {w}/run/logs/asap7/d/base/3_5_place_dp.tmp.log; sleep {fbsleep}; exit 0;; esac
: > {w}/run/logs/asap7/d/base/3_5_place_dp.tmp.log
sleep {sleep}
"""


def run(tmp, cfg, limit="3", sleep=6, extra_env=None, fbsleep=0):
    w = tmp / "w"; (w / "run/logs/asap7/d/base").mkdir(parents=True); (tmp / "s").mkdir()
    (w / "config.mk").write_text(cfg)
    (w / "grt183_resume.tcl").write_text("")
    (tmp / "s/global_route.tcl").write_text("source_step_tcl PRE GLOBAL_ROUTE\nload_design 4_cts.odb 4_cts.sdc\nerase_non_stage_variables grt\n")
    stub = tmp / "stub.sh"; stub.write_text(STUB.format(w=w, sleep=sleep, fbsleep=fbsleep)); stub.chmod(0o755)
    env = dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(tmp / "s"), OT_GRT_STALL_POLL="1", OT_GRT_STALL_KILL_WAIT="1")
    env.pop("OT_DPL_DIAMOND_LIMIT_S", None)
    if limit is not None:
        env["OT_DPL_DIAMOND_LIMIT_S"] = limit
    env.update(extra_env or {})
    r = subprocess.run(["bash", str(SH), str(stub), "place"], env=env, capture_output=True, text=True, timeout=90)
    calls = (w / "calls.txt").read_text().splitlines() if (w / "calls.txt").exists() else []
    return r, calls, w


DIAMOND = "export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {400 400}\n"


def test_diamond_past_the_limit_is_stopped_and_rerun_once_without_the_diamond_flag(tmp_path):
    r, calls, w = run(tmp_path, DIAMOND)
    assert r.returncode == 0, r.stdout + r.stderr
    assert calls == ["STUB place", "STUB place DETAIL_PLACEMENT_ARGS=-max_displacement {400 400}"]
    assert "OT_DPL_DIAMOND_LIMIT" in r.stdout and "OT_DPL_DIAMOND_FALLBACK rc 0" in r.stdout
    assert '"fallback_args": "-max_displacement {400 400}"' in (w / "run/dpl_diamond_timeout.json").read_text()


def test_a_diamond_run_that_finishes_inside_the_limit_is_not_touched(tmp_path):
    r, calls, w = run(tmp_path, DIAMOND, limit="30", sleep=2)
    assert calls == ["STUB place"] and "OT_DPL_DIAMOND_LIMIT" not in r.stdout and not (w / "run/dpl_diamond_timeout.json").exists()


def test_a_kit_without_the_diamond_legalizer_is_not_limited(tmp_path):
    r, calls, w = run(tmp_path, "export DETAIL_PLACEMENT_ARGS = -max_displacement {400 400}\n")
    assert calls == ["STUB place"] and "OT_DPL_DIAMOND_LIMIT" not in r.stdout


def test_limit_zero_in_env_or_config_switches_it_off(tmp_path):
    r, calls, _ = run(tmp_path, DIAMOND, limit="0", sleep=5)
    assert calls == ["STUB place"]
    t2 = tmp_path / "b"; t2.mkdir()
    r, calls, _ = run(t2, DIAMOND + "export OT_DPL_DIAMOND_LIMIT_S = 0\n", limit=None, sleep=5)
    assert calls == ["STUB place"]


def test_limit_from_config_mk_applies_without_the_env(tmp_path):
    r, calls, _ = run(tmp_path, DIAMOND + "export OT_DPL_DIAMOND_LIMIT_S = 3\n", limit=None)
    assert len(calls) == 2 and calls[1].endswith("DETAIL_PLACEMENT_ARGS=-max_displacement {400 400}")


def test_the_fallback_run_is_not_limited_again(tmp_path):
    r, calls, _ = run(tmp_path, DIAMOND, fbsleep=7)          # the re-run takes longer than the limit: it is left alone (one re-run only)
    assert len(calls) == 2 and r.stdout.count("OT_DPL_DIAMOND_LIMIT") == 1 and "OT_DPL_DIAMOND_FALLBACK rc 0" in r.stdout
