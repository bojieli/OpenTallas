`timescale 1ns/1ps
// tb_irg_reset: first job header D edges after the release of the engine's reset leaves, real score engine.  a = source core (dsdv_idx_rg3_ref); b = core behind
// two more reset registers, as the counted idx_hslice_fp has them.  One scan job; so of b must equal so of a.  Prints D, both scores, faults and three edge
// counts since release at the chunk port: first query, first key, keys seen in the first 8 edges.
module tb;
    parameter integer KT=0,SRS=0,SQS=0,LWS=0,LMS=0,LAS=0,LQS=0,PAS=0,HRS=0,GSS=0,HXS=0,EOS=0,KR=0,QLS=0,LRS=0,LRQ=0,QCS=0; parameter [31:0] KB=0;
    reg ck = 0; always #0.5 ck = !ck;
    reg rst = 0; reg [512:0] qi = 0; reg [29:0] kb = 1234; reg [7:0] lat = 60; reg [3:0] gap = 2;
    wire [512:0] qa, qb; wire [275:0] sa, sb; wire [183:0] ra, rb; wire [1087:0] ia, ib; wire fa, fb;
    dsdv_idx_rg3_ref #(.SRAM_MACRO(1), .EL(140), .PR(1), .KR(KR)) a (.ck(ck), .rst(rst), .sid(4'd0), .qi(qi), .qo(qa), .si(276'd0), .so(sa), .rqo(ra), .rri(ia), .fault(fa));
    dsdv_idx_rg3 #(.SRAM_MACRO(1), .EL(140), .PR(1), .KR(KR), .KT(KT), .KB(KB), .SRS(SRS), .SQS(SQS), .LWS(LWS), .LMS(LMS), .LAS(LAS), .LQS(LQS), .PAS(PAS), .HRS(HRS), .GSS(GSS), .HXS(HXS), .EOS(EOS), .QLS(QLS), .LRS(LRS), .LRQ(LRQ), .QCS(QCS))
        b (.ck(ck), .rst(rst), .sid(4'd0), .qi(qi), .qo(qb), .si(276'd0), .so(sb), .rqo(rb), .rri(ib), .fault(fb));
    hbm ha (.ck(ck), .rst(rst), .kb(kb), .lat(lat), .gap(gap), .rq(ra), .rr(ia));
    hbm hb (.ck(ck), .rst(rst), .kb(kb), .lat(lat), .gap(gap), .rq(rb), .rr(ib));
    // edges since the release of leaf rl[0]: e = 0 on the edge that first samples it high (pk of OT_IDX_RG3_PRIME)
    integer e = 0, D = -1, q1 = -1, k1 = -1, k8 = 0, nd = 0, nb = 0, nbb = 0, kv8 = 0; integer c0 = 0; reg [275:0] fa_ [0:4095], fb_ [0:4095];
    always @(posedge ck) begin
        if (b.rl[0]) begin
            e <= e + 1;
            if (b.hdr_job && D < 0) D = e;
            if (b.g_ch[0].qv_c && q1 < 0) q1 = e;
            if (b.k_v && k1 < 0) k1 = e;
            if (b.k_v && e < 8) k8 = k8 + 1;
        end
        if (rst && sa[0]) begin fa_[nb] = sa; nb = nb + 1; end
        if (rst && sb[0]) begin fb_[nbb] = sb; nbb = nbb + 1; end
    end
    task q(input [511:0] d); begin @(negedge ck); qi = {d, 1'b1}; end endtask
    function automatic [511:0] rw(input integer x); for (int i = 0; i < 16; i++) rw[32 * i +: 32] = $urandom; endfunction
    integer h, hd, n = 200, seed; reg [511:0] d;
    initial begin
        if (!$value$plusargs("SEED=%d", seed)) seed = 1; if (!$value$plusargs("HD=%d", hd)) hd = 40; void'($urandom(seed));
        repeat (300) @(posedge ck);                       // long reset: every line without reset has settled
        rst <= 1; repeat (hd) @(posedge ck);
        d = '0; d[511:508] = 4'd4; d[40:20] = 21'(n); d[50:41] = 10'd1; d[80:51] = kb; d[96:81] = 16'd700; d[100:97] = 4'd4; d[491:480] = 12'd64;
        q(d); for (h = 0; h < 32; h++) begin q(rw(0)); d = '0; d[31:0] = ($urandom & 32'h0F0F0F0F) | 32'h70707070; d[47:32] = {1'b0, 5'b01111, 10'($urandom)}; q(d); end
        @(negedge ck); qi = '0; repeat (4000) @(posedge ck);
        if (nb != nbb) nd = nd + 1; for (h = 0; h < nb && h < nbb; h++) if (fa_[h] !== fb_[h]) nd = nd + 1;
        $display("D %0d query at %0d key at %0d keys in 8 edges %0d beats %0d %0d wrong %0d fault ref %b new %b : %s", D, q1, k1, k8, nb, nbb, nd, fa, fb,
            nb == 0 ? "NO DATA" : fa ? "REF FAULT" : fb ? "FLAGGED" : nd ? "SILENT LOSS" : "EQUAL"); $finish;
    end
endmodule
