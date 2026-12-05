module compare(input wire clk, input wire [2147:0] s5, output wire mismatch);
    reg [2147:0] s6, s7;
    always @(posedge clk) begin
        s6 <= s5;
        s7 <= s6;
    end
    wire [2303:0] ref_words, new_words;
    baseline orig(s7, ref_words);
    genvar tile;
    for (tile=0; tile<4; tile=tile+1) begin : g_tile
        dsdv_svc_qk_tail tail(clk, s5[1088+265*tile +: 265], s5[24+tile], new_words[576*tile +: 576]);
    end
    assign mismatch = |(ref_words ^ new_words);
endmodule
