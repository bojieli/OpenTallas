"""RANKALT-1129 (FABLE-RC-S81 06:47: six S81 col_h9_r2__t1 kits failed gen_lint seat_miss on u_lpad_frame_int_i0.r[]): an rs_rank_line
RANKS list holds alternative names of one rank, {u_lpad_frame_int_i0.r[4] u_lpad_frame_int_i0.q}; the last ot_dp_dly stage r[D-1] is named
after its q alias in the netlist, so the line seats through q.  The kit lint judged only the first name (DEAD-REG)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seat_match as SM  # noqa: E402

DLY = """module ot_dp_dly #(parameter integer W = 1, parameter integer D = 1) (input wire clk, input wire [W-1:0] d, output wire [W-1:0] q);
    reg [W-1:0] r [0:D-1];
    integer i;
    always @(posedge clk) begin r[0] <= d; for (i = 1; i < D; i = i + 1) r[i] <= r[i-1]; end
    assign q = r[D-1];
endmodule
"""
TOP = """module col_t(input clk, input [1167:0] a, output [1167:0] b);
    ot_dp_dly #(.W(1168), .D(5)) u_lpad_frame_int_i0 (.clk(clk), .d(a), .q(b));
endmodule
"""


def _kit(tmp_path, last):
    kit = tmp_path / "col_t"
    (kit / "rtl").mkdir(parents=True)
    (kit / "rtl" / "col_t_bound.sv").write_text(TOP)
    (kit / "rtl" / "bind_cells.sv").write_text(DLY)
    lines = ["rs_place_all {{u_lpad_frame_int_i0.q[1166]} {1131.84 172.8} {u_lpad_frame_int_i0.r[3][1166]} {1070.3 30.24}}"]
    lines += [f"rs_rank_line {{u_lpad_frame_int_i0.r[{k}]}} {200 + 100 * k}.0 179.000 {200 + 100 * k}.0 2.000 asc" for k in range(4)]
    lines.append(f"rs_rank_line {{{last}}} 588.985 67.000 653.985 2.000 asc")
    (kit / "istations.tcl").write_text("\n".join(lines) + "\n")
    SM._MODCACHE.clear()
    return kit


def test_last_stage_rank_line_seats_through_its_q_alternative(tmp_path):
    kit = _kit(tmp_path, "u_lpad_frame_int_i0.r[4] u_lpad_frame_int_i0.q")
    r = SM.kit_scan(kit)
    assert r["keys"]["u_lpad_frame_int_i0.r[4]"] == "OK" and not r["dead"] and SM.kit_lines(kit) == []


def test_a_rank_line_with_no_seatable_name_stays_dead(tmp_path):
    kit = _kit(tmp_path, "u_lpad_frame_int_i0.r[4]")
    r = SM.kit_scan(kit)
    assert r["keys"]["u_lpad_frame_int_i0.r[4]"] == "DEAD-REG"
    kit2 = _kit(tmp_path / "b", "u_lpad_frame_int_i0.r[4] u_lpad_frame_int_i0.r[9]")
    assert SM.kit_scan(kit2)["keys"]["u_lpad_frame_int_i0.r[4]"] == "DEAD-REG"
