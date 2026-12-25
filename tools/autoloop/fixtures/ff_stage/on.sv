// synthetic netlist for tools/autoloop/test_exact_check.py
module t(input wire clk, input wire rst_n, input wire [3:0] x, input wire [3:0] y, output reg [3:0] q);
    reg [3:0] a, b, a_s, b_s;
    always @(posedge clk) begin a <= x; b <= y; a_s <= a; b_s <= b; q <= (a_s ^ b_s) + a_s; end
endmodule
