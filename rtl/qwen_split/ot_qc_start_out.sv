`timescale 1ns/1ps
// =====================================================================================================================
// QC die START source (owner decision 13c: the die starts on an explicit START after reset).
//   boot_ok_i : the system face's boot_ok_o, registered: the boot replay reached its END row and no row was faulty.
//   start_o   : the die-wide START.  0 from the reset edge on (asynchronous clear), so every die reset takes START away; it rises
//               again only when the boot has completed once more.  A faulty boot never raises it; the fault itself leaves the die
//               on the face's own fault output, unchanged.
// The link-only reset (bump_fwd_lrst) does not restart the boot and does not touch START.
// Default off: nothing instantiates this module until a plan row asks for it (pair_cdc.start_out).
// =====================================================================================================================
module ot_qc_start_out (
    input  wire clk,
    input  wire rst_n,
    input  wire boot_ok_i,
    (* keep = "true" *) output reg start_o
);
    always @(posedge clk or negedge rst_n)
        if (!rst_n) start_o <= 1'b0;
        else        start_o <= boot_ok_i;
endmodule
