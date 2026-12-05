`timescale 1ns/1ps
// Register-file replacement experiment. Interface copied from the generated SRAM model.
// verilator lint_off BLKSEQ
// verilator lint_off WIDTH
// verilator lint_off UNUSED
module ot_sram_1r1w2c_64x546_m1 (
    input  wire wclk,
    input  wire rclk,
    input  wire r_ce_in,
    input  wire [5:0] r_addr_in,
    output reg  [545:0] rd_out,
    input  wire w_ce_in,
    input  wire [5:0] w_addr_in,
    input  wire [545:0] wd_in,
    input  wire [545:0] w_mask_in
);
    reg [545:0] data [0:63];
    always @(posedge rclk)
        if (r_ce_in)
            rd_out <= data[r_addr_in];
    genvar bit_index;
    generate for (bit_index = 0; bit_index < 546; bit_index = bit_index + 1) begin: bit_write
        always @(posedge wclk)
            if (w_ce_in && w_mask_in[bit_index])
                data[w_addr_in][bit_index] <= wd_in[bit_index];
    end endgenerate
endmodule
