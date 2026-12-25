"""KIT-OPS-5 11-14 (FABLE-METHOD lever 4): a post-CTS TT setup estimate below -150 ps; since 12-25 (COORD, user rule 11-03) a loud report, no stop.
    python3 -m pytest -q tools/die_plan/test_postcts_setup_triage.py"""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
import gen_phys  # noqa: E402
import test_insertion_band_advisory as B  # noqa: E402


def _gate(tmp, verdict):
    return B._run(B._snippet(gen_phys.RUN_KIT, B.HBM_START, B.GP_END), tmp, verdict)


LINE = "SETUP_REPORT setup_est -443.00 < -150 ps (not a stop, sign-off decides) "


def test_a_large_setup_miss_is_said_loudly_and_the_kit_goes_on(tmp_path):
    out, work = _gate(tmp_path, LINE + "PASS")
    assert "RC=0" in out and not (work / "FAIL_POSTCTS").exists()
    assert "SETUP BELOW THE REPORT LIMIT" in out and "setup_est -443.00" in out
    assert "SETUP_REPORT (not a stop" in (work / "postcts_advisory.log").read_text()


def test_a_band_miss_beside_it_is_judged_on_its_own(tmp_path):
    out, work = _gate(tmp_path, LINE + "FAIL")
    assert "RC=0" in out and not (work / "FAIL_POSTCTS").exists()
    txt = (work / "postcts_advisory.log").read_text()
    assert "SETUP_REPORT (not a stop" in txt and "pre-route insertion gate (not a stop" in txt


def test_a_kit_with_the_old_gate_file_does_not_stop_either(tmp_path):
    out, work = _gate(tmp_path, "SETUP_TRIAGE setup_est -443.00 < -150 ps (PLAN-TRIAGE) FAIL")
    assert "RC=0" in out and not (work / "FAIL_POSTCTS").exists()


def test_plain_band_fail_is_still_advisory(tmp_path):
    out, work = _gate(tmp_path, "FAIL")
    assert "RC=0" in out and not (work / "FAIL_POSTCTS").exists()


def test_passing_gate_unchanged(tmp_path):
    out, work = _gate(tmp_path, "PASS")
    assert "RC=0" in out and not (work / "FAIL_POSTCTS").exists()


def test_kit_wave_still_reads_the_stop_in_old_logs():
    import kit_wave as KW
    rules = [r for r in KW.RULES if any(isinstance(x, str) and "SETUP_TRIAGE" in x for x in r)]
    assert len(rules) == 1 and rules[0][0] == "PLAN"


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")
@pytest.mark.parametrize("ws,stop,expect", [(-443.0, "", 1), (-151.0, "", 1), (-149.0, "", 0), (-443.0, "0", 0), (-443.0, "off", 0)])
def test_gate_tcl_decision(ws, stop, expect):
    src = (HERE / "postcts_gate.tcl").read_text()
    i = src.index("set ot_pg_stop -150.0")
    j = src.index("set fh [open /work/postcts_gate_")
    block = src[i:j]
    script = (f"set n 5\nset ot_pg_C TT\nset ws {ws}\nset v PASS\n" + (f"set ::env(OT_POSTCTS_SETUP_STOP_PS) {stop}\n" if stop != "" else "")
              + block + "puts \"T=$ot_pg_triage V=$v\"\n")
    r = subprocess.run(["tclsh"], input=script, capture_output=True, text=True)
    assert f"T={expect} V=PASS" in r.stdout, r.stdout + r.stderr          # the estimate never touches the verdict
