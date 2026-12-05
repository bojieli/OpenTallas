module ot_sram_1r1w_128x256_m1_r2c2 (
    input  wire clk,
    input  wire r_ce_in,
    input  wire [6:0] r_addr_in,
    output reg  [255:0] rd_out,
    input  wire w_ce_in,
    input  wire [6:0] w_addr_in,
    input  wire [255:0] wd_in,
    input  wire [255:0] w_mask_in,
    input  wire [1:0] rr_en,
    input  wire [13:0] rr_addr,
    input  wire [1:0] cr_en,
    input  wire [15:0] cr_sel
);
    function [7:0] row_address(input [6:0] addr, input [1:0] enabled, input [13:0] repair);
        if (enabled[1] && (enabled[0] && addr == repair[6:0] ? 7'd0 : addr) == repair[13:7])
            row_address = 8'd129;
        else if (enabled[0] && addr == repair[6:0])
            row_address = 8'd128;
        else
            row_address = {1'b0, addr};
    endfunction
    wire [7:0] read_row = row_address(r_addr_in, rr_en, rr_addr);
    wire [7:0] write_row = row_address(w_addr_in, rr_en, rr_addr);
    reg [257:0] rows [0:129];
`ifndef SYNTHESIS
`ifndef OT_MEM_NO_INIT
    integer init_row;
    initial for (init_row=0; init_row<130; init_row=init_row+1)
        rows[init_row] = 0;
`endif
`endif
    wire [257:0] selected = rows[read_row];
    wire [257:0] data, mask;
    wire [255:0] read_data;
    genvar bit_index;
    generate for (bit_index=0; bit_index<256; bit_index=bit_index+1) begin : columns
        wire spare0 = cr_en[0] && cr_sel[7:0] == bit_index;
        wire spare1 = cr_en[1] && cr_sel[15:8] == bit_index;
        assign mask[bit_index] = w_mask_in[bit_index] && !spare0 && !spare1;
        assign data[bit_index] = wd_in[bit_index];
        assign read_data[bit_index] = spare1 ? selected[257] : spare0 ? selected[256] : selected[bit_index];
    end endgenerate
    assign mask[256] = cr_en[0] && (!cr_en[1] || cr_sel[7:0] != cr_sel[15:8]) && w_mask_in[cr_sel[7:0]];
    assign mask[257] = cr_en[1] && w_mask_in[cr_sel[15:8]];
    assign data[256] = wd_in[cr_sel[7:0]];
    assign data[257] = wd_in[cr_sel[15:8]];
    genvar row, column;
    generate for (row=0; row<130; row=row+1) begin : storage
        wire write_enable = w_ce_in && write_row == row;
        for (column=0; column<258; column=column+1) begin : bits
            always @(posedge clk)
                if (write_enable && mask[column])
                    rows[row][column] <= data[column];
        end
    end endgenerate
    always @(posedge clk)
        if (r_ce_in)
            rd_out <= read_data;
endmodule
