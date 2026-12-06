`timescale 1ns/1ps
// KV-PVFIX 12-06: request valid / tag skew at a V port.  The pair control tile issues a request on EVERY edge of the feed
// with a new tag (ot_qwen_tp8_pv_wide_ctl_tbf_vrow: q + 1 per edge, tag = f(q)), so pr_valid and pr_t must land on the same
// edge.  The bound binds land pr_t one stage off pr_valid on 4 of 16 ports (EN_0, EN_1, ES_1: tag one edge EARLY; WN_0: one
// edge LATE).  Real qkd_pv16_vport_b + landing model; the published tag stream must equal the issued tag stream.
// SKEW = stages(pr_valid) - stages(pr_t): 0 aligned, +1 tag early, -1 tag late.  Prints KVPF_PRSKEW PASS / FAIL.
module tb_kvpf_prskew;
    parameter integer SKEW = 0, D = 15, R = 87, N = 64;
    reg ck = 0, rst_n = 0; always #1 ck = ~ck;
    reg rv = 0; reg [13:0] rt = 0;
    reg [2:0] dv; reg [14*3-1:0] dt;                       // ctl output + up to 2 extra stages
    always @(posedge ck) begin dv <= {dv[1:0], rv}; dt <= {dt[27:0], rt}; end
    wire pr_valid = dv[1];
    wire [13:0] pr_t = (SKEW == 0) ? dt[14*1 +: 14] : (SKEW > 0) ? dt[14*0 +: 14] : dt[14*2 +: 14];
    wire vq0v, vq1v, ov, vf; wire [13:0] vq0t, vq1t, ot; wire [15:0] oe; wire [511:0] lo, hi;
    reg [R:0] lv0, lv1; reg [14*(R+1)-1:0] lt0, lt1;
    always @(posedge ck) begin
        if (!rst_n) begin lv0 <= 0; lv1 <= 0; end else begin lv0 <= {lv0[R-1:0], vq0v}; lv1 <= {lv1[R-1:0], vq1v}; end
        lt0 <= {lt0[14*R-1:0], vq0t}; lt1 <= {lt1[14*R-1:0], vq1t};
    end
    qkd_pv16_vport_b #(.DQ(15), .RT(95)) u_vp (.ck(ck), .rst_n(rst_n), .cfg_age({8'(D), 8'(R)}), .pr_valid(pr_valid), .pr_t(pr_t),
        .vq0_valid(vq0v), .vq0_t(vq0t), .vq1_valid(vq1v), .vq1_t(vq1t),
        .in0_valid(lv0[R-1]), .in0_vflag(1'b1), .in0_t(lt0[14*(R-1) +: 14]), .in0_epoch(16'd0), .in0_d(1024'd0),
        .in1_valid(lv1[R-1]), .in1_vflag(1'b1), .in1_t(lt1[14*(R-1) +: 14]), .in1_epoch(16'd0), .in1_d(1024'd0),
        .out_valid(ov), .out_t(ot), .out_epoch(oe), .out_v_lo(lo), .out_v_hi(hi), .fault(vf));
    integer c, sent = 0, got = 0, bad = 0, flt = 0;
    initial begin
        dv = 0; lv0 = 0; lv1 = 0;
        repeat (6) @(negedge ck); rst_n = 1; repeat (4) @(negedge ck);
        for (c = 0; c < N + D + R + 40; c = c + 1) begin
            rv = c < N; rt = (c < N) ? 14'(16 * 3 + c) : 14'd0;          // one row's tags: consecutive, parity alternates
            if (rv) sent = sent + 1;
            @(posedge ck); #0.1;
            if (ov) begin if (ot !== 14'(16 * 3 + got)) bad = bad + 1; got = got + 1; end
            if (vf) flt = flt + 1;
            @(negedge ck);
        end
        $display("KVPF_PRSKEW %s skew=%0d sent=%0d published=%0d wrong_tags=%0d vport_fault_cycles=%0d",
                 (got == sent && bad == 0 && flt == 0) ? "PASS" : "FAIL", SKEW, sent, got, bad, flt);
        $finish;
    end
endmodule
