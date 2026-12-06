`timescale 1ns/1ps
// tb_s81sl_xrt_join (LI-LEAFJOIN 12-06): skew sweep of the 5-valid norm-partial join (define OT_S81SL_LI_NORM_JOIN) of
// ot_s81sl_xrt1.  Each of the 5 beat partials is delayed 0..N cycles (N = 8): (1) single-leaf sweep (leaf k late by d, others 0,
// 5 x 9 sets), (2) every leaf delayed independently at random 0..N (NR sets), (3) back-to-back sets with random gaps.
// Per set the xfin s port must show x_sv for 5 edges with x_si = 0..4 and x_s = the words of leaves 0..4 in leaf order, and
// fault must stay 0.  Prints JOINSET lines, JOINSUM and PASS / FAIL.  Mutants: OT_S81SL_LI_MUT_DROPV / _GROUP must FAIL.
module tb_s81sl_xrt_join #(parameter integer N = 8, parameter integer NR = 3000, parameter integer SEED = 1);
    reg clk = 1'b0; always #0.5 clk = ~clk;
    reg rst_n = 1'b0;
    reg [4:0] p_v = 0; reg [159:0] p_d = 0;
    wire x_sv, fault; wire [6:0] x_si; wire [31:0] x_s;
    ot_s81sl_xrt1 dut (.clk(clk), .rst_n(rst_n), .sid(4'd0), .dl_ev(1'b0), .dl_e(1075'd0), .dl_wv(1'b0), .dl_w(1075'd0),
        .dl_vv(1'b0), .dl_vb(275'd0), .ci_dir(), .ci_b(), .c_v(), .c_d(), .sw_v(), .sw_a(), .sw_m(), .sw_d(),
        .lo_v(5'd0), .lo_d(1280'd0), .p_v(p_v), .p_d(p_d), .rb_v(), .rb_d(), .e_v(5'd0), .e_c(10'd0), .e_d(480'd0),
        .eg_v(1'b0), .eg_c(2'd0), .eg_d(32'd0), .g_v(), .g_c(), .g_d(), .x_go(), .x_mode(), .x_eps(), .x_scale(),
        .x_sv(x_sv), .x_si(x_si), .x_s(x_s), .x_rbv(1'b0), .x_rbd(32'd0), .is_v(), .is_d(), .cfg_v(), .cfg_d(), .fault(fault));
    // expected-set queue and monitor
    reg [31:0] expw [0:4]; reg [31:0] gotw [0:4]; integer gn = 0; integer sets_ok = 0, sets_bad = 0, nexp = 0, ngot_sets = 0;
    reg [31:0] q_w [0:65535][0:4]; integer qh = 0, qt = 0;     // expected word sets in issue order
    integer errs = 0; reg flt = 0;
    always @(posedge clk) begin
        if (fault) flt <= 1'b1;
        if (x_sv) begin
            if (x_si !== gn[6:0]) begin errs = errs + 1; $display("JOINERR x_si %0d expected %0d", x_si, gn); end
            gotw[gn] = x_s; gn = gn + 1;
            if (gn == 5) begin
                gn = 0; ngot_sets = ngot_sets + 1;
                if (qh == qt) begin errs = errs + 1; $display("JOINERR unexpected set"); end
                else begin
                    begin : cmp integer q; reg ok; ok = 1;
                        for (q = 0; q < 5; q = q + 1) if (gotw[q] !== q_w[qh][q]) ok = 0;
                        if (ok) sets_ok = sets_ok + 1; else begin sets_bad = sets_bad + 1; errs = errs + 1;
                            $display("JOINERR set %0d words %h %h %h %h %h", qh, gotw[0], gotw[1], gotw[2], gotw[3], gotw[4]); end
                    end
                    qh = qh + 1;
                end
            end
        end
    end
    reg [63:0] rs = 64'h9E3779B97F4A7C15 ^ SEED;
    function automatic [31:0] r32(); rs = rs ^ (rs << 13); rs = rs ^ (rs >> 7); rs = rs ^ (rs << 17); r32 = rs[31:0]; endfunction
    // issue one set: leaf k fires its single-cycle valid at base + dly[k]; one task call = whole set, returns after the last
    integer dl [0:4];
    task automatic issue_set(input integer tag);
        integer c, k, mx; reg [31:0] w [0:4];
        begin
            mx = 0; for (k = 0; k < 5; k = k + 1) begin w[k] = r32() ^ (tag * 32'h01000193); q_w[qt][k] = w[k]; if (dl[k] > mx) mx = dl[k]; end
            qt = qt + 1;
            for (c = 0; c <= mx; c = c + 1) begin
                p_v = 5'd0;
                for (k = 0; k < 5; k = k + 1) if (dl[k] == c) begin p_v[k] = 1'b1; p_d[32 * k +: 32] = w[k]; end
                @(posedge clk); #0.1;
            end
            p_v = 5'd0;
        end
    endtask
    task automatic idle(input integer n); integer i; begin for (i = 0; i < n; i = i + 1) begin @(posedge clk); #0.1; end end endtask
    integer i, k, d, gap;
    initial begin
        repeat (6) @(posedge clk); #0.1; rst_n = 1'b1; idle(8);
        for (k = 0; k < 5; k = k + 1) for (d = 0; d <= N; d = d + 1) begin
            for (i = 0; i < 5; i = i + 1) dl[i] = 0; dl[k] = d; issue_set(1 + k * 16 + d); idle(24);
        end
        for (i = 0; i < NR; i = i + 1) begin
            for (k = 0; k < 5; k = k + 1) dl[k] = r32() % (N + 1);
            issue_set(1000 + i); idle(16 + (r32() % 8));      // the set fully drains (5 outputs) before the next starts
        end
        // back-to-back: next set starts right after the previous set's last partial (gap 6..9 edges: the 5-edge xfin serialisation of the previous set must end first)
        for (i = 0; i < 400; i = i + 1) begin
            for (k = 0; k < 5; k = k + 1) dl[k] = r32() % (N + 1);
            issue_set(9000 + i); gap = r32() % 4; idle(6 + gap);
        end
        idle(60);
        $display("JOINSUM sets_exp=%0d sets_got=%0d ok=%0d bad=%0d errs=%0d fault=%0d", qt, ngot_sets, sets_ok, sets_bad, errs, flt);
        if (errs == 0 && qt == ngot_sets && !flt) $display("PASS"); else $display("FAIL");
        $finish;
    end
    initial begin #2000000; $display("TIMEOUT"); $display("FAIL"); $finish; end
endmodule
