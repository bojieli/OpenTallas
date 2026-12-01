"""tests of soft_reset_reach.py (RSTREACH SOFTRST, KV-PCIN 11-29)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import soft_reset_reach as SR  # noqa: E402

SLICE = """module sl(input wire ck, input wire host_rst_n, hbm_rst_n, input wire [3:0] ai, output wire [3:0] ao, er);
 (* keep = "true" *) reg host_rn,hbm_rn;
 always @(posedge ck) host_rn<=host_rst_n;
 always @(posedge ck) hbm_rn<=hbm_rst_n;
endmodule"""
PLAIN = """module pl(input wire ck, input wire rst_n, input wire [3:0] ai, output wire [3:0] ao);
 reg [3:0] q; always @(posedge ck or negedge rst_n) if (!rst_n) q <= 0; else q <= ai;
endmodule"""
TOP = """module top(input wire clk);
 wire [3:0] w0, w1, f, e0, e1;
 HC u_c0 (.ck(clk), .x(e0));
 HC u_c1 (.ck(clk), .x(e1));
 ot_dp_st #(.W(4)) u_bin_ibus (.clk(clk), .d(ibus), .q(f));
 sl u_s0 (.ck(clk), .host_rst_n(r0), .hbm_rst_n(r1), .ai(f), .ao(w0), .er(e0));
 sl u_s1 (.ck(clk), .host_rst_n(r0), .hbm_rst_n(r1), .ai(w0), .ao(w1), .er(e1));
 pl u_p (.ck(clk), .rst_n(r0), .ai(w1), .ao());
endmodule"""


def test_capture_regs_only_reset_inputs():
    assert SR.capture_regs(SLICE) == [("host_rn", "host_rst_n"), ("hbm_rn", "hbm_rst_n")]
    assert SR.capture_regs(PLAIN) == []


def _spread(c1_xy):
    t = {"hard_cores": [{"inst": "c0"}, {"inst": "c1"}]}
    pins = {"c0": {"x": {"0": (100.0, 100.0)}, "ck": {"0": (5000.0, 5000.0)}}, "c1": {"x": {"0": c1_xy}}}
    bus = {"ibus": {0: (0.0, 0.0, "S"), 1: (10.0, 0.0, "S")}}
    return SR.spread(t, TOP, lambda hc: pins[hc["inst"]], bus, {"sl": SLICE, "pl": PLAIN})


def test_footprint_over_reach_names_the_instance_and_its_register():
    bad = _spread((1200.0, 900.0))
    # u_s0: face (5, 0) + c0.x (100, 100) + neighbour u_s1 centroid (1200, 900): radius 1047.5
    # u_s1: c1.x + neighbour u_s0 centroid; u_p has no capture register and is never judged; the clock pin is not an anchor
    assert [b[0] for b in bad] == ["u_s0", "u_s1"]
    inst, mod, caps, r, n, nb = bad[0]
    assert mod == "sl" and caps[0] == ("host_rn", "host_rst_n") and nb == ["u_s1"]
    assert abs(r - 1047.5) < 1e-6 and n == 3


def test_footprint_within_reach_is_clean():
    assert _spread((150.0, 120.0)) == []


def test_type_lines_without_bind_is_silent(tmp_path):
    assert SR.type_lines("T", {"hard_cores": []}, None, None, tmp_path) == []
    assert SR.type_lines("T", {"hard_cores": []}, tmp_path, None, tmp_path) == []
