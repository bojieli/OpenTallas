`timescale 1ns/1ps
// START legs, widened (QC-RESET-PINS 12-23).  Two legs hang on ONE die reset source, as the bound QC die does:
//   real qfd_rstsync -> real qfd_rstseq, domain output DOM (0 io, 1 field, 2 spine, 3 tree top, 4 sequencer)
//   -> real ot_dp_rsync_s2 (the die root synchroniser) -> SA (leg A) / SB (leg B) x ot_dp_rrelay -> a receiving leaf of kind K:
//   K 0 = ot_qc_su_qfd_dv_s5_rst2 (su_lane, synchronous), 1 = ot_qc_coll_rst_leaf (coll_fold, synchronous),
//   2 = ot_coll_rst_leaf (tp8, asynchronous assert).
// The published table (wf_table.json = the QC bind reset table bind_reset.json) gives for a block its release R = clocks after the die reset deasserts at its taps; the stage count
// after the root synchroniser is S = R - 2 (the synchroniser is 2 flops) and the leaf adds 2: the leaf rises after edge
// E_DOM + R + 2 with E_DOM = FLUSH + DOM*STEP + 6 (edges counted from the first edge after rst_n is released).
// The expected edge numbers are computed here from the parameters; the pair check compares the two legs with each other.
module tb_qc_start_legs;
    parameter integer DOM = 2;
    parameter integer SA  = 6;
    parameter integer SB  = 12;
    parameter integer KA  = 0;
    parameter integer KB  = 1;
    localparam integer FLUSH = 512, STEP = 256;
    localparam integer E_DOM = FLUSH + DOM*STEP + 6;
    localparam integer EXP_RA = E_DOM + 2 + SA + 2;
    localparam integer EXP_RB = E_DOM + 2 + SB + 2;
    localparam integer EXP_AA = (KA == 2) ? SA : SA + 1;
    localparam integer EXP_AB = (KB == 2) ? SB : SB + 1;
    reg ck = 0, rst_n = 0;
    always #5 ck = ~ck;
    wire rso_d, rso_f, o_io, o_f, o_s, o_ctlm, o_seq;
    qfd_rstsync u_rs (.ck(ck), .arst_n(rst_n), .rso_d(rso_d), .rso_f(rso_f));
    qfd_rstseq  u_sq (.ck(ck), .rsi(rso_f), .rso_io(o_io), .rso_f(o_f), .rso_s(o_s), .rso_ctlm(o_ctlm), .rso_seq(o_seq));
    wire dom_out = (DOM == 0) ? o_io : (DOM == 1) ? o_f : (DOM == 2) ? o_s : (DOM == 3) ? o_ctlm : o_seq;
    wire root;
    ot_dp_rsync_s2 u_root (.clk(ck), .async_rst_n(dom_out), .sync_rst_n(root));
    // leg A and leg B
    wire [SA:0] wa; wire [SB:0] wb; assign wa[0] = root; assign wb[0] = root;
    genvar i;
    generate for (i = 0; i < SA; i = i + 1) begin : la
`ifdef MUT_POLARITY_A
        if (i == 2) ot_dp_rrelay u (.clk(ck), .d(~wa[i]), .q(wa[i+1])); else
`endif
`ifdef MUT_MISSING_A
        if (i == SA - 1) assign wa[i+1] = wa[i]; else
`endif
        ot_dp_rrelay u (.clk(ck), .d(wa[i]), .q(wa[i+1]));
    end endgenerate
    generate for (i = 0; i < SB; i = i + 1) begin : lb
`ifdef MUT_POLARITY_B
        if (i == 2) ot_dp_rrelay u (.clk(ck), .d(~wb[i]), .q(wb[i+1])); else
`endif
`ifdef MUT_MISSING_B
        if (i == SB - 1) assign wb[i+1] = wb[i]; else
`endif
        ot_dp_rrelay u (.clk(ck), .d(wb[i]), .q(wb[i+1]));
    end endgenerate
    wire lfa, lfb;
    generate
        if (KA == 0) begin : ka
`ifdef MUT_ASYNC_A
            ot_coll_rst_leaf u (.clk(ck), .arst_n(wa[SA]), .q(lfa));
