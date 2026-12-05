"""TOOL-HOLD2: two-scene (TT setup + FF hold, GRT RC) hold repair with a TT-setup guard.  Static checks always; the OpenROAD bench needs docker + the ORFS image
(OT_HOLD2_BENCH=1, BENCH_WORK=<dir>; tools/die_plan/bench_hold_twoscene.py asserts OLD buffers the negative-setup endpoint and NEW does not)."""
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TCL = (HERE / "tt_setup_repair.tcl").read_text()
SH = (HERE / "hold_after_tt.sh").read_text()


def test_knob_default_off_and_grt_only():
    m = re.search(r"proc ot_hold2_on \{env\} \{(.*?)\n\}", TCL, re.S)
    assert m
    body = m.group(1)
    assert 'OT_HOLD_TWOSCENE] ne "1"' in body and 'OT_TT_SETUP_RC] ne "grt"' in body and "OT_TT_SETUP_MEASURE" in body


def test_hold2_session_is_hold_only_with_setup_margin_and_guard():
    assert "repair_timing {*}$::ot_ms_hold_args -setup_margin $mg" in TCL      # hold only: no -setup
    assert "OT_HOLD2 REJECT" in TCL and "exit 6" in TCL
    assert TCL.index("OT_HOLD2 REJECT") < TCL.rindex("write_db $out")           # the guard runs before the DB is written
    assert "OT_HOLD2_SETUP_TOL_PS" in TCL and "OT_HOLD2_TNS_TOL_PS" in TCL and "OT_HOLD2_SETUP_MARGIN" in TCL


def test_hold_after_tt_two_scene_branch_is_opt_in_and_keeps_the_old_path():
    assert "TS=${OT_HOLD_TWOSCENE:-0}" in SH and 'if [ "$TS" = 1 ]' in SH
    assert "OT_VCLK_CORNER=ff $MF grt CORNER=BC" in SH                          # the FF-only path is untouched
    subprocess.run(["bash", "-n", str(HERE / "hold_after_tt.sh")], check=True)



@pytest.mark.skipif(os.environ.get("OT_HOLD2_BENCH") != "1", reason="needs docker + the ORFS image")
def test_bench_old_buffers_negative_setup_endpoint_new_does_not(tmp_path):
    work = Path(os.environ.get("BENCH_WORK", str(tmp_path / "w")))
    r = subprocess.run([sys.executable, str(HERE / "bench_hold_twoscene.py"), str(work)], capture_output=True, text=True)
    assert "BENCH_CHECK" in r.stdout, r.stdout[-2000:] + r.stderr[-2000:]
    assert r.returncode == 0 and "FAIL" not in r.stdout, r.stdout[-3000:]


def test_tolerance_knobs_reach_the_kit_through_config_mk():
    gen = (HERE / "gen_phys.py").read_text()
    for k in ("OT_HOLD_AFTER_TT_SETUP_TOL_PS", "OT_HOLD2_SETUP_TOL_PS", "OT_HOLD2_TNS_TOL_PS", "OT_HOLD2_SETUP_MARGIN"):
        assert f"\"{k}\"" in gen and k in TCL + SH
    assert "OT_HOLD_AFTER_TT_SETUP_TOL_PS" in SH and "config.mk" in SH.split("TOL=")[1].split("\n")[0]
