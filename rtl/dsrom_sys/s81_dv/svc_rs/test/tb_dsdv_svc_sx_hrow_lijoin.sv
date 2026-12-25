`timescale 1ns/1ps
// LI-SVCJOIN (12-06): skew-sweep bench of the latency-insensitive join in dsdv_svc_sx_hrow (-DOT_SVC_LIJOIN).  All 16 sid straps
// (hb 0) side by side; every node instance gets word stream A on the source its role ROM names for operand a and stream B,
// delayed SKEW cycles, on operand b's source.  A word = {tag k%32, hash(k)}; one word every PER cycles; NW words.
// +DSKEW=n +DPER=n +DMODE=0 clean | 1 wrong tag on B word 5 | 2 B word 5 valid dropped | 3 (use with small PER/large SKEW: overflow)
// Checks (clean): every joined pair (a_v) is the k-th A word with the k-th B word, count == NW, fault == 0.
// Mutant modes: the instance's fault must be 1 at the end (detected).
module tb_lijoin;
`ifndef NW
`define NW 40
`endif
    reg ck = 0; reg rst = 0;
    always #0.5 ck = ~ck;
    integer skew = 0, per = 3, mode = 0, cyc = 0, err = 0, nodes = 0, faults = 0, joined = 0, skipped = 0, bad_cnt = 0;
    function automatic [268:0] word(input integer sid, input integer k, input integer isb);
        reg [268:0] w;
        begin
            w = {$unsigned(32'(sid * 977 + k * 40503 + isb * 7)), 237'(0)};
            for (int i = 0; i < 269; i += 32) w[i +: 32] = 32'(k * 2654435761 + sid * 97 + i * 13 + isb * 5) ^ 32'h5a5a1234;
            w[268 -: 5] = 5'(k % 32);
            word = w;
        end
    endfunction
    genvar p;
    generate for (p = 0; p < 16; p = p + 1) begin : g_p
        reg [269:0] l_i = 0, gi_n = 0, gi_e = 0, gi_s = 0, gi_w = 0; reg [137:0] z = 0;
        wire [269:0] go_n, go_e, go_s, go_w, rt; wire [137:0] so_n, so_e, so_s, so_w; wire [38:0] t; wire f;
        dsdv_svc_sx_hrow u (.ck(ck), .rst(rst), .sid(4'(p)), .hb(1'b0), .l_i(l_i), .gi_n(gi_n), .gi_e(gi_e), .gi_s(gi_s),
            .gi_w(gi_w), .go_n(go_n), .go_e(go_e), .go_s(go_s), .go_w(go_w), .si_n(z), .si_e(z), .si_s(z), .si_w(z),
            .so_n(so_n), .so_e(so_e), .so_s(so_s), .so_w(so_w), .rt_o(rt), .t_o(t), .fault(f));
        integer ca, cb;   // source codes of operand a / b (1 leaf, 2..5 faces N E S W)
        integer exp_k = 0, nj = 0, pe = 0;
        reg act = 0;
        task automatic drive(input integer code, input [269:0] v);
            case (code) 1: l_i = v; 2: gi_n = v; 3: gi_e = v; 4: gi_s = v; 5: gi_w = v; default: ; endcase
        endtask
        always @(negedge ck) if (act) begin
            integer t0, ka, kb; reg [268:0] wa, wb; reg va, vb;
            t0 = 12;
            drive(ca, 0); drive(cb, 0);
            ka = (cyc - t0); va = (ka >= 0) && (ka % per == 0) && (ka / per < `NW);
            kb = (cyc - t0 - skew); vb = (kb >= 0) && (kb % per == 0) && (kb / per < `NW);
            if (va) begin wa = word(p, ka / per, 0); drive(ca, {1'b1, wa}); end
            if (vb) begin
                wb = word(p, kb / per, 1);
                if (mode == 1 && kb / per == 5) wb[268 -: 5] = wb[268 -: 5] ^ 5'd1;
                if (mode == 2 && kb / per == 5) vb = 0;
                if (vb) drive(cb, {1'b1, wb});
            end
        end
        always @(posedge ck) if (act) begin
            #0.1;
            if (u.a_v) begin
                if (u.a_d !== word(p, exp_k, 0) || u.b_d !== word(p, exp_k, 1)) begin
                    if (mode == 0) begin pe = pe + 1; err = err + 1; if (pe <= 3) $display("MISMATCH sid %0d word %0d", p, exp_k); end
                end
                exp_k = exp_k + 1; nj = nj + 1;
            end
        end
    end endgenerate
    // arm the instances whose role is a node with distinct operand sources
    initial begin : arm
        if (!$value$plusargs("DSKEW=%d", skew)) skew = 0;
        if (!$value$plusargs("DPER=%d", per)) per = 3;
        if (!$value$plusargs("DMODE=%d", mode)) mode = 0;
        rst = 0; repeat (4) @(posedge ck); #0.3 rst = 1; repeat (6) @(posedge ck); #0.2;
        for (int i = 0; i < 16; i++) begin
            // codes read hierarchically (constant straps once sid_q settled)
            case (i)
`define ARM(n) n: begin g_p[n].ca = g_p[n].u.w_ga; g_p[n].cb = g_p[n].u.w_gb; \
               if (g_p[n].u.node && g_p[n].ca != g_p[n].cb && g_p[n].ca != 0 && g_p[n].cb != 0 && g_p[n].ca <= 5 && g_p[n].cb <= 5) begin g_p[n].act = 1; nodes++; end else skipped++; end
            `ARM(0) `ARM(1) `ARM(2) `ARM(3) `ARM(4) `ARM(5) `ARM(6) `ARM(7) `ARM(8) `ARM(9) `ARM(10) `ARM(11) `ARM(12) `ARM(13) `ARM(14) `ARM(15)
            endcase
        end
        repeat (`NW * per + skew + 40) @(posedge ck); #0.3;
`define FIN(n) if (g_p[n].act) begin faults += g_p[n].f; joined += g_p[n].nj; if (mode == 0 && g_p[n].nj != `NW) begin err++; bad_cnt++; end end
        `FIN(0) `FIN(1) `FIN(2) `FIN(3) `FIN(4) `FIN(5) `FIN(6) `FIN(7) `FIN(8) `FIN(9) `FIN(10) `FIN(11) `FIN(12) `FIN(13) `FIN(14) `FIN(15)
        $display("LJ skew %0d per %0d mode %0d nodes %0d skipped %0d joined %0d fault_inst %0d mismatches %0d short %0d", skew, per, mode, nodes, skipped, joined, faults, err, bad_cnt);
        if (mode == 0) $display(err == 0 && faults == 0 && nodes > 0 ? "LJ PASS" : "LJ FAIL");
        else $display(faults == nodes && nodes > 0 ? "LJ DETECTED" : "LJ UNDETECTED");
        $finish;
    end
    always @(posedge ck) cyc <= cyc + 1;
endmodule
