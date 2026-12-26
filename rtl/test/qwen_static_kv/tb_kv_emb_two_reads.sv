`timescale 1ns/1ps
// Two embedding reads in flight at one PC (qkd_static_kv_pc_es_merge / qkd_embedding_static_pc_strap, 12-25).
// The calendar issues the scale read a few edges behind the code read and takes each answer LAT edges after its issue; the
// controller answers in order, early by a varying amount (refresh in between).  Checked for each beat: slot edge, tag, address, data.
//   +MODE=0 random pairs in both orders, tokens back to back      +MODE=1 one read at a time
//   +MODE=2..6 one illegal event each, the fault must rise: 2 a third read, 3 an answer without a read, 4 a slot without its
//   answer, 5 an uncorrectable answer (er[258]), 6 the controller fault (er[260])
module tb_kv_emb_two_reads;
`ifndef LAT
`define LAT 535
`endif
    localparam integer LAT = `LAT, MERGE = 2, ROW0 = 24427, N = 400;
    reg ck = 0, rst_n = 0; always #1 ck = ~ck;
    integer cyc = 0, mode = 0, seed = 1, errors = 0, i;
    localparam [1:0] ST = 2'd2; localparam [4:0] PC = 5'd23;
    reg iv = 0, half = 0, sc = 0, slot = 0; reg [17:0] tok = 0; reg [5:0] wi = 0; reg [15:0] ep = 0;
    wire [287:0] es; reg [260:0] er = 0;
    wire bv, bh, bs, cor, outs, fault; wire [255:0] bd; wire [17:0] bt; wire [5:0] bw; wire [15:0] be;
    qkd_static_kv_pc_es_merge dut (.ck(ck), .rst_n(rst_n), .pc(PC), .cfg_stack(ST), .wes(288'd0), .emb_boot_ready(1'b1),
        .emb_issue_v(iv), .emb_token(tok), .emb_word_index(wi), .emb_half(half), .emb_scale(sc), .emb_epoch(ep),
        .emb_return_slot(slot), .es(es), .er(er), .beat_v(bv), .beat_data(bd), .beat_token(bt), .beat_word(bw), .beat_half(bh),
        .beat_scale(bs), .beat_epoch(be), .corrected(cor), .emb_outstanding(outs), .fault(fault));
    function automatic [28:0] ad(input [17:0] tk, input s);
        reg [9:0] q; begin q = s ? 10'd384 + {3'd0, tk[17:11]} : tk[9:0];
            ad = {q[9:7], q[1:0], q[6:2], s ? 19'(ROW0 + 148) : 19'(ROW0 + tk[17:10])}; end
    endfunction
    // schedule: issue edges with tags; slot edges = issue + MERGE + LAT
    integer t_iss [0:2*N-1]; reg [41:0] tg [0:2*N-1]; integer nr, ni = 0, ns = 0, nb = 0;
    // controller: in order, answer edge = es edge + LAT - early, early 0..LAT/3, never two on one edge
    reg [255:0] dq [$]; reg [255:0] want [$]; integer tq [$]; integer last_t = 0, a_t; reg [255:0] d;
    reg [41:0] g; integer k, gap, t; reg first;
    initial begin
        void'($value$plusargs("MODE=%d", mode)); void'($value$plusargs("SEED=%d", seed)); void'($urandom(seed));
        nr = 0; t = 60;
        for (i = 0; i < N; i = i + 1) begin
            first = $urandom_range(1); gap = (mode == 1) ? LAT + MERGE + 1 + $urandom_range(9) : 2 + $urandom_range(62);
            for (k = 0; k < 2; k = k + 1) begin
                g[17:0] = {7'($urandom_range(73)), ST, PC, 4'($urandom)};
                g[41] = 0; g[23:18] = {ST, PC[4:1]}; g[24] = PC[0]; g[25] = first ^ k[0]; g[41:26] = 16'(i * 7 + 3);
                if (k == 1) g[17:0] = tg[nr - 1][17:0];
                if (g[25]) begin g[23:18] = 0; g[24] = 0; end
                if (nr >= 2 && t <= t_iss[nr - 2] + LAT + MERGE) t = t_iss[nr - 2] + LAT + MERGE + 1;   // at most two out
                if (nr >= 1 && (mode == 1 || (mode == 3 && nr == 42)) && t <= t_iss[nr - 1] + LAT + MERGE) t = t_iss[nr - 1] + LAT + MERGE + 40;
                tg[nr] = g; t_iss[nr] = t; nr = nr + 1; t = t + gap;
            end
            // next token: the earliest edge that keeps two reads out, sometimes a pause
            t = t_iss[nr - 2] + LAT + MERGE + 1 + ($urandom_range(3) == 0 ? $urandom_range(200) : 0);
            if (t <= t_iss[nr - 1]) t = t_iss[nr - 1] + 1;
        end
        repeat (8) @(negedge ck); rst_n = 1;
    end
    always @(posedge ck) cyc <= cyc + 1;
    // stimulus on the falling edge: value present at the next rising edge
    always @(negedge ck) if (rst_n) begin
        iv = 0; slot = 0;
        if (ni < nr && cyc == t_iss[ni]) begin iv = 1; {ep, sc, half, wi, tok} = tg[ni]; ni = ni + 1; end
        if (ns < nr && cyc == t_iss[ns] + MERGE + LAT) begin slot = 1; ns = ns + 1; end
        if (es[0]) begin
            if (es[285:257] != ad(tg[nb + want.size()][17:0], tg[nb + want.size()][25])) begin errors = errors + 1; if (errors < 9) $display("FAIL address read %0d", nb + want.size()); end
            for (k = 0; k < 8; k = k + 1) d[32*k +: 32] = $urandom;
            a_t = cyc + LAT - $urandom_range(LAT / 3); if (a_t <= last_t) a_t = last_t + 1; last_t = a_t;
            dq.push_back(d); want.push_back(d); tq.push_back(a_t);
        end
        er = 0; er[256:1] = {8{$urandom}};
        if (tq.size() != 0 && cyc == tq[0]) begin er[0] = 1; er[256:1] = dq.pop_front(); void'(tq.pop_front()); end
        if (bv) begin
            if (want.size() == 0 || cyc != t_iss[nb] + MERGE + LAT + 1 || {be, bs, bh, bw, bt} != tg[nb] || bd != want[0])
                begin errors = errors + 1; if (errors < 9) $display("FAIL beat %0d edge %0d tag %h want %h", nb, cyc, {be, bs, bh, bw, bt}, tg[nb]); end
            if (want.size() != 0) void'(want.pop_front()); nb = nb + 1;
        end
        // one illegal event at read 40 / 41 (both out)
        if (mode >= 2 && cyc == t_iss[41] + 3) begin
            if (fault) begin $display("FAIL fault before the event"); $finish; end
            if (mode == 2) begin iv = 1; {ep, sc, half, wi, tok} = tg[40]; end
            if (mode == 6) er[260] = 1;
        end
        if (mode == 3 && cyc == t_iss[41] + MERGE + LAT + 5) begin if (fault) $display("FAIL fault before the event"); er[0] = 1; end
        if (mode == 4 && er[0] && nb == 40) er[0] = 0;
        if (mode == 5 && er[0] && nb == 40) er[258] = 1;
        if (ns == nr && cyc > t_iss[nr - 1] + MERGE + LAT + 8 || (mode >= 2 && cyc > t_iss[41] + 2 * LAT)) begin
            if (mode >= 2) $display("%s mode %0d fault %0d", fault ? "PASS" : "FAIL", mode, fault);
            else begin
                if (nb != nr || outs || fault) begin errors = errors + 1; $display("FAIL beats %0d of %0d outstanding %0d fault %0d", nb, nr, outs, fault); end
                $display("%s mode %0d LAT %0d seed %0d reads %0d errors %0d", errors ? "FAIL" : "PASS", mode, LAT, seed, nr, errors);
            end
            $finish;
        end
    end
endmodule
