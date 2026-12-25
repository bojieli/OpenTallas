`timescale 1ns/1ps
// qfd_sysface_cseq_single_rom against qfd_sysface_cseq_single on every edge: two whole tokens, then random reset, reload,
// epoch strobes and halts.  cfg payload is compared where a write enable is high.  Plusargs: +OT_ROM_DIR=<content dir>
// (qc_dcal_single.viamap.hex), +CYC=<edges>, +EXPECT_BAD (content of another image: mismatches required).
module tb_qc_cseq_single_rom;
    reg ck = 0, rst_n = 0, reload = 0, epoch_go = 0, halt = 0;
    always #1 ck = ~ck;
    wire [16:0] cg, cd; wire [5:0] ag, ad; wire [31:0] dg, dd;
`define P(c,a,d) .ck(ck), .rst_n(rst_n), .reload(reload), .epoch_go(epoch_go), .halt(halt), .cfg_tx_we(c[0]), .cfg_rx_we(c[1]), \
        .cfg_addr(a), .cfg_data(d), .cal_start(c[2]), .cal_seg(c[3]), .cal_start_rx(c[4]), .cal_seg_rx(c[5]), .cal_user_tx(), \
        .cal_user_rx(), .cal_ready(c[6]), .running(c[7]), .layer(c[13:8]), .adm_done(c[14]), .seq_start(c[15]), .seq_seg(c[16])
    wire fg, fd;
    qfd_sysface_cseq_single g (`P(cg, ag, dg), .fault(fg));
    qfd_sysface_cseq_single_rom #(.IMAGE_INSTANCE("qc_dcal_single")) d (`P(cd, ad, dd), .fault(fd));
    wire [55:0] vg = {fg, cg, (cg[0] || cg[1]) ? {ag, dg} : 38'd0}, vd = {fd, cd, (cd[0] || cd[1]) ? {ad, dd} : 38'd0};
    integer cyc = 0, bad = 0, starts = 0, runs = 0, writes = 0, faults = 0, seed = 11, ncyc = 1500000, first = -1;
    initial if ($value$plusargs("CYC=%d", ncyc)) ;
    always @(negedge ck) begin
        cyc = cyc + 1;
        if (cyc > 6 && vg !== vd) begin
            bad = bad + 1;
            if (first < 0) first = cyc;
            if (bad < 6 && !$test$plusargs("EXPECT_BAD")) $display("MISMATCH %0d gold %h rom %h", cyc, vg, vd);
        end
        if (cg[2]) starts = starts + 1;
        if (cg[2] && cg[3]) runs = runs + 1;
        if (cg[0] || cg[1]) writes = writes + 1;
        if (fg) faults = faults + 1;
        if (cyc < 700000) begin
            rst_n <= cyc >= 4; epoch_go <= cyc >= 200 && cyc < 203;
        end else begin
            rst_n <= ($random(seed) & 8191) != 0;
            epoch_go <= (($random(seed) & 2047) == 0) ? 1'b1 : (epoch_go && ($random(seed) & 7) != 0);
            reload <= ($random(seed) & 511) == 0; halt <= ($random(seed) & 4095) == 0;
        end
        if (cyc == ncyc) begin
            $display("RESULT edges %0d mismatches %0d first %0d starts %0d token/admission runs %0d writes %0d fault edges %0d", cyc, bad, first,
                     starts, runs, writes, faults);
            if (starts < 73 || writes < 66 || (bad != 0) != ($test$plusargs("EXPECT_BAD") != 0)) begin $display("FAIL"); $fatal(1); end
            $display("PASS"); $finish;
        end
    end
endmodule
