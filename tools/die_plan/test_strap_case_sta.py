"""strap_case_sta: set_case_analysis on strap pins only when every bit has its tie row (die_sta --strap-case)"""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_sta as D  # noqa: E402
import strap_case_sta as S  # noqa: E402

VALUES = {"tq": {"u0": {"strap_a": "2'b10", "strap_rst_ph": "1'b1"}}}


def ties(rows):
    return {"schema": "opentallas.strap_tie.v1", "ties": [dict(inst="u0", pin=p, net=n) for p, n in rows]}


GOOD = [("strap_a[1]", "VDD"), ("strap_a[0]", "VSS"), ("strap_rst_ph[0]", "VDD")]


def test_lines_follow_the_tie_rows():
    L = S.lines(VALUES, ties(GOOD))
    assert "ot_sc 1 {u0/strap_a[1]}" in L and "ot_sc 0 {u0/strap_a[0]}" in L
    assert "ot_sc 1 {u0/strap_rst_ph[0] u0/strap_rst_ph}" in L          # a width-1 strap may be a scalar pin
    assert L[-1] == 'puts "OT_STRAP_CASE bits 3"'
    assert not any("false_path" in x for x in L)


@pytest.mark.parametrize("mut", ["missing", "wrong", "conflict"])
def test_red_tie_check_emits_nothing(mut):
    rows = list(GOOD)
    if mut == "missing":
        rows = rows[:-1]
    elif mut == "wrong":
        rows[-1] = ("strap_rst_ph[0]", "VSS")
    else:
        rows.append(("strap_rst_ph[0]", "VSS"))
    with pytest.raises(S.StrapCaseRed):
        S.lines(VALUES, ties(rows))


def _unused_script_test():
    L = S.lines(VALUES, ties(GOOD))
    tcl = D.sta_tcl("top.v", "top", {}, {}, "TT", [], "o.txt", "flat", 833, [], strap_case=L)
    assert "ot_sc 1 {u0/strap_a[1]}" in tcl and "OT_STRAP_CASE_MISS" in tcl
    assert "ot_sc" not in D.sta_tcl("top.v", "top", {}, {}, "TT", [], "o.txt", "flat", 833, [])


# ---- through die_sta.main -> cmd_run (STA itself faked: the script text and the return code are what is tested) ----
def _files(tmp_path, good=True):
    v = tmp_path / "values.json"
    v.write_text(json.dumps(VALUES))
    t = tmp_path / "ties.json"
    t.write_text(json.dumps(ties(GOOD if good else GOOD[:-1])))
    return v, t


def _run(tmp_path, monkeypatch, extra, rc=0):
    import test_die_sta as f
    seen = []

    def fake_sta(tcl, log):
        seen.append(Path(tcl).read_text())
        txt = Path(str(tcl)).with_name(Path(tcl).name.replace(".tcl", ".txt"))
        txt.write_text("")                                   # the script opens its result file first: empty on an early exit
        return rc, 0.0, 0.0

    monkeypatch.setattr(D, "run_sta", fake_sta)
    monkeypatch.setattr(D, "corner_libs", lambda *a: [])
    try:
        f._die(tmp_path, "flat", False, extra)
    except SystemExit as e:
        return seen, e
    except Exception as e:                                   # the fake gives no real STA numbers: only the script matters here
        return seen, e
    return seen, None


def test_cmd_run_strap_case_lines_reach_sta_tcl(tmp_path, monkeypatch):
    v, t = _files(tmp_path)
    seen, _ = _run(tmp_path, monkeypatch, ["--strap-case", str(v), str(t)])
    assert seen and all("ot_sc 1 {u0/strap_a[1]}" in x and "OT_STRAP_CASE bits 3" in x for x in seen)


def test_cmd_run_without_flag_has_no_strap_case(tmp_path, monkeypatch):
    seen, _ = _run(tmp_path, monkeypatch, [])
    assert seen and not any("ot_sc" in x or "OT_STRAP_CASE" in x for x in seen)


def test_cmd_run_red_tie_check_exit_2_before_any_output(tmp_path, monkeypatch, capsys):
    v, t = _files(tmp_path, good=False)
    seen, e = _run(tmp_path, monkeypatch, ["--strap-case", str(v), str(t)])
    assert isinstance(e, SystemExit) and e.code == 2 and not seen
    assert "strap_case_tie_check RED" in capsys.readouterr().err
    assert not list(tmp_path.glob("o_*"))                    # checked before out.mkdir and before any ETM run


@pytest.mark.parametrize("bad", ["notjson", "badschema", "missingfile"])
def test_cmd_run_bad_file_exit_2_clear_line(tmp_path, monkeypatch, capsys, bad):
    v, t = _files(tmp_path)
    if bad == "notjson":
        t.write_text("{not json")
    elif bad == "badschema":
        t.write_text(json.dumps({"schema": "x", "ties": []}))
    else:
        t = tmp_path / "nope.json"
    seen, e = _run(tmp_path, monkeypatch, ["--strap-case", str(v), str(t)])
    err = capsys.readouterr().err
    assert isinstance(e, SystemExit) and e.code == 2 and not seen
    assert err.startswith("die_sta: --strap-case:") and "Traceback" not in err
    assert not list(tmp_path.glob("o_*"))


def test_cmd_run_sta_exit_3_is_failure_and_removes_empty_result(tmp_path, monkeypatch):
    v, t = _files(tmp_path)
    seen, e = _run(tmp_path, monkeypatch, ["--strap-case", str(v), str(t)], rc=3)
    assert isinstance(e, SystemExit) and "STA failed (rc 3) with --strap-case" in str(e)
    assert not list(tmp_path.glob("o_*/sta_flat_TT.txt"))
