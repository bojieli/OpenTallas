// synthetic netlist for tools/autoloop/test_exact_check.py
module t(input wire clk, input wire rst_n, input wire [3:0] x, input wire [3:0] y, output wire [3:0] q, output wire [3:0] z);
    reg [3:0] a, c;
    always @(posedge clk) begin a <= x; c <= y; end
    assign q = a;
    assign z = c;
endmodule
