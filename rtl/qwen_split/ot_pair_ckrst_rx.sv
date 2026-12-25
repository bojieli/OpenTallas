`timescale 1ns/1ps
// =====================================================================================================================
// ROM die: receiver of the KV die's forwarded clock and reset pads (LINK.md "Clock": the KV clock is the ROM die's only clock).
//   ck_pad_i  -> one kept buffer -> ck_root_o, the root of the die clock tree.  No gate, no register, and no flop here runs on it.
//   rst_n_pad_i (active low, asynchronous): die_rst_n_o asserts without a clock edge.  It releases on clk (the clock that returns from
//             the die tree) FLUSH edges after the synchronised release, so every synchronous reset relay of the die has been
//             clocked to "reset" first, also when the clock starts only after the reset was asserted.
// The block takes no other reset: a die whose own reset returns through the spine cannot hold its reset source in reset.
// FLUSH >= 2 x the longest reset relay chain + margin (qfd_rstseq: 149 stages -> 512).
// Default off: nothing instantiates this module until a plan row asks for it.
// =====================================================================================================================
module ot_pair_ckrst_rx #(parameter integer FLUSH = 512, SYNC = 3) (
    input  wire ck_pad_i,
    input  wire rst_n_pad_i,
    output wire ck_root_o,
    input  wire clk,
    output reg  die_rst_n_o
);
    initial if (SYNC < 2 || FLUSH < 2) $error("ot_pair_ckrst_rx: SYNC >= 2 and FLUSH >= 2 required");
`ifdef SYNTHESIS
    (* keep = "true", dont_touch = "true" *) BUFx24_ASAP7_75t_R u_ck_root (.A(ck_pad_i), .Y(ck_root_o));
`else
    assign ck_root_o = ck_pad_i;
`endif
    localparam integer CW = $clog2(FLUSH + 1);
    (* keep = "true", dont_touch = "true", async_reg = "true" *) reg [SYNC-1:0] sync_r;
    reg [CW-1:0] n;
    wire done = n == CW'(FLUSH - 1);
    always @(posedge clk or negedge rst_n_pad_i)
        if (!rst_n_pad_i) begin
            sync_r <= {SYNC{1'b0}}; n <= {CW{1'b0}}; die_rst_n_o <= 1'b0;
        end else begin
            sync_r <= {sync_r[SYNC-2:0], 1'b1};
            if (sync_r[SYNC-1] && !done) n <= n + 1'b1;     // n and die_rst_n_o hold their reset value until sync_r is through
            if (sync_r[SYNC-1] && done) die_rst_n_o <= 1'b1;
        end
endmodule
