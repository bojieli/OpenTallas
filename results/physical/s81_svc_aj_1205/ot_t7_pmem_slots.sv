// Each skid slot owns its synchronous SRAM read output. Host writes update
// both copies so a read sees the same old word on a simultaneous collision.
module ot_t7_pmem_slots (
    input wire clk,
    input wire [8:0] pr, wa,
    input wire [1:0] pstep,
    input wire owner, push, wp,
    input wire [511:0] wd, wm,
    output wire [1023:0] slot0, slot1
);
    wire [7:0] even_address = pr[8:1] + {7'd0, pr[0]};
    wire [1023:0] slots [0:1];
    for (genvar slot = 0; slot < 2; slot++) begin : g_slot
        wire capture = push && wp == 1'(slot);
        reg active, odd_first, tail;
        always @(posedge clk) if (capture) begin
            active <= owner;
            odd_first <= pr[0];
            tail <= pstep != 2;
        end
        wire [511:0] words [0:1];
        for (genvar bank = 0; bank < 2; bank++) begin : g_bank
            for (genvar slice = 0; slice < 2; slice++) begin : g_slice
                wire [255:0] mask = wm[256*slice+:256];
                ot_sram_1r1w_256x256_m1_r0c0 ram (
                    .clk(clk), .r_ce_in(capture),
                    .r_addr_in(bank == 0 ? even_address : pr[8:1]),
                    .rd_out(words[bank][256*slice+:256]),
                    .w_ce_in(wa[0] == 1'(bank) && |mask),
                    .w_addr_in(wa[8:1]), .wd_in(wd[256*slice+:256]), .w_mask_in(mask)
                );
            end
        end
        wire [511:0] first = odd_first ? words[1] : words[0];
        wire [511:0] second = odd_first ? words[0] : words[1];
        assign slots[slot] = active ? {tail ? {512{1'b1}} : second, first} : '0;
    end
    assign slot0 = slots[0];
    assign slot1 = slots[1];
endmodule
