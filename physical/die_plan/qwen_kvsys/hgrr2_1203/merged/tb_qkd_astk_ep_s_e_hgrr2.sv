`timescale 1ns/1ps
// KV-HGRR2: the generated leaf bench (rtl/test/kv_plan_leaves_1023/tb_qkd_astk_ep_s_e.sv, left byte-identical for the main leaf) for the
// MERGED hg leaf: original qkd_astk_ep_s against hgrr2_1203/leaves/qkd_astk_ep_s_e.sv, same random stimulus, every output every cycle.
// Exactly two masks, nothing else is excused:
//  M1 strap pipe fill: compare cycle 9 only (inside the first reset, released after cycle 11), fields zo[650:139] (the row passed along)
//     and zo[138:11] (the 4 chunk sums) only: the two data fields selected by `first`.  A1 reads `first` through two strap stages where the
//     original had one; at edge 2 after power-up the second stage still holds the unfilled pipe's value, so row_in_q and the adder operand
//     differ for that one edge and show one adder latency later.  Tags, token and valid bits (zo[10:0]) and every other cycle must match.
//  M2 next-edge read-after-write of a score word (write on edge n, read of the same word of the same memory on edge n+1): A3 stages the
//     write, so that read returns the old word.  Only the four 32-b score fields of xa on the compare after such a read are excused.
//     The die's static schedule does not issue it and nothing proves that from RTL, so the leaf detects it: every such event must raise
//     rawg_hit (and thereby the sticky fault); rawg_hit without an event, or sqg_hit with this constant strap, fails.
// TMUT 1 = mutant (the original gets eo + 1).  +SQV=n selects the strap.
module tb_qkd_astk_ep_s_e #(parameter integer TMUT = 0);
    integer SQV = 0;
    reg clk = 0;
    always #5 clk = ~clk;
    reg rstv = 0;
    reg [15:0] i_cal_exp;
    reg [7:0] i_eo;
    reg [4:0] i_sq;
    reg [411:0] i_so;
    reg  i_sf;
    reg [571:0] i_qi;
    reg [266:0] i_xi;
    reg [650:0] i_zi;
    reg [521:0] i_ri;
    reg [135:0] i_xe;
    wire [632:0] r_si, d_si;
    wire [266:0] r_xo, d_xo;
    wire [650:0] r_zo, d_zo;
    wire [263:0] r_xa, d_xa;
    qkd_astk_ep_s #() u_ref (.cal_exp(i_cal_exp), .eo(8'(9 * (SQV % 8) + 3 * ((SQV % 8) + (SQV % 8) / 2) + TMUT)), .ck(clk), .rst_n(rstv), .sq(i_sq), .so(i_so), .sf(i_sf), .si(r_si), .qi(i_qi), .xi(i_xi), .xo(r_xo), .zi(i_zi), .zo(r_zo), .ri(i_ri), .xa(r_xa), .xe(i_xe));
    qkd_astk_ep_s_e #() u_dut (.cal_exp(i_cal_exp), .ck(clk), .rst_n(rstv), .sq(i_sq), .so(i_so), .sf(i_sf), .si(d_si), .qi(i_qi), .xi(i_xi), .xo(d_xo), .zi(i_zi), .zo(d_zo), .ri(i_ri), .xa(d_xa), .xe(i_xe));
    integer cyc, errs, w, n_m1, n_m2, n_raw;
    reg p0 = 0, p1 = 0, raw_now = 0, raw_d = 0, raw_seen = 0; reg [7:0] pa;
    always @(posedge clk) raw_d <= raw_now;      // the read data reaches xa one edge after the read
    always @(posedge clk) begin   // the event of M2, seen on the ORIGINAL leaf's memories
        raw_now <= (rstv && p0 && u_ref.u_sc0.r_ce_in === 1'b1 && pa == u_ref.u_sc0.r_addr_in) ||
                   (rstv && p1 && u_ref.u_sc1.r_ce_in === 1'b1 && pa == u_ref.u_sc1.r_addr_in);
        p0 <= u_ref.u_sc0.w_ce_in === 1'b1; p1 <= u_ref.u_sc1.w_ce_in === 1'b1; pa <= u_ref.u_sc0.w_addr_in;
    end
    function automatic [263:0] noscore(input [263:0] x);
        integer g; begin noscore = x; for (g = 0; g < 4; g = g + 1) noscore[66*g + 2 +: 32] = 32'd0; end
    endfunction
    function automatic [650:0] nosum(input [650:0] x);
        begin nosum = x; nosum[650:11] = 640'd0; end
    endfunction
    task automatic drive;
        begin
            for (w = 0; w < $bits(i_cal_exp); w = w + 32) i_cal_exp = {i_cal_exp, 32'($urandom)};
            for (w = 0; w < $bits(i_eo); w = w + 32) i_eo = {i_eo, 32'($urandom)};
            i_sq = 5'(SQV);
            for (w = 0; w < $bits(i_so); w = w + 32) i_so = {i_so, 32'($urandom)};
            for (w = 0; w < $bits(i_sf); w = w + 32) i_sf = {i_sf, 32'($urandom)};
            for (w = 0; w < $bits(i_qi); w = w + 32) i_qi = {i_qi, 32'($urandom)};
            for (w = 0; w < $bits(i_xi); w = w + 32) i_xi = {i_xi, 32'($urandom)};
            for (w = 0; w < $bits(i_zi); w = w + 32) i_zi = {i_zi, 32'($urandom)};
            for (w = 0; w < $bits(i_ri); w = w + 32) i_ri = {i_ri, 32'($urandom)};
            for (w = 0; w < $bits(i_xe); w = w + 32) i_xe = {i_xe, 32'($urandom)};
            i_qi[0] = ($urandom % 64) == 0;
            i_cal_exp = 16'($urandom % 48);
        end
    endtask
    initial begin
        errs = 0; n_m1 = 0; n_m2 = 0; n_raw = 0;
        if (!$value$plusargs("SQV=%d", SQV)) SQV = 0;
        for (cyc = 0; cyc < 2400; cyc = cyc + 1) begin
            @(negedge clk);
            if (cyc > 0) begin
                if (r_si !== d_si) begin errs = errs + 1;
                    if (errs <= 5) $display("MISMATCH cyc %0d si ref %h dut %h", cyc, r_si, d_si); end
                if (r_xo !== d_xo) begin errs = errs + 1;
                    if (errs <= 5) $display("MISMATCH cyc %0d xo ref %h dut %h", cyc, r_xo, d_xo); end
                if (cyc == 9 && !rstv && r_zo !== d_zo && nosum(r_zo) === nosum(d_zo)) n_m1 = n_m1 + 1;   // M1
                else if (r_zo !== d_zo) begin errs = errs + 1;
                    if (errs <= 5) $display("MISMATCH cyc %0d zo xor %h", cyc, r_zo ^ d_zo); end
                if (raw_now) begin n_raw = n_raw + 1; raw_seen = 1'b1; end
                if (raw_d && r_xa !== d_xa) n_m2 = n_m2 + 1;
                if (!rstv) raw_seen = 1'b0;
                if (u_dut.sqg_hit === 1'b1 || (u_dut.rawg_hit === 1'b1 && !raw_seen) || (raw_now && rstv && u_dut.rawg_hit !== 1'b1)) begin
                    errs = errs + 1; if (errs <= 5) $display("MISMATCH cyc %0d guard sqg %b rawg %b raw_now %b", cyc, u_dut.sqg_hit, u_dut.rawg_hit, raw_now); end
                if (raw_d ? (noscore(r_xa) !== noscore(d_xa)) : (r_xa !== d_xa)) begin errs = errs + 1;   // M2
                    if (errs <= 5) $display("MISMATCH cyc %0d xa ref %h dut %h", cyc, r_xa, d_xa); end
            end
            rstv = !(cyc < 12 || (cyc >= 800 && cyc < 806) || (cyc >= 1700 && cyc < 1702));
            drive;
        end
        $display("MASKED strap_fill_cycles %0d raw_events %0d raw_xa_differs %0d", n_m1, n_raw, n_m2);
        if (errs == 0) $display("PASS tb_qkd_astk_ep_s_e %0d cycles TMUT %0d", cyc, TMUT);
        else $display("FAIL tb_qkd_astk_ep_s_e %0d mismatches TMUT %0d", errs, TMUT);
        $finish;
    end
endmodule
