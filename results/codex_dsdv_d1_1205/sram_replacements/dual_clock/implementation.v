module ot_sram_1r1w2c_128x64_m1 (
    input  wire wclk,
    input  wire rclk,
    input  wire r_ce_in,
    input  wire [6:0] r_addr_in,
    output reg  [63:0] rd_out,
    input  wire w_ce_in,
    input  wire [6:0] w_addr_in,
    input  wire [63:0] wd_in,
    input  wire [63:0] w_mask_in
);
    reg [63:0] rows [0:127];
`ifndef SYNTHESIS
`ifndef OT_MEM_NO_INIT
    integer init_row;
    initial for (init_row=0; init_row<128; init_row=init_row+1)
        rows[init_row] = 0;
`endif
`endif
    genvar column;
    generate for (column=0; column<64; column=column+1) begin : bits
        always @(posedge wclk)
            if (w_ce_in && w_mask_in[column])
                rows[w_addr_in][column] <= wd_in[column];
    end endgenerate
    always @(posedge rclk)
        if (r_ce_in)
            rd_out <= rows[r_addr_in];
endmodule
