// Landing-store implementation for the fully enabled 256-bit write mask and
// disabled redundancy ports of qkd_static_kv_landing_pc.
module codex_kv_rows(
    input wire clk,
    input wire read_en,
    input wire [6:0] read_addr,
    output wire [255:0] data_out,
    input wire write_en,
    input wire [6:0] write_addr,
    input wire [255:0] data_in
);
    wire [255:0] bank_out [0:7];
    reg [2:0] read_bank;
    always @(posedge clk)
        if (read_en) read_bank <= read_addr[6:4];

    for (genvar bank = 0; bank < 8; bank = bank + 1) begin : banks
        reg [255:0] rows [0:15];
        reg [255:0] read_data;
        assign bank_out[bank] = read_data;
`ifndef SYNTHESIS
`ifndef OT_MEM_NO_INIT
        integer row;
        initial for (row = 0; row < 16; row = row + 1) rows[row] = 0;
`endif
`endif
        always @(posedge clk) begin
            if (write_en && write_addr[6:4] == bank)
                rows[write_addr[3:0]] <= data_in;
            if (read_en && read_addr[6:4] == bank)
                read_data <= rows[read_addr[3:0]];
        end
    end
    assign data_out = bank_out[read_bank];
endmodule
