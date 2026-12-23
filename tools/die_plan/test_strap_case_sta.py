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


def test_die_sta_script_carries_the_lines():
    L = S.lines(VALUES, ties(GOOD))
    tcl = D.sta_tcl("top.v", "top", {}, {}, "TT", [], "o.txt", "flat", 833, [], strap_case=L)
    assert "ot_sc 1 {u0/strap_a[1]}" in tcl and "OT_STRAP_CASE_MISS" in tcl
    assert "ot_sc" not in D.sta_tcl("top.v", "top", {}, {}, "TT", [], "o.txt", "flat", 833, [])
