`timescale 1ns/1ps
// stand-ins for the engine columns and the tail: same ports and latency, a hash of key and loaded query instead of the arithmetic
module fk_chunk #(parameter integer PR = 0) (input wire clk, input wire rst_n, input wire [7:0] hb, input wire ql_v, input wire [7:0] ql_head, input wire [511:0] ql_codes,
    input wire [31:0] ql_sc, input wire [15:0] ql_w, input wire [543:0] k_key, output wire [31:0] c_sum, output wire c_fault);
    localparam integer L = 106 + 16 * PR;
    function automatic [31:0] fold(input [543:0] x, input [31:0] m); fold = m; for (int i = 0; i < 17; i++) fold = {fold[26:0], fold[31:27]} ^ (x[32 * i +: 32] * 32'h9E3779B1); endfunction
    reg [31:0] qx [0:7]; reg [31:0] d [0:255]; reg [7:0] p;
    wire [31:0] qa = qx[0] ^ (qx[1] * 3) ^ (qx[2] * 5) ^ (qx[3] * 7) ^ (qx[4] * 9) ^ (qx[5] * 11) ^ (qx[6] * 13) ^ (qx[7] * 15);
    always @(posedge clk or negedge rst_n) if (!rst_n) begin p <= 0; for (int i = 0; i < 8; i++) qx[i] <= 0; end
        else begin p <= p + 1; if (ql_v && ql_head >= hb && ql_head < hb + 8) qx[3'(ql_head)] <= fold({32'd0, ql_codes}, ql_sc) ^ {16'd0, ql_w}; end
    always @(posedge clk) d[p] <= fold(k_key, 32'(hb)) + qa;
    reg [31:0] o; always @(posedge clk) o <= d[8'(p - 8'(L - 1))];
    assign c_sum = o; assign c_fault = 1'b0;
endmodule
module fk_tail (input wire clk, input wire [127:0] i_sum, input wire [3:0] i_fault, output wire [15:0] o_score, output wire o_fault);
    reg [32:0] d [0:17]; wire [31:0] s = i_sum[31:0] + i_sum[63:32] * 3 + i_sum[95:64] * 5 + i_sum[127:96] * 7;
    always @(posedge clk) begin d[0] <= {|i_fault, s}; for (int i = 1; i < 18; i++) d[i] <= d[i - 1]; end
    assign o_score = d[17][31:16] ^ d[17][15:0]; assign o_fault = d[17][32];
endmodule
