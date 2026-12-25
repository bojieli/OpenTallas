// synthetic netlist for tools/autoloop/test_exact_check.py
module t(input wire clk, input wire rst_n, input wire [3:0] x, output wire [3:0] q);
    reg [3:0] acc;
    always @(posedge clk or negedge rst_n) if (!rst_n) acc <= 4'd0; else acc <= acc + x;
    assign q = acc;
endmodule
