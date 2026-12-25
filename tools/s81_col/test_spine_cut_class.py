import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spine_cut_class as S

A = """module ot_s81_spine_h10r2_bound (input wire clk);
    wire [0:0] w_rst_rl_103;
    wire [0:0] w_rst_n_t58;
    wire [62:0] w_lane;
    ot_dp_rrelay u_rrl_103 (.clk(clk), .i(w_rst_rl_102), .o(w_rst_rl_103));
    dsfd_rly_63 u_y_rt_20a_0 (.clk(clk), .arst_n(w_rst_rl_103), .i(w_lane), .o(w_lane2));
    dsfd_node_LLfu u_u_n27 (.clk(clk), .a(w_lane2[62:0]));
endmodule
"""


def _work(tmp, name, text, widths):
    d = tmp / name / "spine_rtl"; d.mkdir(parents=True)
    (d / "k_bound.sv").write_text(text)
    (d / "bus_map.json").write_text(json.dumps({k: {"width": w} for k, w in widths.items()}))
    return str(tmp / name)


def test_reset_tree_only_difference_is_one_class(tmp_path):
    b = A.replace("w_rst_rl_103", "w_rst_rl_240").replace("u_rrl_103", "u_rrl_240").replace("    wire [0:0] w_rst_n_t58;\n", "")
    b = b.replace("endmodule", "    ot_dp_rrelay u_rrl_9 (.clk(clk), .i(w_rst_rl_1), .o(w_rst_rl_9));\nendmodule").replace("pv", "pv")
    x = S.cut_class("k", _work(tmp_path, "a", A, {"input_frame_in": 1231}))
    y = S.cut_class("k", _work(tmp_path, "b", b, {"input_frame_in": 1231}))
    assert x["class"] == y["class"] and (x["rrelay"], y["rrelay"]) == (1, 2)


def test_data_or_bus_difference_is_another_class(tmp_path):
    x = S.cut_class("k", _work(tmp_path, "a", A, {"input_frame_in": 1231}))
    swapped = S.cut_class("k", _work(tmp_path, "b", A.replace(".a(w_lane2[62:0])", ".a(w_lane[62:0])"), {"input_frame_in": 1231}))
    wider = S.cut_class("k", _work(tmp_path, "c", A, {"input_frame_in": 1232}))
    extra = S.cut_class("k", _work(tmp_path, "d", A.replace("endmodule", "    ot_dp_clk_landing u_cland_monitor_0 (.clk(clk));\nendmodule"), {"input_frame_in": 1231}))
    assert len({x["class"], swapped["class"], wider["class"], extra["class"]}) == 4
    assert wider["data_netlist"] == x["data_netlist"]


def test_type_name_hashes_do_not_enter_the_class():
    a, _ = S.normalise("col_h10_r2__t1__cl99efd374__pv9ae398c2_x u (.a(b));")
    b, _ = S.normalise("col_h10_r2__t1__cl1f5d6c2a__pv16277ca6_x u (.a(b));")
    assert a == b
