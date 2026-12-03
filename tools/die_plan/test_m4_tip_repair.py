import json
from pathlib import Path

import m4_tip_repair as R

HERE = Path(__file__).resolve().parent


def test_counts_and_netlist_body(tmp_path):
    p = tmp_path / "r.lyrdb"
    p.write_text("<report-database><items><item><category>'M4.S.5'</category></item><item><category>'M4.S.5'</category></item></items></report-database>")
    assert R.counts(p) == {"M4.S.5": 2}
    a, b = tmp_path / "a.v", tmp_path / "b.v"
    a.write_text("// one\nmodule t;\nendmodule\n")
    b.write_text("// two\nmodule t;\nendmodule\n")
    assert R.netlist_body(a) == R.netlist_body(b)
    b.write_text("// two\nmodule t; wire w;\nendmodule\n")
    assert R.netlist_body(a) != R.netlist_body(b)


def test_eval_takes_every_m4_rule_of_the_platform_section_and_rejects_foreign_metal():
    src = (HERE / "m4_tip_eval.py").read_text()
    assert 'startswith(("m4", "(m4"))' in src          # M4.W.3 line starts with "("
    assert "foreign.is_empty()" in src                 # a stub may never touch other-net / PDN / pin metal
    assert "r <= base[j]" in src                       # never a marker the untouched window lacks


def test_apply_keeps_wire_type_and_appends_def_style_patch():
    tcl = (HERE / "m4_tip_apply.tcl").read_text()
    assert "$types ne {96} && $types ne {64}" in tcl
    assert "$enc newPath $m4 $wt" in tcl and "$enc addRect" in tcl


def test_router_marker_diff_and_ban_box():
    t = "violation type: Lef58EolKeepOut\n\tsrcs: net:o[38] net:o[18]\n\tbbox = (32.2380, 0.4320) - (32.2810, 0.4560) on Layer M4\n"
    m = R.drc_markers(t)
    assert sum(m.values()) == 1
    assert R.ban_box(next(iter(m))) == (32238, 432, 32281, 456, ["o[38]", "o[18]"])

    b = R.ban_box(next(iter(m)))
    assert R.blames(b, dict(net="o[38]", rect=(32200, 432, 32240, 456)))
    assert R.blames(b, dict(net="o\\[18\\]", rect=(32300, 432, 32340, 456)))
    assert not R.blames(b, dict(net="o[39]", rect=(32200, 432, 32240, 456)))
