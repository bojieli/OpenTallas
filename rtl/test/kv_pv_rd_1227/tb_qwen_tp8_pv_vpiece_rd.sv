// Delayed-equivalence bench: every non-zero tag at the input appears at the output exactly L cycles later with the
// same tag and data, and no other output cycle has a non-zero tag.  GAPMIN = smallest spacing driven.
`timescale 1ns/1ps
module tb_vp #(parameter integer MUT = 0, R = 0, GAPMIN = 2);
    localparam integer L = `OT_RD_NE(2) == 1 ? 0 : 2 + 2 + R;
    reg clk = 0, rst = 1;
    reg [1:0] it = 0;
    reg [127:0] id = 0;
    wire [1:0] ot;
    wire [127:0] od;
    wire fault;
    ot_qwen_tp8_pv_vpiece_rd #(.R(R), .MUT(MUT)) dut (.clk(clk), .rst(rst), .in_tag(it), .in_d(id),
        .out_tag(ot), .out_d(od), .fault(fault));
    always #1 clk = ~clk;
    reg [129:0] hist [0:15];
    integer c, gap = 0, words = 0, errs = 0, i;
    initial begin
        for (i = 0; i < 16; i++) hist[i] = 0;
        repeat (4) @(negedge clk);
        rst = 0;
        repeat (2) @(negedge clk);
        for (c = 0; c < 200000; c++) begin
            if (gap == 0 && c < 199900 && ($urandom % 4) != 0) begin
                it = 1 + ($urandom % 3);
                id = {$urandom, $urandom, $urandom, $urandom};
                gap = GAPMIN - 1;
            end else begin
                it = 0;
                id = {$urandom, $urandom, $urandom, $urandom};
                if (gap > 0) gap--;
            end
            hist[c % 16] = {it, id};
            #0.5;
            if (c >= L) begin
                if (hist[(c - L) % 16][129:128] != 0) begin
                    words++;
                    if ({ot, od} !== hist[(c - L) % 16]) errs++;
                end else if (ot !== 2'b00) errs++;
            end
            @(negedge clk);
        end
        $display("VPIECE MUT=%0d R=%0d GAPMIN=%0d L=%0d words=%0d errors=%0d fault=%0d %s", MUT, R, GAPMIN, L,
                 words, errs, fault, (errs == 0 && !fault && words > 1000) ? "PASS" : "FAIL");
        $finish;
    end
endmodule
