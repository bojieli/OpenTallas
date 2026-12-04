// synthetic netlist for tools/autoloop/test_exact_check.py
module t(input wire clk, input wire rst_n, input wire [3:0] x, output wire [3:0] q);
    reg [3:0] acc; reg [1:0] m;
    always @(posedge clk or negedge rst_n) if (!rst_n) begin acc <= 4'd0; m <= 2'd0; end else begin m <= acc[1:0] + x[1:0]; acc <= {acc[3:2] + x[3:2], m}; end
    assign q = acc;
endmodule
