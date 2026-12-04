// synthetic netlist for tools/autoloop/test_exact_check.py
module t(input wire clk, input wire rst_n, input wire [3:0] x, input wire [3:0] y, output wire [3:0] q, output wire [3:0] z);
    reg [3:0] a, c; reg [2:0] q_s;
    always @(posedge clk) begin a <= x; c <= y; q_s <= a[2:0]; end
    assign q = {a[3], q_s};
    assign z = c;
endmodule
