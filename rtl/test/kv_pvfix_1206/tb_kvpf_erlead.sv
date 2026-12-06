`timescale 1ns/1ps
// KV-PVFIX 12-06: qkd_pv16_erlead against the real qkd_pv16_vport_b (boot ages cfg_age = {D, R}) and its landing model
// (tb_kvba_vport phase B: rsp face g = vq<g> delayed R edges, tag from the request, one V get every other edge and, in
// phase 2, on EVERY edge).  Checked on every edge:  rd_valid(t) == out_valid(t + LEAD) and, when valid, rd_t(t) == out_t(t + LEAD).
// ADV > 0: the lead cell gets the request ADV edges before the V port (models an earlier tap of the pr landing pad).
// Prints "KVPF_ERLEAD PASS ..." / "KVPF_ERLEAD FAIL ...".  MUT 1 / 2 must FAIL; MUT 3 with an out-of-range lead must show no fault.
module tb_kvpf_erlead;
    parameter integer D = 15, R = 87, LEAD = 100, ADV = 0, MUT = 0, NCYC = 3000, SEED = 1, DB = 15, RB = 95, BADCFG = 0;
    reg ck = 0, rst_n = 0;
    always #1 ck = ~ck;
    reg [15:0] cfg;
    reg prv; reg [13:0] prt;
    // request source ADV edges ahead of the V port pin
    reg [ADV:0] av; reg [14*(ADV+1)-1:0] at;
    wire pr_valid = av[ADV]; wire [13:0] pr_t = at[14*ADV +: 14];
    integer i;
    always @(posedge ck) begin
        av[0] <= prv; at[13:0] <= prt;
        for (i = 1; i <= ADV; i = i + 1) begin av[i] <= av[i-1]; at[14*i +: 14] <= at[14*(i-1) +: 14]; end
    end
    wire vq0v, vq1v, ov, vf, rdv, ef; wire [13:0] vq0t, vq1t, ot, rdt; wire [15:0] oe; wire [511:0] lo, hi;
    reg [R:0] lv0, lv1; reg [14*(R+1)-1:0] lt0, lt1;
    always @(posedge ck) begin
        if (!rst_n) begin lv0 <= 0; lv1 <= 0; end
        else begin lv0 <= {lv0[R-1:0], vq0v}; lv1 <= {lv1[R-1:0], vq1v}; end
        lt0 <= {lt0[14*R-1:0], vq0t}; lt1 <= {lt1[14*R-1:0], vq1t};
    end
`ifdef KVPF_USE_BE
    // the one-master form qkd_pv16_vport_be (ADV must be 0): same checks on its rd pins
    qkd_pv16_vport_be #(.MUT(0), .DQ(DB), .RT(RB), .ER_LEAD(LEAD), .ER_MUT(MUT)) u_vp (.ck(ck), .rst_n(rst_n), .cfg_age(cfg), .pr_valid(pr_valid), .pr_t(pr_t),
        .vq0_valid(vq0v), .vq0_t(vq0t), .vq1_valid(vq1v), .vq1_t(vq1t),
        .in0_valid(lv0[R-1]), .in0_vflag(1'b1), .in0_t(lt0[14*(R-1) +: 14]), .in0_epoch(16'h0b0b), .in0_d(1024'd0),
        .in1_valid(lv1[R-1]), .in1_vflag(1'b1), .in1_t(lt1[14*(R-1) +: 14]), .in1_epoch(16'h0b0b), .in1_d(1024'd0),
        .out_valid(ov), .out_t(ot), .out_epoch(oe), .out_v_lo(lo), .out_v_hi(hi), .rd_valid(rdv), .rd_t(rdt), .fault(vf));
    assign ef = 1'b0;
    initial if (ADV != 0) $fatal(1, "KVPF_USE_BE needs ADV 0");
`else
    qkd_pv16_vport_b #(.MUT(0), .DQ(DB), .RT(RB)) u_vp (.ck(ck), .rst_n(rst_n), .cfg_age(cfg), .pr_valid(pr_valid), .pr_t(pr_t),
        .vq0_valid(vq0v), .vq0_t(vq0t), .vq1_valid(vq1v), .vq1_t(vq1t),
        .in0_valid(lv0[R-1]), .in0_vflag(1'b1), .in0_t(lt0[14*(R-1) +: 14]), .in0_epoch(16'h0b0b), .in0_d(1024'd0),
        .in1_valid(lv1[R-1]), .in1_vflag(1'b1), .in1_t(lt1[14*(R-1) +: 14]), .in1_epoch(16'h0b0b), .in1_d(1024'd0),
        .out_valid(ov), .out_t(ot), .out_epoch(oe), .out_v_lo(lo), .out_v_hi(hi), .fault(vf));
    qkd_pv16_erlead #(.LEAD(LEAD), .ADV(ADV), .DQ(DB), .RT(RB), .MUT(MUT)) u_er (.ck(ck), .rst_n(rst_n), .cfg_age(cfg),
        .er_valid(av[0]), .er_t(at[13:0]), .rd_valid(rdv), .rd_t(rdt), .fault(ef));
`endif
    // rd delayed LEAD edges must equal out
    reg [LEAD:0] dv; reg [14*(LEAD+1)-1:0] dt;
    always @(posedge ck) begin dv <= {dv[LEAD-1:0], rdv}; dt <= {dt[14*LEAD-1:0], rdt}; end
    integer cyc, seed, checks = 0, errs = 0, words = 0, vfault = 0, efault = 0, ph;
    reg [13:0] tq;
    initial begin
        seed = SEED; cfg = BADCFG ? {8'd0, 8'd1} : {8'(D), 8'(R)}; prv = 0; prt = 0; lv0 = 0; lv1 = 0; dv = 0; av = 0;
        for (ph = 0; ph < 2; ph = ph + 1) begin
            rst_n = 0; prv = 0; repeat (6) @(negedge ck); rst_n = 1; repeat (4) @(negedge ck);
            for (cyc = 0; cyc < NCYC; cyc = cyc + 1) begin
                tq = $random(seed);
                prv = ((ph == 1) || (cyc % 2 == 0)) && (cyc < NCYC - 2 * (D + R + ADV + LEAD + 16)); prt = {tq[13:1], cyc[0] ^ cyc[1]};
                @(posedge ck); #0.1;
                if (cyc > LEAD + 8) begin
                    checks = checks + 1;
                    if (dv[LEAD-1] !== ov || (ov && dt[14*(LEAD-1) +: 14] !== ot)) begin
                        errs = errs + 1;
                        if (errs < 4) $display("MISMATCH ph=%0d cyc=%0d rd(+LEAD) %b %h out %b %h", ph, cyc, dv[LEAD-1], dt[14*(LEAD-1) +: 14], ov, ot);
                    end
                end
                if (ov) words = words + 1; if (vf) vfault = vfault + 1; if (ef) efault = efault + 1;
                @(negedge ck);
            end
        end
        if (errs == 0 && efault == 0 && words > NCYC && (ph == 2))
            $display("KVPF_ERLEAD PASS D=%0d R=%0d LEAD=%0d ADV=%0d mut=%0d checks=%0d words=%0d vport_fault_cycles=%0d", D, R, LEAD, ADV, MUT, checks, words, vfault);
        else
            $display("KVPF_ERLEAD FAIL D=%0d R=%0d LEAD=%0d ADV=%0d mut=%0d badcfg=%0d checks=%0d errors=%0d words=%0d erlead_fault_cycles=%0d vport_fault_cycles=%0d",
                     D, R, LEAD, ADV, MUT, BADCFG, checks, errs, words, efault, vfault);
        $finish;
    end
endmodule
