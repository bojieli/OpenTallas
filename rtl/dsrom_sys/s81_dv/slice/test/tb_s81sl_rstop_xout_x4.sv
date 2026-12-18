`timescale 1ns/1ps
// S81-DSDV-OUTLINE 12-17: FOUR-STATE (X propagation) check of the ring stop XOUT stages (run with iverilog, NOT Verilator: Verilator is 2-state).
// DUT = ot_s81sl_rstopt_xo with XOUT = `TB_X4_K, every input driven 0 / defined from time 0, rst_n low for 6 edges, then sparse beats.
//   * from the 1st edge of the reset on, the relay valid bits ro_e[0] / ro_w[0] must be exactly 0 (not X) for as long as rst_n is low;
//   * from K + 6 edges after the release ro_e / ro_w / vo / fault / dl_*v must have no X bit (the unreset XOUT data stages are flushed by
//     defined data).  The g_* / nx_* payload outputs are not judged: with this crude stimulus they carry X in the unchanged design too (K = 0).
// The no-reset mutant (+define+OT_S81SL_RSTOP_MUT_XORST) must FAIL (its valid bits stay X).  Verdict: PASS x4 K=<k> / FAIL x4 K=<k> <n> bad.
`ifndef TB_X4_K
`define TB_X4_K 2
`endif
module tb_s81sl_rstop_xout_x4;
    localparam integer W = 1104, V = 276;
    reg clk = 1'b0; always #0.5 clk = ~clk;
    reg rst_n = 1'b0;
    reg [W-1:0] ri_w = 0, ri_e = 0, ci_b = 0; reg [V-1:0] vi = 0;
    reg [4:0] xf_v = 0, xf_s = 0; reg [5*V-1:0] xf = 0; reg [172:0] nx_eo = 0, nx_wo = 0; reg [2:0] ci_dir = 0;
    wire [W-1:0] ro_e, ro_w, dl_e, dl_w; wire [V-1:0] vo, dl_vb; wire [172:0] nx_wi, nx_ei;
    wire [2:0] g_v, g_fam; wire [20:0] g_idx; wire [3071:0] g_d; wire dl_ev, dl_wv, dl_vv, fault;
    ot_s81sl_rstopt_xo #(.XOUT(`TB_X4_K)) u (.clk(clk), .rst_n(rst_n), .sid(4'd5), .ri_w(ri_w), .ri_e(ri_e), .ro_e(ro_e), .ro_w(ro_w),
        .vi(vi), .vo(vo), .xf_v(xf_v), .xf_s(xf_s), .xf(xf), .nx_wi(nx_wi), .nx_ei(nx_ei), .nx_eo(nx_eo), .nx_wo(nx_wo),
        .g_v(g_v), .g_fam(g_fam), .g_idx(g_idx), .g_d(g_d), .dl_ev(dl_ev), .dl_e(dl_e), .dl_wv(dl_wv), .dl_w(dl_w), .dl_vv(dl_vv),
        .dl_vb(dl_vb), .ci_dir(ci_dir), .ci_b(ci_b), .fault(fault));
    integer cyc = 0, rel = -1, bad = 0, nv = 0;
    reg [W-1:0] b;
    always @(posedge clk) begin
        cyc <= cyc + 1;
        #0.1;
        if (!rst_n && cyc >= 1) begin
            nv = nv + 1;
            if (ro_e[0] !== 1'b0 || ro_w[0] !== 1'b0) begin bad = bad + 1; if (bad < 6) $display("X4 cyc %0d valid bits during reset: ro_e[0]=%b ro_w[0]=%b", cyc, ro_e[0], ro_w[0]); end
        end
        if (rel >= 0 && cyc >= rel + `TB_X4_K + 6) begin
            if ((^{ro_e, ro_w, vo, dl_ev, dl_wv, dl_vv, fault}) === 1'bx) begin bad = bad + 1; if (bad < 6) $display("X4 cyc %0d X on an output after reset: ro_e=%b ro_w=%b vo=%b nxw=%b nxe=%b gv=%b gfam=%b gidx=%b dlev=%b dlwv=%b dlvv=%b flt=%b", cyc, ^ro_e, ^ro_w, ^vo, ^nx_wi, ^nx_ei, ^g_v, ^g_fam, ^g_idx, dl_ev, dl_wv, dl_vv, fault); end
        end
    end
    integer k;
    initial begin
        repeat (6) @(negedge clk);
        rst_n = 1'b1; rel = cyc;
        repeat (12) @(negedge clk);
        for (k = 0; k < 60; k = k + 1) begin
            @(negedge clk);
            b = 0; if (k % 7 == 0) begin b[0] = 1'b1; b[3:1] = k % 4; b[8:4] = k % 8; b[63:16] = {48{k[0]}}; end
            ri_w = b; ri_e = (k % 5 == 0) ? b : 0;
            vi = (k % 9 == 0) ? 276'd1 : 276'd0;
        end
        repeat (12) @(negedge clk);
        if (nv < 1) begin bad = bad + 1; $display("X4 reset samples not exercised"); end
        if (bad == 0) $display("PASS x4 K=%0d", `TB_X4_K); else $display("FAIL x4 K=%0d %0d bad", `TB_X4_K, bad);
        $finish;
    end
endmodule
