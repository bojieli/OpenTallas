// Formal surrogate of ot_sram_1r1w_32x128_m1_r0c0 (no faults, no redundancy): same port, read-first registered
// read (rd_out <= old word at a same-edge write), masked write, array initialised to 0 (model's initial block).
module ot_sram_1r1w_32x128_m1_r0c0 (input wire clk, input wire r_ce_in, input wire [4:0] r_addr_in, output reg [127:0] rd_out,
    input wire w_ce_in, input wire [4:0] w_addr_in, input wire [127:0] wd_in, input wire [127:0] w_mask_in);
    reg [127:0] arr [0:31];
    always @(posedge clk) begin
        if (r_ce_in) rd_out <= arr[r_addr_in];
        if (w_ce_in) arr[w_addr_in] <= (arr[w_addr_in] & ~w_mask_in) | (wd_in & w_mask_in);
    end
endmodule
