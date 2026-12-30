`timescale 1ns/1ps
// tb_s81_pl_land_rvld: lockstep of the chunked landing with the reader qualified by the writer's vld (RVLD 0) and by
// its own warm-up (RVLD 1).  Both see the same words and the same reset (the landing contract: one release edge for
// writer and reader), with random reset pulses of 1..12 edges.  PASS: outputs equal on every edge and data seen.
// Mutant: define LPLC_MUT_RVLD (no warm-up qualifier) must FAIL.
module tb_s81_pl_land_rvld;
    localparam integer W = 70, D = 4, K = 2, NB = 20000;
    reg ck = 0, rsi = 0;
    reg [W-1:0] i = 0;
    always #0.5 ck = ~ck;
    wire [D*W-1:0] bank;
    wire [D*3-1:0] epo;
    wire [D-1:0] vld0, vld1, vld2;
    wire [W-1:0] o0, o1;
    localparam integer CB = 24, NCK = (W + CB - 1) / CB;
    genvar c, s;
    generate for (c = 0; c < NCK; c = c + 1) begin : g_ck
        localparam integer CW = (W - c*CB < CB) ? W - c*CB : CB;
        wire [D*CW-1:0] cb;
        wire [D*3-1:0] ce;
        wire [D-1:0] cv;
        ot_pl_land_local_w #(.W(CW), .D(D)) u_w (.ck(ck), .rsi(rsi), .i(i[c*CB +: CW]), .bank(cb), .epo(ce), .vld(cv));
        ot_pl_land_local_r #(.W(CW), .D(D), .K(K), .RVLD(0)) u_r0 (.ck(ck), .rsi(rsi), .bank(cb), .epo(ce), .vld(cv), .o(o0[c*CB +: CW]));
        ot_pl_land_local_r #(.W(CW), .D(D), .K(K), .RVLD(1)) u_r1 (.ck(ck), .rsi(rsi), .bank(cb), .epo(ce), .vld(cv), .o(o1[c*CB +: CW]));
    end endgenerate
    integer cyc, bad = 0, seen = 0, resets = 0, hold = 0;
    initial begin
        repeat (6) @(negedge ck);
        rsi = 1;
        for (cyc = 0; cyc < NB; cyc = cyc + 1) begin
            @(negedge ck);
            if (o0 !== o1) begin bad = bad + 1; if (bad < 4) $display("ERR cyc %0d o0 %h o1 %h", cyc, o0, o1); end
            if (o0 != 0) seen = seen + 1;
            i = {$urandom, $urandom, $urandom};
            if (hold > 0) begin hold = hold - 1; if (hold == 0) rsi = 1; end
            else if (($urandom % 97) == 0) begin rsi = 0; hold = 1 + ($urandom % 12); resets = resets + 1; end
        end
        $display("TB_S81_PL_LAND_RVLD cycles %0d mismatches %0d data_cycles %0d resets %0d", NB, bad, seen, resets);
        if (bad == 0 && seen > NB / 2 && resets > 50) $display("TB_S81_PL_LAND_RVLD PASS");
        else $display("TB_S81_PL_LAND_RVLD FAIL");
        $finish;
    end
endmodule
