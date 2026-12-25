// synthetic netlist for tools/autoloop/test_exact_check.py
module t(input wire clk, input wire rst_n, output wire [3:0] q);
    reg [1:0] s;
    always @(posedge clk or negedge rst_n) if (!rst_n) s <= 2'b0; else s <= {s[0], 1'b1};
    reg rs2;
    always @(posedge clk or negedge rst_n) if (!rst_n) rs2 <= 1'b0; else rs2 <= s[1];
    reg [3:0] cnt;
    always @(posedge clk or negedge rs2) if (!rs2) cnt[1:0] <= 2'd0; else cnt[1:0] <= cnt[1:0] + 2'd3;
    always @(posedge clk or negedge s[1]) if (!s[1]) cnt[3:2] <= 2'd0; else cnt[3:2] <= cnt[3:2] + {1'b0, &cnt[1:0]} + 2'd0;
    assign q = cnt;
endmodule
