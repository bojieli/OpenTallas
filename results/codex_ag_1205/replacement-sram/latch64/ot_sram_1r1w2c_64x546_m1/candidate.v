module ot_sram_1r1w2c_64x546_m1 (
    input wire wclk, rclk, r_ce_in, w_ce_in,
    input wire [5:0] r_addr_in, w_addr_in,
    input wire [545:0] wd_in, w_mask_in,
    output reg [545:0] rd_out
);
    wire write_enabled;
    wire [5:0] address;
    wire [545:0] mask, value;
    wire [63:0] word_select;
    DLLx1_ASAP7_75t_R wc_latch (.CLK(wclk), .D(w_ce_in), .Q(write_enabled));
    genvar row, bit_index, address_bit;
    generate
        for (address_bit = 0; address_bit < 6; address_bit = address_bit + 1) begin: address_hold
            DLLx1_ASAP7_75t_R latch (.CLK(wclk), .D(w_addr_in[address_bit]), .Q(address[address_bit]));
        end
        for (row = 0; row < 64; row = row + 1) begin: decode
            assign word_select[row] = wclk & write_enabled & (address == row);
        end
        for (bit_index = 0; bit_index < 546; bit_index = bit_index + 1) begin: column
            DLLx1_ASAP7_75t_R mask_latch (.CLK(wclk), .D(w_mask_in[bit_index]), .Q(mask[bit_index]));
            DLLx1_ASAP7_75t_R value_latch (.CLK(wclk), .D(wd_in[bit_index]), .Q(value[bit_index]));
            wire [63:0] read_terms;
            for (row = 0; row < 64; row = row + 1) begin: bit_cell
                wire stored;
                DHLx1_ASAP7_75t_R latch (.CLK(word_select[row] & mask[bit_index]), .D(value[bit_index]), .Q(stored));
                assign read_terms[row] = stored & (r_addr_in == row);
            end
            always @(posedge rclk)
                if (r_ce_in) rd_out[bit_index] <= |read_terms;
        end
    endgenerate
endmodule
