"""OT_STATION_TREES_OFF: unset = unchanged; set = exactly the named trees are left out; every refusal."""
import pytest
import kit_istations as K

A, B = "i_a_p_2", "i_b"
T = {"station_trees": [{"bus": A, "nodes": []}, {"bus": B, "nodes": []}]}


def _txt(reader="ot_dp_dly_keep #(.W(1), .D(115)) u_pd115_i_a_p_2_%d_t_118 (.clk(clk), .d(i_a_p_2_q[%d]), .q(x%d));  // landing pad trunk: shared stages of pad 118 (tail split)", extra=""):
    return ("module m;\n    wire [1:0] i_a_p_2_q;\n    ot_dp_dly #(.W(3), .D(11)) u_lpad_i_a_p_2 (.clk(clk), .d({i_a_p_2_eb, i_a_p_2_b}), .q({i_a_p_2_eq, i_a_p_2_q}));  // lane pad\n"
            + "".join("    " + (reader % (i, i, i) if "%d" in reader else reader) + "\n" for i in range(2)) + extra + "endmodule\n")


def test_unset_keeps_every_tree():
    assert K.station_trees_off("t", T, _txt(), {}) == (T["station_trees"], None)


def test_only_the_named_tree_goes():
    trees, rec = K.station_trees_off("t", T, _txt(), {"OT_STATION_TREES_OFF": "t:" + A})
    assert [e["bus"] for e in trees] == [B] and rec["buses"] == [A] and "landing pad trunk" in rec["reason"] and len(T["station_trees"]) == 2


@pytest.mark.parametrize("val,txt,why", [
    ("other:" + A, _txt(), "is not t:BUS"), (A, _txt(), "is not t:BUS"), ("t:i_c", _txt(), "names .'i_c'"), ("t:%s,%s" % (A, A), _txt(), "a bus twice"),
    ("t:" + B, _txt(), "0 packed delay"),
    ("t:" + A, _txt(extra="    core u_core (.d(i_a_p_2_q[0]));\n"), "1 other read"), ("t:" + A, _txt(extra="        .d(i_a_p_2_q),\n"), "1 other read"),
    ("t:" + A, _txt(reader="assign y%d = i_a_p_2_q[%d] ^ z%d;"), "2 other read"), ("t:" + A, _txt(reader=""), "0 landing pad trunk")])
def test_refusals(val, txt, why):
    with pytest.raises(SystemExit, match=why):
        K.station_trees_off("t", T, txt, {"OT_STATION_TREES_OFF": val})


def test_a_bus_name_with_a_double_underscore():
    """the binder writes one underscore in the trunk's instance name, so the instance name cannot be compared with the bus (i_astk_W__u_strip in kv3_pv_v3)"""
    c = "i_a__u_p"
    txt = _txt().replace(A + "_q", c + "_q").replace("u_lpad_" + A, "u_lpad_" + c).replace("_" + A + "_", "_i_a_u_p_")
    assert "u_pd115_i_a_u_p_0_t_118" in txt and c + "_q[0]" in txt
    assert K.station_trees_off("t", {"station_trees": [{"bus": c, "nodes": []}]}, txt, {"OT_STATION_TREES_OFF": "t:" + c})[0] == []
