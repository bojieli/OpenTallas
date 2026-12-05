module top(input wire clk, input wire [7:0] read_addr, input wire [23:0] write_addr,
           input wire [5:0] enable, output reg [1:0] data);
    reg [7:0] r;
    reg [23:0] w;
    reg [5:0] e;
    wire [1:0] out;
    always @(posedge clk) begin
        r <= read_addr;
        w <= write_addr;
        e <= enable;
        data <= out;
    end
`ifdef PIPE
    aj_writer_table store(r,out,w,{3{clk}},e);
`else
    ref_table store(r,out,w,{3{clk}},e);
`endif
endmodule
