"""LANDING-DEST-1: lane_pad_dest rows / census, and the inverse proof with its planted breaks."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lane_pad_dest as L  # noqa: E402
import lane_pad_proof as P  # noqa: E402
import relay_branch as RB  # noqa: E402

PAD = """module t (input wire clk, input wire [7:0] a_b, input wire a_eb, input wire [7:0] b_b, output wire [7:0] x, output wire [7:0] y);
    wire [7:0] i_a_q;
    wire i_a_eq;
    wire [7:0] i_b_q;
    ot_dp_dly #(.W(9), .D(3)) u_lpad_a (.clk(clk), .d({a_eb, a_b}), .q({i_a_eq, i_a_q}));  // lane pad
    ot_dp_dly #(.W(8), .D(1)) u_bin_i_b (.clk(clk), .d(b_b), .q(i_b_q));
    ot_dp_dly #(.W(8), .D(1)) u_ist_o_x_0 (.clk(clk), .d(i_a_q[7:0]), .q(x));
    ot_dp_dly #(.W(8), .D(1)) u_ist_o_y_0 (.clk(clk), .d(i_a_q[7:0]), .q(y));
endmodule
"""


def plan(far):
    return dict(internal_stations=[dict(conn="bus:o_x", regs_um=[[0, 0]], bits=8),
                                   dict(conn="bus:o_y", regs_um=[[far, 0]], bits=8)])


def test_far_readers_get_one_copy_and_the_census_clears():
    rows, unfixed = L.rows(plan(2000), PAD)
    assert not unfixed and len(rows) == 1 and rows[0]["direct"] and len(rows[0]["copies"]) == 1
    post, rep = RB.apply(PAD, rows)
    assert L.census(plan(2000), PAD)[1] and not L.census(plan(2000), post)[1]
    assert P.inverse(PAD, post, rep) == []
    caught = {n: bool(P.inverse(PAD, m, rep)) and m != post for n, m in P.breaks(PAD, post, rep)}
    assert len(caught) == 3 and all(caught.values()), caught


def test_near_readers_get_no_copy():
    assert L.rows(plan(300), PAD) == ([], [])
