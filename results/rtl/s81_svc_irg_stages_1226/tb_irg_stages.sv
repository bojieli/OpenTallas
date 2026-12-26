`timescale 1ns/1ps
// tb_irg_stages: lockstep of the index engine without stages (dsdv_idx_rg3_ref) and with stages (dsdv_idx_rg3):
// same q / s chains, own memory model each; qo, so and fault must be equal on EVERY edge, and both faults 0.
module hbm #(parameter integer SEED = 1) (input wire ck, input wire rst, input wire [29:0] kb, input wire [7:0] lat, input wire [3:0] gap,
    input wire [183:0] rq, output reg [1087:0] rr);
    // one lane a pseudo-channel: request queue, one beat an edge with random pauses, fixed lane latency behind it
    reg [44:0] f [0:3][0:63]; reg [6:0] w [0:3], r [0:3]; reg [3:0] bt [0:3];
    reg [271:0] dl [0:3][0:255]; reg [7:0] p; integer u; reg [31:0] rnd;
    function automatic [255:0] dat(input [29:0] a, input [29:0] b);
        reg [31:0] h; integer i;
        for (i = 0; i < 8; i = i + 1) begin
            h = (32'(a) * 32'h9E3779B1) ^ (32'(i) * 32'h85EBCA77); h = (h ^ (h >> 15)) * 32'hC2B2AE3D; h = h ^ (h >> 13);
            if (((a - b) % 34) >= 32) h = (h & 32'h0F0F0F0F) | 32'h70707070;   // scale sector: 8-bit exponents 112 .. 127
            dat[32 * i +: 32] = h;
        end
    endfunction
    integer maxf = 0;
    always @(posedge ck or negedge rst)
        if (!rst) begin for (u = 0; u < 4; u = u + 1) begin w[u] <= 0; r[u] <= 0; bt[u] <= 0; end p <= 0; rr <= '0; rnd <= SEED;
            for (u = 0; u < 4; u = u + 1) for (int k = 0; k < 256; k = k + 1) dl[u][k] <= '0; end
        else begin
            p <= p + 1; rnd <= {rnd[30:0], rnd[31] ^ rnd[21] ^ rnd[1] ^ rnd[0]};
            for (u = 0; u < 4; u = u + 1) begin
                if (rq[46 * u]) begin f[u][w[u][5:0]] <= rq[46 * u + 1 +: 45]; w[u] <= w[u] + 1; end
                if (int'(7'(w[u] - r[u])) > maxf) maxf = int'(7'(w[u] - r[u]));
                dl[u][8'(p + lat)] <= '0;
                if (w[u] != r[u] && ((rnd >> (5 * u)) & 32'd15) >= 32'(gap)) begin : g_b
                    reg [44:0] e; e = f[u][r[u][5:0]];                    // {tag10, len, addr, sl}
                    dl[u][8'(p + lat)] <= {dat(e[30:1] + 30'(bt[u]), kb), e[44:35], bt[u], bt[u] == 0, 1'b1};
                    if (bt[u] + 4'd1 == e[34:31]) begin bt[u] <= 0; r[u] <= r[u] + 1; end else bt[u] <= bt[u] + 1;
                end
                rr[272 * u +: 272] <= dl[u][p];
            end
        end
endmodule
module tb;
    parameter integer KT=0,SRS=0,SQS=0,LWS=0,LMS=0,LAS=0,LQS=0,PAS=0,HRS=0,GSS=0,HXS=0,EOS=0,IH=0,KR=0,IHX=0,QLS=0,LRS=0,LRQ=0,QCS=0; parameter [31:0] KB=0;
    reg ck = 0; always #0.5 ck = !ck;
    reg rst = 0; reg [512:0] qi = 0; reg [275:0] si = 0; reg [29:0] kb = 0; reg [7:0] lat = 60; reg [3:0] gap = 2; reg [3:0] sid = 4;
    wire [512:0] qa, qb; wire [275:0] sa, sb; wire [183:0] ra, rb; wire [1087:0] ia, ib; wire fa, fb, fa0; wire [512:0] qa0; wire [275:0] sa0;
    // IHX: b has IHX more input relay stages, so its qo, so and fault are those of a, IHX edges later
    generate if (IHX == 0) begin : g_x0 assign qa = qa0; assign sa = sa0; assign fa = fa0; end
    else begin : g_x reg [789:0] x [0:IHX-1]; assign {fa, qa, sa} = x[IHX-1];
        always @(posedge ck) begin x[0] <= rst ? {fa0, qa0, sa0} : '0; for (int i = 1; i < IHX; i++) x[i] <= rst ? x[i-1] : '0; end end endgenerate
    dsdv_idx_rg3_ref #(.SRAM_MACRO(1), .EL(140), .PR(1), .IH(IH), .KR(KR)) a (.ck(ck), .rst(rst), .sid(sid), .qi(qi), .qo(qa0), .si(si), .so(sa0), .rqo(ra), .rri(ia), .fault(fa0));
    dsdv_idx_rg3 #(.SRAM_MACRO(1), .EL(140), .PR(1), .IH(IH + IHX), .KR(KR), .KT(KT), .KB(KB), .SRS(SRS), .SQS(SQS), .LWS(LWS), .LMS(LMS), .LAS(LAS), .LQS(LQS), .PAS(PAS),
        .HRS(HRS), .GSS(GSS), .HXS(HXS), .EOS(EOS), .QLS(QLS), .LRS(LRS), .LRQ(LRQ), .QCS(QCS)) b (.ck(ck), .rst(rst), .sid(sid), .qi(qi), .qo(qb), .si(si), .so(sb), .rqo(rb), .rri(ib), .fault(fb));
    hbm ha (.ck(ck), .rst(rst), .kb(kb), .lat(lat), .gap(gap), .rq(ra), .rr(ia));
    hbm hb (.ck(ck), .rst(rst), .kb(kb), .lat(lat), .gap(gap), .rq(rb), .rr(ib));
    integer nd = 0, nb = 0, nk = 0, cyc = 0, fja = 0, fjb = 0;
    // two rules of the staged engine, checked on every edge: (1) an item is popped only while its slot is ready; (2) no landing write is on its
    // way (LWS stages) to a slot that still has popped but unread items (PAS stages, S, then LRS stages to the memory).  One bit per {parity, slot}.
    integer nrule = 0; logic [31:0] wrs, its;
    logic [31:0] wrp [0:LWS], itp [0:PAS];
    assign wrp[0] = {31'd0, b.lx_v[0]} << {1'b0, b.lx_sl[0]} | {31'd0, b.lx_v[1]} << {1'b1, b.lx_sl[1]} | {31'd0, b.lx_v[2]} << {1'b0, b.lx_sl[2]} | {31'd0, b.lx_v[3]} << {1'b1, b.lx_sl[3]};
    assign itp[0] = {31'd0, b.s_v} << b.s_it[33:29];
    genvar ga; generate
        for (ga = 0; ga < LWS; ga = ga + 1) begin : g_wr
            wire [3:0] v_ = b.g_lwp.v[ga]; wire [15:0] l_ = b.g_lwp.l[ga];
            assign wrp[ga+1] = {31'd0, v_[0]} << {1'b0, l_[3:0]} | {31'd0, v_[1]} << {1'b1, l_[7:4]} | {31'd0, v_[2]} << {1'b0, l_[11:8]} | {31'd0, v_[3]} << {1'b1, l_[15:12]};
        end
        for (ga = 0; ga < PAS; ga = ga + 1) begin : g_it wire [34:0] d_ = b.g_pap.d[ga]; assign itp[ga+1] = {31'd0, b.g_pap.v[ga][0]} << d_[33:29]; end
    endgenerate
    logic [31:0] rdl [0:LRS], wrl [0:LRS]; assign rdl[0] = itp[0]; assign wrl[0] = wrp[0];     // LRS stages at the memories, reads and writes
    generate for (ga = 0; ga < LRS; ga = ga + 1) begin : g_rl reg [31:0] x, y; always @(posedge ck) begin x <= rst ? rdl[ga] : '0; y <= rst ? wrl[ga] : '0; end assign rdl[ga+1] = x; assign wrl[ga+1] = y; end endgenerate
    always_comb begin wrs = '0; its = '0; for (int i = 0; i <= LWS; i++) wrs |= wrp[i]; for (int i = 0; i <= PAS; i++) its |= itp[i]; for (int i = 0; i <= LRS; i++) begin its |= rdl[i]; wrs |= wrl[i]; end end
    // slack: edges between a word being complete in the assembler and its slot (smallest seen), per reader
    integer sla = 99999, slb = 99999, ca [0:1], cb [0:1];
    always @(posedge ck) begin
        cyc <= cyc + 1;
        if (rst) begin
            if (qa !== qb) begin nd = nd + 1; if (nd < 5) $display("DIFF qo cyc %0d", cyc); end
            if ((sa[0] || sb[0]) ? sa !== sb : 1'b0) begin nd = nd + 1; if (nd < 9) $display("DIFF so cyc %0d ref %h new %h", cyc, sa, sb); end
            if (sa[0]) nb = nb + 1;
            if (fa !== fb) nd = nd + 1;
            for (int i = 0; i < 2; i++) begin
                if (!a.bcmp[i]) ca[i] = cyc; if (!b.bcmp[i]) cb[i] = cyc;
            end
            if (a.take_n && cyc - ca[a.epk[4]] < sla) sla = cyc - ca[a.epk[4]];
            if (b.take_n && cyc - cb[b.epk[4]] < slb) slb = cyc - cb[b.epk[4]];
            if (a.k_v) nk = nk + 1;
            if (b.ipop_b && !b.srdy[b.h_q][b.h_s]) begin nrule = nrule + 1; if (nrule < 4) $display("RULE cyc %0d: pop from slot %0d.%0d, which is not ready", cyc, b.h_q, b.h_s); end
            if ((wrs & its) != 0) begin nrule = nrule + 1; if (nrule < 4) $display("RULE cyc %0d: landing write under way to a slot with unread items, slots %h", cyc, wrs & its); end
        end
    end
    task q(input [511:0] d, input integer g); begin @(negedge ck); qi = {d, 1'b1}; for (int k = 0; k < g; k++) begin @(negedge ck); qi = '0; end end endtask
    task q0; begin @(negedge ck); qi = '0; end endtask
    function automatic [511:0] rw(input integer x); for (int i = 0; i < 16; i++) rw[32 * i +: 32] = $urandom; endfunction
    integer n, nj, j, h, t0, pp, gm, nl, b0, seed, gg, tmin, pmin, pmax, nmax, w;
    reg [511:0] d; integer ent [0:65535];
    initial begin
        if (!$value$plusargs("SEED=%d", seed)) seed = 1; if (!$value$plusargs("J=%d", nj)) nj = 12;
        if (!$value$plusargs("T0=%d", tmin)) tmin = 700; if (!$value$plusargs("PMIN=%d", pmin)) pmin = 4; if (!$value$plusargs("PMAX=%d", pmax)) pmax = 9;
        if (!$value$plusargs("NMAX=%d", nmax)) nmax = 3000; if (!$value$plusargs("MODE=%d", gg)) gg = 2;
        if (!$value$plusargs("LAT=%d", w)) w = 60; lat = 8'(w); if (!$value$plusargs("GAP=%d", w)) w = 2; gap = 4'(w);
        void'($urandom(seed)); w = 12; void'($value$plusargs("RST=%d", w));
        repeat (5) @(posedge ck); rst <= 1; repeat (40) @(posedge ck);
        for (j = 0; j < nj; j = j + 1) begin
            if (j == nj / 2) begin                                         // reset between jobs, w edges long
                @(posedge ck); rst <= 0; repeat (w) @(posedge ck); rst <= 1; repeat (40) @(posedge ck);
            end
            gm = gg == 2 ? $urandom % 2 : gg; n = 1 + $urandom % nmax; if (gm != 0) n = 1 + n / 8; if (n > 4000) n = 4000;
            kb = 30'($urandom % 1000000); pp = pmin + $urandom % (pmax - pmin + 1); t0 = tmin + $urandom % 64; b0 = $urandom % 4096; sid <= {3'($urandom), 1'b0};
            nl = gm != 0 ? (n + 15) / 16 : 0;
            d = '0; d[511:508] = gm != 0 ? 4'd8 : 4'd4; d[19:0] = 20'(b0); d[40:20] = 21'(n); d[50:41] = 10'(1 + $urandom % 512); d[80:51] = kb;
            d[96:81] = 16'(t0); d[100:97] = 4'(pp); d[103:101] = 3'($urandom); d[106:104] = 3'($urandom); d[502:495] = 8'($urandom); d[491:480] = 12'(64 + nl);
            q(d, $urandom % 3);
            for (h = 0; h < 32; h = h + 1) begin
                q(rw(0), 0); d = '0; d[31:0] = ($urandom & 32'h0F0F0F0F) | 32'h70707070; d[47:32] = {1'b0, 5'b01111, 10'($urandom)}; q(d, $urandom % 4 == 0 ? $urandom % 3 : 0);
            end
            for (h = 0; h < nl; h = h + 1) begin
                d = '0; for (int e = 0; e < 16; e = e + 1) d[32 * e +: 32] = 32'($urandom % 65536);
                q(d, $urandom % 8 == 0 ? $urandom % 4 : 0);
            end
            q0; repeat (12) @(posedge ck);
            h = 0; while ((a.act || b.act) && h < 200000) begin @(posedge ck); h = h + 1; end
            if (h >= 200000) begin $display("TIMEOUT job %0d act %b %b", j, a.act, b.act); nd = nd + 1; j = nj; end
            if (fa || fb) begin if (fja + fjb < 3) $display("FAULT job %0d gather %0d n %0d P %0d T0 %0d ref %b new %b", j, gm, n, pp, t0, a.fc, b.fc); if (fa) fja = fja + 1; if (fb) fjb = fjb + 1; j = nj; end
            repeat ($urandom % 3 == 0 ? 0 : $urandom % 24) @(posedge ck);
        end
        repeat (20) @(posedge ck);
        $display("%s seed %0d jobs %0d diff %0d beats %0d keys %0d faults ref %0d new %0d least slack ref %0d new %0d fifo %0d %0d cycles %0d rules %0d", nd == 0 && nrule == 0 && fja == 0 && fjb == 0 && nb > 0 ? "PASS" : "FAIL",
            seed, nj, nd, nb, nk, fja, fjb, sla, slb, ha.maxf, hb.maxf, cyc, nrule);
        $finish;
    end
endmodule
