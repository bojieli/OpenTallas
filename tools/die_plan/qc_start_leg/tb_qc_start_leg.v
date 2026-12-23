`timescale 1ns/1ps
// One START leg of the QC die reset path (QC-RESET-PINS 12-23): real qfd_rstsync -> real qfd_rstseq (domain "spine", the SU
// domain) -> DEPTH x ot_dp_rrelay (the registered wavefront) -> the QC su_lane synchronous landing ot_qc_su_qfd_dv_s5_rst2.
// The expected edge numbers below are computed from the module parameters, not read from the simulation.
// Edges are counted from the first posedge after rst_n is released (RELEASE) and after it is asserted (ASSERT).
//   RELEASE  rso_f of the root after edge 3; rstseq counts n from edge 6 (pre-edge n = e - 6); rso_s rises at the first edge with
//            n >= FLUSH + 2*STEP, i.e. edge FLUSH + 2*STEP + 6 (rso_s high after it); relay stage k rises after edge FLUSH + 2*STEP + 6 + k;
//            the 2-stage synchronous leaf rises 2 edges after the last relay stage -> after edge FLUSH + 2*STEP + 6 + DEPTH + 2
//   ASSERT   rso_s falls asynchronously with rst_n; relay stage k falls after edge A + k; the synchronous leaf falls after edge
//            A + DEPTH + 1 (the asynchronous leaf would fall after A + DEPTH)
module tb_qc_start_leg;
    parameter integer DEPTH = 8;
    parameter integer LOW   = 3;          // clocks rst_n is held low at power-on
    localparam integer FLUSH = 512, STEP = 256;
    localparam integer EXP_REL = FLUSH + 2*STEP + 6 + DEPTH + 2;
    localparam integer EXP_ASR = DEPTH + 1;
    reg ck = 0, rst_n = 0;
    always #5 ck = ~ck;
    wire rso_d, rso_f, io, fld, spine, ctlm, seq;
    qfd_rstsync u_rs (.ck(ck), .arst_n(rst_n), .rso_d(rso_d), .rso_f(rso_f));
    qfd_rstseq  u_sq (.ck(ck), .rsi(rso_f), .rso_io(io), .rso_f(fld), .rso_s(spine), .rso_ctlm(ctlm), .rso_seq(seq));
    wire [DEPTH:0] w;
    assign w[0] = spine;
    genvar k;
    generate for (k = 0; k < DEPTH; k = k + 1) begin : st
`ifdef MUT_MISSING
        if (k < DEPTH - 1)
`endif
`ifdef MUT_POLARITY
        if (k == 2) ot_dp_rrelay u (.clk(ck), .d(~w[k]), .q(w[k+1])); else
`endif
        ot_dp_rrelay u (.clk(ck), .d(w[k]), .q(w[k+1]));
`ifdef MUT_MISSING
        else assign w[k+1] = w[k];
`endif
    end endgenerate
    wire leaf;
`ifdef MUT_ASYNC
    qfd_dv_s5_rst2 u_leaf (.ck(ck), .rst_n(w[DEPTH]), .rst(leaf));
`else
    ot_qc_su_qfd_dv_s5_rst2 u_leaf (.ck(ck), .rst_n(w[DEPTH]), .rst(leaf));
`endif
    integer ec = 0, base = 0, base2 = 0, rel1 = -1, asr = -1, rel2 = -1, phase = 0, fails = 0;
    always @(posedge ck) ec = ec + 1;
    // phase 0 power-on low until the relay chain is flushed (DEPTH + 8 edges) | 1 first release | 2 hold 12 edges | 3 rst_n low for exactly LOW edges
    // (the leaf must fall DEPTH + 1 edges after the assertion even if the pulse is shorter) | 5 second release | 6 done
    always @(negedge ck) begin
        if (phase >= 3 && asr < 0 && leaf === 1'b0) asr = ec - base;
        if (phase == 0 && ec == DEPTH + 8) begin
            if (leaf !== 1'b0) begin $display("FAIL power-on: leaf not low after %0d edges of reset (DEPTH %0d LOW %0d)", ec, DEPTH, LOW); $finish; end
            rst_n <= 1; base = ec; phase = 1;
        end else if (phase == 1 && leaf === 1'b1) begin rel1 = ec - base; phase = 2; base = ec;
        end else if (phase == 2 && ec - base == 12) begin rst_n <= 0; base = ec; phase = 3;
        end else if (phase == 3) begin
            if (ec - base == LOW) begin rst_n <= 1; phase = 5; base2 = ec; end
        end else if (phase == 5 && asr >= 0 && leaf === 1'b1) begin rel2 = ec - base2; phase = 6;
            if (rel1 != EXP_REL) begin $display("FAIL release 1: leaf rose after edge %0d, expected %0d (DEPTH %0d LOW %0d)", rel1, EXP_REL, DEPTH, LOW); fails = fails + 1; end
            if (asr != EXP_ASR) begin $display("FAIL assert: leaf fell after edge %0d, expected %0d (DEPTH %0d LOW %0d)", asr, EXP_ASR, DEPTH, LOW); fails = fails + 1; end
            if (rel2 != EXP_REL) begin $display("FAIL release 2 (after a %0d-clock low pulse): leaf rose after edge %0d, expected %0d (DEPTH %0d)", LOW, rel2, EXP_REL, DEPTH); fails = fails + 1; end
            if (fails == 0) $display("PASS DEPTH %0d LOW %0d: release %0d / %0d, assert %0d (expected %0d), release after pulse %0d (expected %0d)", DEPTH, LOW, rel1, EXP_REL, asr, EXP_ASR, rel2, EXP_REL);
            $finish;
        end
        if (ec > 6000 + 3 * DEPTH + LOW) begin $display("FAIL timeout in phase %0d (DEPTH %0d LOW %0d)", phase, DEPTH, LOW); $finish; end
    end
    // the verdict is the last PASS/FAIL line; exit code is derived by the run script
endmodule
