`timescale 1ns/1ps
// QC-PIPE-RTL 12-24 (PR-REVIEW-2 on #1125) bench-only checker for OT_TP8S_FSPIPE, bound into ot_coll_tp8_static.
// The data-exactness bench compares sums only; the fold-slice valid (red_in -> v_out) and the reduce token that consumes it
// only qualify fault flags and the write slot, so a red_in that is NOT delayed with the data (mutant OT_TP8S_MUT_FSRED) passed
// every data case.  Every cycle, after the first reset, this module requires:
//   (1) red_f(t)  == red_q(t-1)        red_in follows the relay data by exactly one cycle (reset -> 0 together with red_q)
//   (2) lo_f(t)   == lo_q(t-1), hi_f(t) == hi_q(t-1)   the fold-slice copies are the gather registers one cycle later
//   (3) tc_o(t)   == ps_v(t-1)         the B->C token (DBC, consumer of the valid) meets the fold-slice valid exactly
//   (4) ps_v is the same in every slice
// A difference stops the run ($fatal); the end line counts the active cycles (non-vacuity).
module ot_tp8s_fspipe_assert #(parameter integer NS = 4, FW = 512) (
    input wire clk, rs_p,
    input wire red_q, input wire [NS-1:0] red_f,
    input wire [FW-1:0] lo_q, hi_q, lo_f, hi_f,
    input wire tc_o, input wire [NS-1:0] ps_v);
    reg red_q_d1; reg [FW-1:0] lo_d1, hi_d1; reg psv_d1; reg ok = 0;
    integer n_red = 0, n_v = 0, n_data = 0;
    always @(posedge clk or negedge rs_p) if (!rs_p) begin red_q_d1 <= 1'b0; psv_d1 <= 1'b0; end
        else begin red_q_d1 <= red_q; psv_d1 <= ps_v[0]; end
    always @(posedge clk) begin lo_d1 <= lo_q; hi_d1 <= hi_q; ok <= 1'b1; end
    always @(negedge clk) if (rs_p && ok) begin
        if (red_f !== {NS{red_q_d1}}) $fatal(1, "TP8S_FSPIPE red_f %b vs red_q(t-1) %b t=%0t", red_f, red_q_d1, $time);
        if (lo_f !== lo_d1 || hi_f !== hi_d1) $fatal(1, "TP8S_FSPIPE fold-slice copy differs from gather register(t-1) t=%0t", $time);
        if (tc_o !== psv_d1) $fatal(1, "TP8S_FSPIPE token tc_o %b vs ps_v(t-1) %b t=%0t", tc_o, psv_d1, $time);
        if (ps_v !== {NS{ps_v[0]}}) $fatal(1, "TP8S_FSPIPE ps_v differs between slices %b t=%0t", ps_v, $time);
        if (red_q_d1) n_red = n_red + 1;
        if (psv_d1) n_v = n_v + 1;
        if (lo_f !== {FW{1'b0}}) n_data = n_data + 1;
    end
    final $display("TP8S_FSPIPE checked red=%0d valid=%0d data=%0d", n_red, n_v, n_data);
endmodule
bind ot_coll_tp8_static ot_tp8s_fspipe_assert #(.NS(NS), .FW(FW)) u_fspipe_assert (
    .clk(clk), .rs_p(rs_p), .red_q(red_q), .red_f(red_f), .lo_q(lo_q), .hi_q(hi_q), .lo_f(lo_f), .hi_f(hi_f),
    .tc_o(tc_o), .ps_v(ps_v));
