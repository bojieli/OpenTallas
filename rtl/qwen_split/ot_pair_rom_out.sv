`timescale 1ns/1ps
// ot_pair_rom_out -- KV die: the clock, the die reset, the epoch strobe and the link reset that leave for the ROM die as separate
// pads beside the UCIe macro (receivers: ot_pair_ckrst_rx, ot_pair_strobe_rx, ot_pair_rst_rx).  Replaces nothing: the as-built
// bump cells qkd_ckbump / qkd_fwdbump are models without an output pin.
//   rom_ck_o       the clock at ck_i, no cell in between: which tap feeds ck_i is the plan's choice
//   rom_rst_n_o    a register at the pad.  por_n_i (the package's die reset, a pad beside this one) clears it without a clock edge;
//                  it releases on clk, STG edges after rom_rst_n_i (the HOST's level for the ROM die) is high.  The HOST alone can pull
//                  it low again on clk.  STG - 1 plain stages carry the level across the block.
//   fwd_epoch_o    the last register of its chain (ot_pair_strobe_tx), no added edge: the calendars hold
//   fwd_lrst_n_o   active low like its receiver.  The link end's own output is HIGH while the KV die is in reset (its request register
//                  resets to 0), so the last register of this chain sits here: cleared with the die reset pad, falling with it, and low until that
//                  pad has been released.  The binder shortens the chain in front by this one register: same date as before.
// The input chain has no reset: the package reset must stay low until it is flushed (rom_rst_n_i's lane + STG edges of clock).
module ot_pair_rom_out #(parameter integer STG = 6) (
    input  wire clk,
    input  wire ck_i,
    input  wire por_n_i,        // active low, asynchronous
    input  wire rom_rst_n_i,    // active low, on clk
    input  wire fwd_epoch_i,
    input  wire fwd_lrst_n_i,
    output wire rom_ck_o,
    output wire rom_rst_n_o,
    output wire fwd_epoch_o,
    output wire fwd_lrst_n_o
);
    initial if (STG < 4) $error("ot_pair_rom_out: STG >= 4 required");
    (* keep = "true" *) reg [STG-4:0] trv;                                        // travel, resetless
    (* keep = "true", dont_touch = "true", async_reg = "true" *) reg [1:0] rel;    // release of por_n_i on clk
    (* keep = "true", dont_touch = "true" *) reg rst_q;                           // drives only the pad
    (* keep = "true", dont_touch = "true" *) reg lr_q;                            // drives only the pad
    always @(posedge clk) trv <= (trv << 1) | (STG - 3)'(rom_rst_n_i);
    always @(posedge clk or negedge por_n_i)
        if (!por_n_i) begin rel <= 2'b00; rst_q <= 1'b0; lr_q <= 1'b0; end
        else          begin rel <= {rel[0], trv[STG-4]}; rst_q <= rel[1]; lr_q <= fwd_lrst_n_i & rst_q & rel[1]; end
    assign rom_ck_o = ck_i;
    assign rom_rst_n_o = rst_q;
    assign fwd_epoch_o = fwd_epoch_i;
    assign fwd_lrst_n_o = lr_q;
endmodule
