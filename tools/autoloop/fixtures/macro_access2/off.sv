// synthetic netlist for tools/autoloop/test_exact_check.py
module t(input wire clk, input wire rst_n, input wire [3:0] x, output wire [3:0] q);
    reg [3:0] addr, cap;
    always @(posedge clk) begin addr <= x; cap <= (addr * 4'd5) ^ {addr[0], addr[3:1]}; end
    assign q = cap;
endmodule