`else
            ot_qc_su_qfd_dv_s5_rst2 u (.ck(ck), .rst_n(wa[SA]), .rst(lfa));
`endif
        end else if (KA == 1) begin : ka
`ifdef MUT_ASYNC_A
            ot_coll_rst_leaf u (.clk(ck), .arst_n(wa[SA]), .q(lfa));
`else
            ot_qc_coll_rst_leaf u (.clk(ck), .arst_n(wa[SA]), .q(lfa));
`endif
        end else begin : ka
            ot_coll_rst_leaf u (.clk(ck), .arst_n(wa[SA]), .q(lfa));
        end
        if (KB == 0) begin : kb ot_qc_su_qfd_dv_s5_rst2 u (.ck(ck), .rst_n(wb[SB]), .rst(lfb)); end
        else if (KB == 1) begin : kb ot_qc_coll_rst_leaf u (.clk(ck), .arst_n(wb[SB]), .q(lfb)); end
        else begin : kb ot_coll_rst_leaf u (.clk(ck), .arst_n(wb[SB]), .q(lfb)); end
    endgenerate
    localparam integer SETTLE = ((SA > SB) ? SA : SB) + 12;
    integer ec = 0, base = 0, phase = 0, fails = 0;
    integer ra = -1, rb = -1, aa = -1, ab = -1;
    always @(posedge ck) ec = ec + 1;
    // phase 0 power-on low until the chains are flushed | 1 release, wait for both leaves | 2 hold 12 edges, assert | 3 wait for both leaves low | done
    always @(negedge ck) begin
        if (phase == 0 && ec == SETTLE) begin
            if (lfa !== 1'b0 || lfb !== 1'b0) begin $display("FAIL power-on: leaf not low (A %b B %b) DOM %0d SA %0d SB %0d", lfa, lfb, DOM, SA, SB); $finish; end
            rst_n <= 1; base = ec; phase = 1;
        end else if (phase == 1) begin
            if (ra < 0 && lfa === 1'b1) ra = ec - base;
            if (rb < 0 && lfb === 1'b1) rb = ec - base;
            if (ra >= 0 && rb >= 0 && ec - base >= ra + 12 && ec - base >= rb + 12) begin rst_n <= 0; base = ec; phase = 2; end
        end else if (phase == 2) begin
            if (aa < 0 && lfa === 1'b0) aa = ec - base;
            if (ab < 0 && lfb === 1'b0) ab = ec - base;
            if (aa >= 0 && ab >= 0) begin
                if (ra != EXP_RA) begin $display("FAIL release A: leaf rose after edge %0d, expected %0d (DOM %0d S %0d K %0d)", ra, EXP_RA, DOM, SA, KA); fails = fails + 1; end
                if (rb != EXP_RB) begin $display("FAIL release B: leaf rose after edge %0d, expected %0d (DOM %0d S %0d K %0d)", rb, EXP_RB, DOM, SB, KB); fails = fails + 1; end
                if (aa != EXP_AA) begin $display("FAIL assert A: leaf fell after edge %0d, expected %0d (K %0d S %0d)", aa, EXP_AA, KA, SA); fails = fails + 1; end
                if (ab != EXP_AB) begin $display("FAIL assert B: leaf fell after edge %0d, expected %0d (K %0d S %0d)", ab, EXP_AB, KB, SB); fails = fails + 1; end
                if (rb - ra != SB - SA) begin $display("FAIL pair: release B - A = %0d, published %0d", rb - ra, SB - SA); fails = fails + 1; end
                if (fails == 0) $display("PASS DOM %0d SA %0d(K%0d) SB %0d(K%0d): release A %0d B %0d (diff %0d = published %0d), assert A %0d B %0d", DOM, SA, KA, SB, KB, ra, rb, rb - ra, SB - SA, aa, ab);
                $finish;
            end
        end
        if (ec > 8000 + 3 * SETTLE) begin $display("FAIL timeout phase %0d (DOM %0d SA %0d SB %0d)", phase, DOM, SA, SB); $finish; end
    end
endmodule
