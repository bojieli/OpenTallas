// synthetic netlist for tools/autoloop/test_exact_check.py
module t(input wire clk, input wire rst_n, output wire [3:0] q);
    reg [1:0] s;
    always @(posedge clk or negedge rst_n) if (!rst_n) s <= 2'b0; else s <= {s[0], 1'b1};
    reg rs2;
    always @(posedge clk or negedge rst_n) if (!rst_n) rs2 <= 1'b0; else rs2 <= s[1];
    reg [3:0] cnt;
    always @(posedge clk or negedge rs2) if (!rs2) cnt <= 4'd0; else cnt <= cnt + 4'd3;
    assign q = cnt;
endmodule
