"""KW-FAIL-TAIL 12-24: the KW_FAIL line shows the first error and the tail of a long stage output and names a file with all of it."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402

WARN = ("bind: PLAN-PACKAGE WARNING plan folder /x/kit11/plan is not self-contained: 10 entries link or resolve outside it (first: "
        + "cores (link /srv/y/cores); " * 30 + ")")
ERR = ("run tools/die_plan/plan_package.py package bind: ERROR kit-rtl slw_hc2__cla3497502__cl16607c7a: instances carry different "
       "parameters ['#(.P_u_xh2_N_PAD(3))', '#(.P_u_xh2_N_PAD(5))']: pass --instance")


def test_error_after_long_warning_is_in_the_line_and_the_file(tmp_path):
    raw = "ot-run: -> epyc8\n" + WARN + "\n" + ERR + "\nOT-ACTION DECLARED-FAIL kit_rtl: rc 2\n"
    msg = KW.fail_message("kit_rtl", KW.strip_admission(raw), tmp_path, raw)
    assert "different parameters" in msg and "P_u_xh2_N_PAD(5)" in msg      # the old [:600] cut ended inside WARN
    assert "DECLARED-FAIL kit_rtl: rc 2" in msg                             # the last line
    f = tmp_path / "kit_rtl.fail.txt"
    assert f"[full output: {f}]" in msg
    assert f.read_text() == raw                                            # complete, admission chatter included


def test_python_exception_after_long_traceback(tmp_path):
    raw = "Traceback (most recent call last):\n" + "".join(f'  File "/a/b{i}.py", line {i}, in f\n    x()\n' for i in range(200)) + "ValueError: bad plan row 7\n"
    msg = KW.fail_message("gen", raw, tmp_path, raw)
    assert "ValueError: bad plan row 7" in msg
    assert len(msg) < 2400


def test_short_output_is_kept_whole(tmp_path):
    msg = KW.fail_message("bind", "Error: x failed", tmp_path, "Error: x failed")
    assert msg.startswith("KW_FAIL bind: Error: x failed [full output: ")


def test_unwritable_dir_is_named_not_fatal(tmp_path):
    msg = KW.fail_message("bind", "Error: " + "y" * 3000, tmp_path / "nope", None)
    assert "full output not written" in msg


def test_failure_path_prints_the_line_writes_the_file_and_result_json(tmp_path, capsys):
    """the caller (run_item's fail() -> record_fail): the printed KW_FAIL line, OUT/<stage>.fail.txt and result.json agree"""
    import json
    raw = "ot-run: -> epyc8\n" + WARN + "\n" + ERR + "\nOT-ACTION DECLARED-FAIL kit_rtl: rc 2\n"
    res = {"unit": "u"}
    assert KW.record_fail("kit_rtl", raw, "epyc8:/w", tmp_path, res) == 1
    line = capsys.readouterr().out.strip()
    assert line.startswith("KW_FAIL kit_rtl: ") and "different parameters" in line
    assert f"[full output: {tmp_path / 'kit_rtl.fail.txt'}]" in line
    assert (tmp_path / "kit_rtl.fail.txt").read_text() == raw
    j = json.loads((tmp_path / "result.json").read_text())
    assert j["stage"] == "kit_rtl" and j["verdict"] == "FAIL" and j["evidence"] == "epyc8:/w" and "different parameters" in j["errors"]
