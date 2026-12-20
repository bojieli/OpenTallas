module edge32_candidate (
    input wire wclk, rclk, r_ce_in, w_ce_in,
    input wire [4:0] r_addr_in, w_addr_in,
    input wire [63:0] wd_in, w_mask_in,
    output reg [63:0] rd_out
);
    // Decode each row once. A write enable acts on the next rising
    // edge, without using a combinational gate in the clock path.
    wire [31:0] write_row = w_ce_in ? (32'b1 << w_addr_in) : 32'b0;
    wire [31:0] read_row = 32'b1 << r_addr_in;
    genvar row, bit_index;
    generate
        for (bit_index = 0; bit_index < 64; bit_index = bit_index + 1) begin: column
            wire [31:0] read_terms;
            for (row = 0; row < 32; row = row + 1) begin: bit_cell
                reg stored;
                always @(posedge wclk)
                    if (write_row[row] && w_mask_in[bit_index])
                        stored <= wd_in[bit_index];
                assign read_terms[row] = stored & read_row[row];
            end
            always @(posedge rclk)
                if (r_ce_in) rd_out[bit_index] <= |read_terms;
        end
    endgenerate
endmodule
