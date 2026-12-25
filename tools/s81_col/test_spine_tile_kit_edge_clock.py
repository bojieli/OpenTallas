import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spine_tile_kit as K

W = """module k (
    input wire clk,
    input wire [12:0] i_misc_in,
    input wire [7:0] i_es_in,
    output wire [2:0] o_x
);
    wire i_cland_dn_fault_0 = i_misc_in[0:0];
    wire i_cland_dn_ready_0 = i_misc_in[1:1];
    wire i_fclk_in_cland_dn_0 = i_misc_in[2:2];
    wire [1:0] i_lp_u_t7_c1_0 = i_misc_in[4:3];
    wire [7:0] i_w_rest = i_misc_in[12:5];
    wire [7:0] i_es = i_es_in[7:0];
endmodule
"""


def _bm():
    return {"input_misc_in": {"port": "i_misc_in", "width": 13, "nets": [["i_cland_dn_fault_0", 0, 1], ["i_cland_dn_ready_0", 1, 1], ["i_fclk_in_cland_dn_0", 2, 1],
                                                                       ["i_lp_u_t7_c1_0", 3, 2], ["i_w_rest", 5, 8]]},
            "input_es_in": {"port": "i_es_in", "width": 8, "nets": [["i_es", 0, 8]]}}


def test_forwarded_clock_becomes_a_scalar_port_and_the_bus_closes_up():
    bm = _bm(); t = K.lift_edge_clock(W, bm, "fclk_in_cland_dn_0")
    assert "    input wire fclk_in_cland_dn_0,\n    input wire [11:0] i_misc_in,\n" in t
    assert "wire i_fclk_in_cland_dn_0 = fclk_in_cland_dn_0;" in t
    assert "i_misc_in[1:1]" in t and "i_misc_in[3:2]" in t and "i_misc_in[11:4]" in t and "i_misc_in[12:" not in t and "i_misc_in[2:2]" not in t
    assert "i_es_in[7:0]" in t                                               # other buses untouched
    assert bm["input_misc_in"]["width"] == 12 and bm["input_es_in"]["width"] == 8
    assert bm["input_misc_in"]["nets"] == [["i_cland_dn_fault_0", 0, 1], ["i_cland_dn_ready_0", 1, 1], ["i_lp_u_t7_c1_0", 2, 2], ["i_w_rest", 4, 8]]
    assert sum(n[2] for n in bm["input_misc_in"]["nets"]) == 12


def test_a_name_that_is_not_one_bus_bit_is_refused():
    for bad in ("fclk_in_cland_dn_1", "lp_u_t7_c1_0"):
        try: K.lift_edge_clock(W, _bm(), bad)
        except AssertionError: continue
        raise SystemExit("accepted " + bad)
