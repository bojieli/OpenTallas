`timescale 1ns/1ps
// ot_hdc_fp32_mul_lat L3S2=1 and ot_hdc_fp32_add_lat SENTB1=1 against the same modules with the option off:
// same valid, same value, same error bits in the same cycle.  L = LAT; BAD=1 flips one input bit once and must be reported.
// iverilog -g2012 -P tb_ot_hdc_fp32_retime.L=5 -o t tb_ot_hdc_fp32_retime.sv ot_hdc_fp32_mul_lat.sv ot_hdc_fp32_add_lat.sv \
//          ot_hdc_fastfp.sv ot_hdc_prefix.sv && vvp t
module tb_ot_hdc_fp32_retime;
    parameter integer L = 5, BAD = 0, N = 20000;
    reg clk = 0, rn = 0, v = 0; reg [31:0] a = 0, b = 0;
    integer n = 0, em = 0, ea = 0, nv = 0;
    wire bad = (BAD != 0) && (n == N / 2);
    wire [31:0] m0, m1, s0, s1; wire [1:0] me0, me1, se0, se1; wire mv0, mv1, sv0, sv1;
    always #1 clk = ~clk;
    ot_hdc_fp32_mul_lat #(.LAT(L), .DRST(0), .L3S2(0)) um0 (clk, rn, v, a, b, m0, me0, mv0);
    ot_hdc_fp32_mul_lat #(.LAT(L), .DRST(0), .L3S2(1)) um1 (clk, rn, v, a, b ^ {31'd0, bad}, m1, me1, mv1);
    ot_hdc_fp32_add_lat #(.LAT(L), .SENTB1(0)) ua0 (.clk(clk), .rst_n(rn), .valid_in(v), .a(a), .b(b), .y(s0), .err(se0), .valid_out(sv0));
    ot_hdc_fp32_add_lat #(.LAT(L), .SENTB1(1)) ua1 (.clk(clk), .rst_n(rn), .valid_in(v), .a(a), .b(b ^ {31'd0, bad}), .y(s1), .err(se1), .valid_out(sv1));
    function [31:0] g(input integer k); reg [31:0] r; begin
        r = $urandom;
        case (k % 8)                          // random, near one, zero / subnormal, special exponents, cancelling pairs
            0, 1, 2: g = r;
            3: g = {r[31], 7'h3f, r[23:0]};
            4: g = {r[31], 8'd0, r[22:0]};
            5: g = {r[31], 31'd0} | (32'd1 << (r[4:0] % 23));
            6: g = {r[31], r[7:0], {23{r[8]}}};
            default: g = {r[31], {8{r[8]}}, r[22:0] & {23{r[9]}}};
        endcase end
    endfunction
    always @(negedge clk) begin
        if (rn) begin
            if (mv0 !== mv1 || (mv0 && {m0, me0} !== {m1, me1})) em = em + 1;
            if (sv0 !== sv1 || (sv0 && {s0, se0} !== {s1, se1})) ea = ea + 1;
            if (mv0) nv = nv + 1;
        end
        n = n + 1;
        if (n == 8) rn = 1;
        v = (n > 8) && ($urandom % 8 != 0);
        a = g($urandom & 7);
        b = ($urandom % 4 == 0) ? {~a[31], a[30:0]} ^ ($urandom & 32'h7) : g($urandom & 7);
        if (BAD != 0 && n == N / 2) begin v = 1; a = 32'h3f812345; b = 32'h3f854321; end
        if (n == N) begin
            $display("RESULT L=%0d BAD=%0d checked=%0d mul_errors=%0d add_errors=%0d %s", L, BAD, nv, em, ea,
                     (BAD == 0) ? ((em + ea == 0 && nv > N / 2) ? "PASS" : "FAIL") : ((em > 0 && ea > 0) ? "PASS (reported)" : "FAIL (missed)"));
            $finish;
        end
    end
endmodule
