`timescale 1ns/1ps
// RD-SVC-LO-MEM bench: dsdv_svc_att request path.  att_a = the pristine share (HEAD), att_c = the patched share with the
// new defines off (must equal att_a on every output, every cycle), att_b = patched with OT_RD_SLICE + OT_RDMEM_WQ.
// Same q / host-word stream (q words and host words >= 4 cycles apart: the rate contract), one controller model per
// copy (credit 3 cycles, write done 5 cycles after a request).  b's two 88-b links go through ot_rdmem_rqdes.
// PASS: per PC and request kind, b's request words equal a's, in order; no read of b passes a pushed write; no
// wq overflow / rate fault; no link framing fault; c == a.
module tb_rd_wq;
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0;
    integer SEED = 1, NCYC = 120000, cyc = 0;
    reg [31:0] rng;
    function automatic [31:0] rnd(); rng = rng ^ (rng << 13); rng = rng ^ (rng >> 17); rng = rng ^ (rng << 5); rnd = rng; endfunction

    localparam [3:0] SID = 4'd3, TILE = 4'd5;
    reg q_v = 0; reg [511:0] q_d = 0; reg hw_v = 0; reg [290:0] hw_d = 0;
    wire [1:0] a_qrk, a_qwd, b_qrk, b_qwd, c_qrk, c_qwd;
    wire [681:0] a_qrq, c_qrq; wire [175:0] b_qrq;
    wire [1:0] a_hcr, b_hcr, c_hcr, a_hack, b_hack, c_hack;
    wire [31:0] a_fc, b_fc, c_fc;
`define PORTS(P) \
        .clk(clk), .rst_n(rst_n), .sid(SID), .tile(TILE), .gd(8'd17), .pvs(8'd40), .root(1'b0), \
        .q_v(q_v), .q_d(q_d), .hw_v(hw_v), .hw_d(hw_d), .qrq(P``_qrq), .qrk(P``_qrk), .qwd(P``_qwd), .qrv(2'b00), \
        .qr_data(512'd0), .qr_tag(34'd0), .qr_beat(8'd0), .hcr(P``_hcr), .hack(P``_hack), .fault_code(P``_fc)
    att_a #(.H(8), .DIE_ID(0)) ua (`PORTS(a));
    att_b #(.H(8), .DIE_ID(0)) ub (`PORTS(b));
    att_c #(.H(8), .DIE_ID(0)) uc (`PORTS(c));

    // ---------------------------------------------------------------- receivers
    wire [340:0] b_rq [0:1]; wire [1:0] b_lf;
    for (genvar p = 0; p < 2; p = p + 1) begin : g_rx
        ot_rdmem_rqdes u_des (.clk(clk), .rst_n(rst_n), .rx(b_qrq[88*p +: 88]), .rq(b_rq[p]), .fault(b_lf[p]));
    end

    // ---------------------------------------------------------------- controller models
    reg [1:0] ak [0:2], aw [0:4], bk [0:2], bw [0:4], ck_ [0:2], cw [0:4];
    assign a_qrk = ak[2], a_qwd = aw[4], b_qrk = bk[2], b_qwd = bw[4], c_qrk = ck_[2], c_qwd = cw[4];
    integer i;
    always @(posedge clk) begin
        for (i = 2; i > 0; i = i - 1) begin ak[i] <= ak[i-1]; bk[i] <= bk[i-1]; ck_[i] <= ck_[i-1]; end
        for (i = 4; i > 0; i = i - 1) begin aw[i] <= aw[i-1]; bw[i] <= bw[i-1]; cw[i] <= cw[i-1]; end
        ak[0] <= rst_n ? {a_qrq[341], a_qrq[0]} : 2'b00;
        aw[0] <= rst_n ? {a_qrq[341] & a_qrq[342], a_qrq[0] & a_qrq[1]} : 2'b00;
        ck_[0] <= rst_n ? {c_qrq[341], c_qrq[0]} : 2'b00;
        cw[0] <= rst_n ? {c_qrq[341] & c_qrq[342], c_qrq[0] & c_qrq[1]} : 2'b00;
        bk[0] <= rst_n ? {b_rq[1][0], b_rq[0][0]} : 2'b00;
        bw[0] <= rst_n ? {b_rq[1][0] & b_rq[1][1], b_rq[0][0] & b_rq[0][1]} : 2'b00;
    end

    // ---------------------------------------------------------------- scoreboards
    function automatic integer kind(input [340:0] r);
        if (!r[1]) kind = 4 + r[52:51];
        else if (r[52:36] == 17'h1ffff) kind = 0;
        else if (&r[84:53]) kind = 1 + r[2];
        else kind = 3;
    endfunction
    reg [340:0] qa [0:13][$], qb [0:13][$];
    integer na [0:13], nb [0:13];
    integer err = 0, errc = 0, viol = 0, lf = 0, cmp = 0;
    integer pend_cnt [0:1];
    task automatic drain_cmp();
        for (integer k = 0; k < 14; k++)
            while (qa[k].size() > 0 && qb[k].size() > 0) begin
                reg [340:0] x, y; x = qa[k].pop_front(); y = qb[k].pop_front(); cmp++;
                if (x !== y) begin err++; if (err < 5) $display("MISMATCH pc%0d kind%0d n%0d a=%h b=%h", k / 7, k % 7, cmp, x, y); end
            end
    endtask
    always @(posedge clk) if (rst_n) begin
        for (integer p = 0; p < 2; p++) begin
            if (a_qrq[341*p]) begin qa[7*p + kind(a_qrq[341*p +: 341])].push_back(a_qrq[341*p +: 341]); na[7*p + kind(a_qrq[341*p +: 341])]++; end
            if (b_rq[p][0])   begin qb[7*p + kind(b_rq[p])].push_back(b_rq[p]); nb[7*p + kind(b_rq[p])]++; end
            if (b_lf[p]) lf++;
        end
        drain_cmp();
        // writes before reads on b
        for (integer p = 0; p < 2; p++) begin
            for (integer k = 0; k < 3; k++) if (ub.wpush[k] && ub.wpush_pc[k] == p[0]) pend_cnt[p]++;
            if (ub.nv[p]) begin
                if (ub.npop[p] != 3'd7) pend_cnt[p]--;
                else if (pend_cnt[p] != 0) viol++;
            end
        end
    end
    // c against a: every request-path output, every cycle
    always @(negedge clk) if (rst_n) begin
        if (c_qrq !== a_qrq || c_hcr !== a_hcr || c_hack !== a_hack || c_fc !== a_fc) errc++;
    end

    // ---------------------------------------------------------------- stimulus
    integer left = 0, gap = 0, fgap = 0, sent_hw = 0, ret_hw = 0, hwgap = 0;
    reg [3:0] ftype;
    function automatic [20:0] own_pos();
        reg [20:0] p;
        p = 21'(rnd());
        p[3:0] = SID ^ p[7:4] ^ p[11:8] ^ p[15:12] ^ p[19:16];
        own_pos = p;
    endfunction
    function automatic [29:0] own_sector();
        reg [29:0] s; reg [29:0] x;
        do begin s = 30'(rnd()); x = (s >> 2) ^ (s >> 7) ^ (s >> 12); end while (x[4:1] != SID);
        own_sector = s;
    endfunction
    integer k;
    always @(posedge clk) if (rst_n) ret_hw <= ret_hw + b_hcr;
    always @(negedge clk) begin
        cyc = cyc + 1;
        if (cyc == 8) rst_n = 1;
        q_v = 0; hw_v = 0;
        if (gap > 0) gap--;
        if (fgap > 0) fgap--;
        if (hwgap > 0) hwgap--;
        if (cyc > 20 && cyc < NCYC - 2000) begin
            if (gap == 0 && left > 0) begin
                q_v = 1; for (k = 0; k < 16; k++) q_d[32*k +: 32] = rnd();
                left--; gap = 4 + ((rnd() % 4 == 0) ? rnd() % 4 : 0);
                if (left == 0) fgap = 100 + rnd() % 150;
            end else if (gap == 0 && left == 0 && fgap == 0) begin
                integer r;
                q_v = 1; for (k = 0; k < 16; k++) q_d[32*k +: 32] = rnd();
                r = rnd() % 100;
                ftype = r < 45 ? 4'd3 : r < 75 ? 4'd15 : r < 85 ? 4'd2 : r < 93 ? 4'd7 : 4'd12;
                left = ftype == 4'd3 ? 6 + rnd() % 12 : ftype == 4'd15 ? 1 : ftype == 4'd7 ? 1 + rnd() % 3 : 0;
                q_d[511:508] = ftype; q_d[506:503] = 4'b0001; q_d[491:480] = 12'(left);
                q_d[88:81] = 8'(1 + rnd() % 31); q_d[98:89] = 10'(rnd() % 32);
                if (ftype == 4'd15 && rnd() % 4 != 0) q_d[479:459] = own_pos();
                gap = 4;
                if (left == 0) fgap = 100 + rnd() % 150;
            end
            if (hwgap == 0 && sent_hw - ret_hw < 8 && rnd() % 12 == 0) begin
                hw_v = 1;
                hw_d = {rnd(), rnd(), rnd(), rnd(), rnd(), rnd(), rnd(), rnd(), rnd(), 3'(rnd())};
                hw_d[288] = 1'b1; hw_d[290:289] = 2'(rnd() % 2);
                hw_d[285:256] = own_sector(); hw_d[287:286] = 2'b00;
                sent_hw++; hwgap = 4;
            end
        end
        if (cyc == NCYC) begin
            integer tot, wr;
            tot = 0; wr = 0;
            for (k = 0; k < 14; k++) begin
                tot += na[k]; if (k % 7 < 4) wr += na[k];
                if (na[k] != nb[k]) begin err++; $display("COUNT pc%0d kind%0d a=%0d b=%0d", k / 7, k % 7, na[k], nb[k]); end
                $display("COV pc%0d kind%0d n=%0d", k / 7, k % 7, na[k]);
            end
            $display("RDWQ seed=%0d compared=%0d writes=%0d mismatch=%0d order_viol=%0d link_fault=%0d offdiff=%0d fc_a=%08x fc_b=%08x verdict=%s",
                     SEED, cmp, wr, err, viol, lf, errc, a_fc, b_fc,
                     (err == 0 && viol == 0 && lf == 0 && errc == 0 && !b_fc[0] && wr > 500) ? "PASS" : "FAIL");
            $finish;
        end
    end
    initial begin
        void'($value$plusargs("seed=%d", SEED));
        rng = 32'h1234567 + 32'(SEED) * 32'h9e3779b1;
        for (k = 0; k < 14; k++) begin na[k] = 0; nb[k] = 0; end
        pend_cnt[0] = 0; pend_cnt[1] = 0;
    end
endmodule
