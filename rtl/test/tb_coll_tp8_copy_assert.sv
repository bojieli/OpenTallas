`timescale 1ns/1ps
// QC-TIMING-COLL 12-01 bench-only checker, bound into ot_coll_tp8_static when the timing copies of the fold-slice valid
// and error signals are built (OT_TP8S_REDREP, RED2PRE, PEREP, PFNAN).  Those signals only qualify fault flags, so the
// data-exactness bench cannot see them: here every copy is compared with the signal it replaces, every cycle, and a
// difference stops the run ($fatal).  The end line counts the active cycles (non-vacuity).
module ot_tp8s_copy_assert #(parameter integer NS = 4, FW = 512) (
    input wire clk, rs_p, rs_s,
    input wire red_q, input wire [NS-1:0] red_s,
    input wire red2, input wire [NS-1:0] red2_s,
    input wire [NS-1:0] ps_v, ps_e, input wire [FW-1:0] ps_sum,
    input wire pe_any, input wire [FW-1:0] pf_w);
    integer n_red = 0, n_red2 = 0, n_pf = 0, g;
    reg ref_pe; reg [FW-1:0] ref_pf; reg ref_ok = 0;
    always @(posedge clk or negedge rs_s) if (!rs_s) ref_pe <= 1'b0; else ref_pe <= |(ps_e & ps_v);
    always @(posedge clk) begin
        for (g = 0; g < NS; g = g + 1) ref_pf[g*128 +: 128] <= ps_e[g] ? {4{32'h7fc00000}} : ps_sum[g*128 +: 128];
        ref_ok <= 1'b1;
    end
    always @(negedge clk) begin
        if (rs_p && red_s !== {NS{red_q}}) $fatal(1, "TP8S_COPY red_s %b red_q %b t=%0t", red_s, red_q, $time);
        if (rs_s && red2_s !== {NS{red2}}) $fatal(1, "TP8S_COPY red2_s %b red2 %b t=%0t", red2_s, red2, $time);
        if (rs_s && pe_any !== ref_pe) $fatal(1, "TP8S_COPY pe t=%0t", $time);
        if (ref_ok && pf_w !== ref_pf) $fatal(1, "TP8S_COPY pf_w t=%0t", $time);
        if (rs_p && red_q) n_red = n_red + 1;
        if (rs_s && red2) n_red2 = n_red2 + 1;
        if (ref_pe) n_pf = n_pf + 1;
    end
    final $display("TP8S_COPY checked red=%0d red2=%0d pe=%0d", n_red, n_red2, n_pf);
endmodule
bind ot_coll_tp8_static ot_tp8s_copy_assert #(.NS(NS), .FW(FW)) u_copy_assert (
    .clk(clk), .rs_p(rs_p), .rs_s(rs_s), .red_q(red_q), .red_s(red_s), .red2(red2), .red2_s(red2_s),
    .ps_v(ps_v), .ps_e(ps_e), .ps_sum(ps_sum), .pe_any(pe_any), .pf_w(pf_w));
`ifdef OT_TP8S_WDMUX
// QC-PUB-COLL 12-01: the three SerDes-face write-data mux copies equal the S-ring write-data mux, every cycle.
module ot_tp8s_wdmux_assert #(parameter integer FW = 512) (
    input wire clk, rs_p, input wire [FW-1:0] w_d, input wire [3*FW-1:0] w_df);
    integer n = 0, g;
    always @(negedge clk) if (rs_p) begin
        for (g = 0; g < 3; g = g + 1)
            if (w_df[g*FW +: FW] !== w_d) $fatal(1, "TP8S_WDMUX face %0d copy differs t=%0t", g, $time);
        if (w_d !== {FW{1'b0}}) n = n + 1;
    end
    final $display("TP8S_WDMUX checked nonzero=%0d", n);
endmodule
bind ot_coll_tp8_static ot_tp8s_wdmux_assert #(.FW(FW)) u_wdmux_assert (.clk(clk), .rs_p(rs_p), .w_d(w_d), .w_df(w_df));
`endif
