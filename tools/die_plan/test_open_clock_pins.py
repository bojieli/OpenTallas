"""OPEN-CLOCK-PIN gate: a planted open clock pin turns it red; complete() closes it."""
import json

import open_clock_pins as O

LEF = """MACRO core
  PIN a__clk[0]
    DIRECTION INPUT ;
    USE SIGNAL ;
  END a__clk[0]
  PIN b__clk[0]
    DIRECTION INPUT ;
    USE SIGNAL ;
  END b__clk[0]
  PIN fwd_ck
    DIRECTION OUTPUT ;
  END fwd_ck
  PIN clk_en
    DIRECTION INPUT ;
  END clk_en
END core
"""


def rtl(conns):
    body = ",\n".join(f"        .{p}({e})" for p, e in conns)
    return f"module top(input clk);\n    // as-built x (y)\n    core #(.W((1))) u_x (\n{body}\n    );\nendmodule\n"


def views(tmp_path):
    (tmp_path / "core.lef").write_text(LEF)
    plan = {"partition_types": {"t": {"hard_cores": [{"module": "core", "lef": "core.lef"}]}}}
    (tmp_path / "plan.json").write_text(json.dumps(plan))
    return O.view_clock_pins(plan, tmp_path)


def test_clock_inputs(tmp_path):
    assert views(tmp_path) == ({"core": {"a__clk", "b__clk"}}, {})


def test_planted_open_pin_is_red(tmp_path):
    pins, missing = views(tmp_path)
    for planted in ([("a__clk", "clk")], [("a__clk", "clk"), ("b__clk", "")]):
        err = O.check_rtl(rtl(planted), pins, missing)
        assert len(err) == 1 and "b__clk" in err[0] and "u_x" in err[0]
    (tmp_path / "top.sv").write_text(rtl([("a__clk", "clk")]))
    assert O.main(["--plan", str(tmp_path / "plan.json"), "--base", str(tmp_path), str(tmp_path / "top.sv")]) == 2


def test_complete_closes_it(tmp_path):
    pins, missing = views(tmp_path)
    conns = O.complete([("a__clk", "clk_c0"), ("clk_en", "e[0]")], pins["core"])
    assert ("b__clk", "clk_c0") in conns and O.check_rtl(rtl(conns), pins, missing) == []


def test_two_clock_nets_are_not_guessed():
    conns = [("a__clk", "clk"), ("b__clk", "hck")]
    assert O.complete(conns, {"a__clk", "b__clk", "c__clk"}) == conns


def test_unreadable_view_is_red():
    assert "unreadable" in O.check_rtl(rtl([("a__clk", "clk")]), {}, {"core": "/nowhere/core.lef"})[0]
