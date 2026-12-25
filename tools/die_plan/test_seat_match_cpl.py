"""C-SEATMATCH-CPL-EVEN: under OT_DLY_CPL an even-depth ot_dp_dly keeps a register named r[D-1] (q is an inverter)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seat_match as SM  # noqa: E402

BOUND = """module t_bound (input wire clk);
    ot_dp_dly #(.W(8), .D(2)) u_two (.clk(clk), .d(a), .q(b));
    ot_dp_dly #(.W(8), .D(3)) u_three (.clk(clk), .d(a), .q(c));
    ot_dp_dly_keep #(.W(8), .D(2)) u_keep (.clk(clk), .d(a), .q(e));
endmodule
"""
KEYS = {k: [0.0, 0.0] for k in ("u_two.r[1][0]", "u_two.r[2][0]", "u_three.r[2][0]", "u_three.r[1][0]", "u_keep.r[1][0]")}


def test_cpl_even_depth_last_stage_is_a_register():
    v = SM.judge(KEYS, BOUND, macros=("-DOT_DLY_CPL",))
    assert v["u_two.r[1][0]"] == "OK"
    assert v["u_two.r[2][0]"] == "DEAD-REG"          # past the depth
    assert v["u_three.r[1][0]"] == "OK"
    assert v["u_three.r[2][0]"] == "DEAD-REG"        # odd depth: the last stage is named q
    assert v["u_keep.r[1][0]"] == "DEAD-REG"         # only ot_dp_dly was measured


def test_without_cpl_last_stage_is_q():
    v = SM.judge(KEYS, BOUND)
    assert v["u_two.r[1][0]"] == "DEAD-REG"
