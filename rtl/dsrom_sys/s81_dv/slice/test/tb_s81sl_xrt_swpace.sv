`timescale 1ns/1ps
// RD-C1X-BUS: the RD row-pair unpacker paced for the leaf-down link (SWPACE = 2) against SWPACE = 1: same RD beats in,
// same per-leaf write sequence (a, m, d) out, never two sw_v of a leaf in consecutive cycles, no fault.
// -DOT_S81SL_XR_MUT_NOPACE must FAIL.
module tb_s81sl_xrt_swpace;
    localparam integer W = 1104;
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0; reg dl_ev = 0; reg [W-1:0] dl_e = 0;
    wire [4:0] sv1, sv2; wire [49:0] a1, a2; wire [39:0] m1, m2; wire [1279:0] d1, d2; wire f1, f2;
`define XRT(P, N, SV, SA, SM, SD, F) \
    ot_s81sl_xrt #(.HB(0), .SWPACE(P)) N (.clk(clk), .rst_n(rst_n), .sid(4'd3), .dl_ev(dl_ev), .dl_e(dl_e[W-29:1]), \
        .dl_wv(1'b0), .dl_w('0), .dl_vv(1'b0), .dl_vb('0), .bi('0), .lo_v('0), .lo_d('0), .p_v('0), .p_d('0), .e_v('0), \
        .e_c('0), .e_d('0), .eg_v(1'b0), .eg_c('0), .eg_d('0), .x_rbv(1'b0), .x_rbd('0), .sw_v(SV), .sw_a(SA), .sw_m(SM), \
        .sw_d(SD), .fault(F))
    `XRT(1, u1, sv1, a1, m1, d1, f1);
    `XRT(2, u2, sv2, a2, m2, d2, f2);
    reg [273:0] q1 [0:4][0:4095], q2 [0:4][0:4095];
    integer n1 [0:4], n2 [0:4]; integer k, i, t, leaf, pairs, bad = 0, total = 0;
    reg [4:0] prev2 = 0;
    always @(negedge clk) begin
        for (k = 0; k < 5; k = k + 1) begin
            if (sv1[k]) begin q1[k][n1[k]] = {a1[10*k +: 10], m1[8*k +: 8], d1[256*k +: 256]}; n1[k] = n1[k] + 1; end
            if (sv2[k]) begin q2[k][n2[k]] = {a2[10*k +: 10], m2[8*k +: 8], d2[256*k +: 256]}; n2[k] = n2[k] + 1; end
            if (sv2[k] && prev2[k]) bad = bad + 1;
        end
        prev2 = sv2;
    end
    initial begin
        for (k = 0; k < 5; k = k + 1) begin n1[k] = 0; n2[k] = 0; end
        repeat (5) @(negedge clk); rst_n = 1; repeat (10) @(negedge clk);
        for (t = 0; t < 600; t = t + 1) begin
            leaf = $urandom % 5; pairs = $urandom % 4;
            dl_e = '0; dl_e[0] = 1'b1; dl_e[3:1] = 3'd4; dl_e[8:4] = 5'd1; dl_e[21 +: 16] = 16'd1 << 3;
            dl_e[37 +: 3] = leaf; dl_e[40 +: 10] = ($urandom % 256) * 2; dl_e[50 +: 2] = pairs;
            for (i = 0; i < 32; i = i + 1) dl_e[52 + 32 * i +: 32] = $urandom;
            dl_ev = 1'b1; @(negedge clk); dl_ev = 1'b0;
            total = total + pairs + 1;
            repeat (2 * pairs + 2 + ($urandom % 3)) @(negedge clk);     // calendar spacing for the paced unpacker
        end
        repeat (30) @(negedge clk);
        i = 0;
        for (k = 0; k < 5; k = k + 1) begin
            if (n1[k] != n2[k]) bad = bad + 1;
            for (t = 0; t < n1[k]; t = t + 1) if (q1[k][t] !== q2[k][t]) bad = bad + 1;
            i = i + n1[k];
        end
        if (i != total || f1 !== 1'b0 || f2 !== 1'b0) bad = bad + 1;
        $display("SWPACE writes=%0d expected=%0d fault=%b%b errors=%0d", i, total, f1, f2, bad);
        if (bad == 0) $display("PASS"); else $display("FAIL");
        $finish;
    end
endmodule
