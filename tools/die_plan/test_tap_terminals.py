import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import pytest
import tap_terminals as TT

RB = "  ot_tile tA (.a(x), .clk(y));\n  ot_tile tB (.a(x));\n  ot_ctl c0 ();\n"


def test_connect_adds_instance_terminal_on_the_tap_net():
    new, rep = TT.connect(RB, ["t_tA__clk_t4", "t_tB__clk_t7", "root", "t_c0__clk"], view_pins={"ot_tile": {"clk_t4", "clk_t7", "a", "clk"}, "ot_ctl": {"clk"}})
    assert ".clk_t4(t_tA__clk_t4)" in new and ".clk_t7(t_tB__clk_t7)" in new and "ot_ctl c0 (.clk(t_c0__clk));" in new
    assert rep["taps"] == 3 and rep["connected"] == 3 and rep["n_missing"] == 0


def test_missing_view_pin_and_missing_instance_fail():
    with pytest.raises(TT.MissingTerminal):
        TT.connect(RB, ["t_tA__clk_t9"], view_pins={"ot_tile": {"clk_t4"}})
    with pytest.raises(TT.MissingTerminal):
        TT.connect(RB, ["t_zz__clk_t4"])
    new, rep = TT.connect(RB, ["t_zz__clk_t4"], allow_missing=True)
    assert rep["n_missing"] == 1 and new == RB


def test_double_underscore_in_instance_name_splits_at_the_last_one():
    new, rep = TT.connect("  m i__j (.p(q));\n", ["t_i__j__clk_t3"])
    assert ".clk_t3(t_i__j__clk_t3)" in new
