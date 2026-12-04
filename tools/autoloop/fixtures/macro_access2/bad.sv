// synthetic netlist for tools/autoloop/test_exact_check.py
module t(input wire clk, input wire rst_n, input wire [3:0] x, output wire [3:0] q);
    reg [3:0] addr, cap; reg ph;
    always @(posedge clk or negedge rst_n) if (!rst_n) ph <= 1'b0; else ph <= ~ph;
    always @(posedge clk) if (ph) addr <= x;
    always @(posedge clk) cap <= (addr * 4'd5) ^ {addr[0], addr[3:1]};
    assign q = cap;
endmodule
