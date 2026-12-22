`timescale 1ns/1ps
// PR-REVIEW-2 #661: the P.V buffer mechanism alone.  Pointer logic copied from dsdv_svc_att.sv (lines 1121-1142 reset, 1338-1354),
// flop form (as built) against the dsdv_svc_mem_ar form of the PR, plus mutants.  Not the proof of the wrapper: the mechanism only.
module pvq_dut #(parameter integer FORM = 0, parameter integer PVQ = 8, parameter integer PVB = 1064) (
    input wire clk, input wire rn_a, input wire pvown, input wire pv_v, input wire [PVB-1:0] wd, input wire start,
    output wire [PVB-1:0] pb, output reg dr_on, output reg [2:0] p_i, output reg [1:0] flt, output wire [3:0] occ);
    localparam integer PA = $clog2(PVQ);
    reg [PA:0] pvw, pvr; reg [2:0] dbeat;
    assign occ = 4'(pvw - pvr);
    generate
    if (FORM == 0) begin : g_f
        reg [PVB-1:0] pvq [0:PVQ-1];
        always @(posedge clk) if (pv_v) pvq[pvw[PA-1:0]] <= wd;
        assign pb = pvq[pvr[PA-1:0]];
    end else begin : g_m
        // FORM 1 = the PR; 2 = MUT 2 (read late); 3 = MUT 1 (no bypass); 4 = wa order swap; 5 = one word dropped; 6 = DEPTH - 1;
        // 7 = pvr_n without pvown; 8 = bypass compares against the current pointer
        wire [PA:0] pvr_n = (FORM == 7) ? ((dr_on && p_i == 3'd4) ? pvr + 1'b1 : pvr) : ((pvown && dr_on && p_i == 3'd4) ? pvr + 1'b1 : pvr);
        dsdv_svc_mem_ar #(.W(PVB), .DEPTH(FORM == 6 ? PVQ - 1 : PVQ), .AW(PA), .MUT(FORM == 2 ? 2 : FORM == 3 ? 1 : 0)) u_pvq_mem (
            .clk(clk), .ra_n(pvr_n[PA-1:0]), .we(FORM == 5 ? (pv_v && pvw[PA-1:0] != 3'd5) : pv_v),
            .wa(FORM == 4 ? (pvw[PA-1:0] ^ 3'd1) : pvw[PA-1:0]), .wd(wd), .rd(pb));
    end
    endgenerate
    always @(posedge clk or negedge rn_a) begin
        if (!rn_a) begin pvw <= 0; pvr <= 0; p_i <= 0; dr_on <= 0; dbeat <= 0; flt <= 0; end
        else if (pvown) begin
            if (pv_v) begin pvw <= pvw + 1'b1; if ((PA+1)'(pvw - pvr) >= (PA+1)'(PVQ)) flt[0] <= 1'b1; end
            if (start) begin dr_on <= 1'b1; p_i <= 0; dbeat <= 0; end
            if (dr_on) begin
                if (p_i == 3'd0 && pvw == pvr) flt[1] <= 1'b1;
                p_i <= (p_i == 3'd4) ? 3'd0 : p_i + 1'b1;
                if (p_i == 3'd4) begin pvr <= pvr + 1'b1; dbeat <= dbeat + 1'b1; if (dbeat == 3'd7) dr_on <= 1'b0; end
            end
        end
    end
endmodule

module tb_pvq_mini;
    parameter integer NCYC = 2000000;
    localparam integer PVB = 1064, NF = 9;
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0, pvown = 1, pv_v = 0, start = 0; reg [PVB-1:0] wd = 0;
    wire [PVB-1:0] pb [0:NF-1]; wire dr_on [0:NF-1]; wire [2:0] p_i [0:NF-1]; wire [1:0] flt [0:NF-1]; wire [3:0] occ [0:NF-1];
    genvar g;
    generate for (g = 0; g < NF; g = g + 1) begin : g_d
        pvq_dut #(.FORM(g)) u (.clk(clk), .rn_a(rst_n), .pvown(pvown), .pv_v(pv_v), .wd(wd), .start(start), .pb(pb[g]), .dr_on(dr_on[g]), .p_i(p_i[g]), .flt(flt[g]), .occ(occ[g]));
    end endgenerate
    integer SEED = 1, MODE = 0; reg [31:0] rng;
    function automatic [31:0] rnd(); rng = rng ^ (rng << 13); rng = rng ^ (rng >> 17); rng = rng ^ (rng << 5); rnd = rng; endfunction
    integer cyc = 0, k, i, wr_left = 0, burst = 0, wgap = 0;
    integer err [0:NF-1]; integer first [0:NF-1]; integer err_dr [0:NF-1]; integer err_rst [0:NF-1];
    integer c_w = 0, c_empty_rd = 0, c_full = 0, c_ovf = 0, c_f19 = 0, c_coll = 0, c_wr_then_rd = 0, c_rst = 0, c_rst1 = 0, c_drain = 0, c_unown_w = 0, c_own_flip_dr = 0, c_wrap = 0, c_rst_in_dr = 0, c_word = 0;
    reg prev_w_at_rd = 0; reg [7:0] seq = 0;
    initial begin
        if ($value$plusargs("seed=%d", SEED)) ; if ($value$plusargs("mode=%d", MODE)) ;
        rng = 32'h9E37_79B9 ^ SEED; for (i = 0; i < NF; i = i + 1) begin err[i] = 0; first[i] = -1; err_dr[i] = 0; err_rst[i] = 0; end
    end
    // MODE 0 = stress (random writes any time, fill to full and past it, drain starts at random, ownership flips)
    // MODE 1 = job-like (8 beats written, then one 40-word drain, like the compiled window), with rare disturbances
    always @(negedge clk) begin
        pv_v = 0; start = 0;
        for (k = 0; k < 34; k++) wd[32*k +: 32] = rnd(); wd[15:0] = {seq, 8'hA5};
        if (MODE == 0) begin
            if (burst > 0) begin pv_v = 1; burst = burst - 1; end
            else if (rnd() % 6 == 0) pv_v = 1;
            else if (rnd() % 97 == 0) burst = 1 + rnd() % 12;
            if (!dr_on[0] && rnd() % 23 == 0) start = 1;
            if (rnd() % 211 == 0) pvown = ~pvown; else if (!pvown && rnd() % 5 == 0) pvown = 1;
        end else begin
            // MODE 2 = MODE 1 plus ownership flips INSIDE a drain (the only traffic that shows a read pointer advanced without pvown)
            if (MODE == 2) begin if (dr_on[0] && pvown && rnd() % 13 == 0) pvown = 0; else if (!pvown && rnd() % 5 == 0) pvown = 1; end
            if (wgap > 0) wgap = wgap - 1;
            else if (burst > 0) begin pv_v = 1; burst = burst - 1; wgap = rnd() % 7; if (burst == 0 && !dr_on[0]) start = (rnd() % 4 != 0); end
            else if (!dr_on[0] && rnd() % 9 == 0) burst = 8;
            if (!dr_on[0] && occ[0] != 0 && rnd() % 31 == 0) start = 1;
        end
        if (pv_v) seq = seq + 1;
        if (cyc == 5) rst_n = 1;
        if (cyc > 50) begin
            if (wr_left > 0) begin wr_left = wr_left - 1; if (wr_left == 0) rst_n = 1; end
            else if (rnd() % 1500 == 0) begin rst_n = 0; wr_left = (rnd() % 3 == 0) ? 1 : 1 + rnd() % 80; c_rst = c_rst + 1; if (wr_left == 1) c_rst1 = c_rst1 + 1; if (dr_on[0]) c_rst_in_dr = c_rst_in_dr + 1; end
        end
    end
    always @(posedge clk) begin
        cyc <= cyc + 1;
        for (i = 1; i < NF; i = i + 1) begin
            if (cyc > 8 && rst_n) begin
                if (pb[i] !== pb[0] || flt[i] !== flt[0] || dr_on[i] !== dr_on[0] || p_i[i] !== p_i[0]) begin err[i] = err[i] + 1; if (first[i] < 0) first[i] = cyc; end
                if (dr_on[0] && pb[i] !== pb[0]) err_dr[i] = err_dr[i] + 1;
            end else if (cyc > 8 && pb[i] !== pb[0]) err_rst[i] = err_rst[i] + 1;
        end
        if (cyc > 8 && rst_n) begin
            if (pv_v && pvown) c_w = c_w + 1;
            if (pv_v && !pvown) c_unown_w = c_unown_w + 1;
            if (dr_on[0] && p_i[0] == 0 && occ[0] == 0) c_empty_rd = c_empty_rd + 1;
            if (occ[0] == 8) c_full = c_full + 1;
            if (pv_v && pvown && occ[0] >= 8) c_ovf = c_ovf + 1;
            if (dr_on[0] && pvown && pv_v && occ[0] == 0) c_coll = c_coll + 1;                       // write to the row being read
            if (dr_on[0] && pvown && pv_v && occ[0] == 1 && p_i[0] == 4) c_wr_then_rd = c_wr_then_rd + 1;  // write to the row the pointer moves to at this edge
            if (dr_on[0] && !pvown) c_own_flip_dr = c_own_flip_dr + 1;
            if (dr_on[0]) c_word = c_word + 1;
            if (dr_on[0] && p_i[0] == 4) c_drain = c_drain + 1;
        end
        if (cyc == NCYC) begin
            $display("PVQMINI seed=%0d mode=%0d cycles=%0d writes=%0d unowned_writes=%0d drained_beats=%0d drain_words=%0d empty_beat_starts=%0d full_cycles=%0d overflow_writes=%0d write_to_read_row=%0d write_to_next_row_at_move=%0d own_flip_in_drain=%0d resets=%0d one_cycle_resets=%0d resets_in_drain=%0d flt_final=%b",
                     SEED, MODE, cyc, c_w, c_unown_w, c_drain, c_word, c_empty_rd, c_full, c_ovf, c_coll, c_wr_then_rd, c_own_flip_dr, c_rst, c_rst1, c_rst_in_dr, flt[0]);
            for (i = 1; i < NF; i = i + 1)
                $display("PVQMINI form %0d %s mismatch cycles=%0d first=%0d (pb during drain=%0d) pb differs while in reset=%0d", i,
                         i == 1 ? (err[i] == 0 ? "PASS" : "FAIL") : (err[i] != 0 ? "CAUGHT" : "MISSED"), err[i], first[i], err_dr[i], err_rst[i]);
            $finish;
        end
    end
endmodule
