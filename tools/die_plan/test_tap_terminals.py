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


def test_several_taps_per_instance_all_join():
    rb = "  ot_tile tA (.a(x));\n"
    new, rep = TT.connect(rb, ["t_tA__clk_t1", "t_tA__clk_t2", "t_tA__clk_t3"], view_pins={"ot_tile": {"a", "clk_t1", "clk_t2", "clk_t3"}})
    for k in (1, 2, 3):
        assert f".clk_t{k}(t_tA__clk_t{k})" in new
    assert rep["connected"] == 3


def test_pre_connected_pin_on_the_right_net_is_fine_on_another_net_is_an_error():
    ok, rep = TT.connect("  ot_tile tA (.clk_t1(t_tA__clk_t1));\n", ["t_tA__clk_t1"])
    assert rep["n_already"] == 1 and rep["connected"] == 1 and ok.count("clk_t1") == 2        # one `.clk_t1(` + the net name: not doubled
    with pytest.raises(TT.WrongNet, match="ANOTHER net"):
        TT.connect("  ot_tile tA (.clk_t1(some_other_net));\n", ["t_tA__clk_t1"])


def test_every_tap_names_its_own_net_not_the_last_ones():
    rb = "  ot_tile tA ();\n  ot_tile tB ();\n"
    new, _ = TT.connect(rb, ["t_tA__clk_t1", "t_tB__clk_t1", "t_tA__clk_t2"])
    assert ".clk_t1(t_tA__clk_t1)" in new.split("\n")[0] and ".clk_t2(t_tA__clk_t2)" in new.split("\n")[0]
    assert ".clk_t1(t_tB__clk_t1)" in new.split("\n")[1] and "t_tA" not in new.split("\n")[1]


def test_apply_is_the_shared_entry_and_stub_mode_leaves_the_body(tmp_path):
    rb = "  ot_tile tA ();\n"
    assert TT.apply(str(tmp_path), rb, ["t_tA__clk_t1"], str(tmp_path), env={"TAP_TERMINALS": "stub"}) == rb
    new = TT.apply(str(tmp_path), rb, ["t_tA__clk_t1"], str(tmp_path), env={})
    assert ".clk_t1(t_tA__clk_t1)" in new and (tmp_path / "tap_connect.json").exists()
    with pytest.raises(TT.MissingTerminal):
        TT.apply(str(tmp_path), rb, ["t_zz__clk_t1"], str(tmp_path), env={})


def test_both_production_paths_call_the_shared_join():
    here = pathlib.Path(__file__).parent
    assert "TT.apply(K,rbody,cports,O)" in (here / "mk_combo_kv.py").read_text()
    assert "TT.apply(K, rbody, cports, O)" in (here / "dieclock_route_step.py").read_text()
    assert not (here / "mk_combo.py").exists()                       # no fork
