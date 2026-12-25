`timescale 1ns/1ps
// =====================================================================================================================
// KV die: holds the HOST's request for the first link epoch until the ROM die has left reset.
// The link starts its first epoch with ONE forwarded strobe on the request's rising edge and never repeats it.  The HOST makes
// the request when its programme is installed; it releases the ROM die's reset when the HBM check is done.  Nothing orders the
// two, and a strobe that reaches the ROM die in reset is lost: the ROM side never starts, the KV side runs on.
//   rom_rst_n  the level this die sends to the ROM die's reset pad.  The ROM die releases its own reset a counted number of
//              edges of the same forwarded clock later (ot_pair_ckrst_rx FLUSH + synchroniser + reset spine); HOLD must exceed it.
//   req_i      request, one or more cycles; kept until it can go out.  go_o: one cycle, one edge after both conditions hold.
// rom_rst_n low again (soft reset) restarts the count and keeps an open request; rst_n low drops it.
// rom_rst_n is this die's own register, in this clock: nothing crosses a clock domain here, and the ROM die sends no "out of reset" level
// back (no bump for it).  The count is exact because the ROM die runs on this die's forwarded clock.
// LIMIT: the request isn't repeated.  The HOST's soft reset takes link and ROM reset low together and asks again, that works; a reset of
// the ROM die ALONE after the start leaves the link stopped until the HOST runs a soft reset.
// Default off: nothing instantiates this module until a plan row asks for it.
// =====================================================================================================================
module ot_pair_boot_hold #(parameter integer HOLD = 2048) (
    input  wire clk,
    input  wire rst_n,
    input  wire rom_rst_n,
    input  wire req_i,
    output reg  go_o
);
    initial if (HOLD < 2) $error("ot_pair_boot_hold: HOLD >= 2 required");
    localparam integer CW = $clog2(HOLD + 1);
    reg [CW-1:0] n;
    reg up, pend, req_d;
    wire rise = req_i & ~req_d;
    wire go = up & rom_rst_n & (pend | rise);
    always @(posedge clk)
        if (!rst_n) begin
            n <= {CW{1'b0}}; up <= 1'b0; pend <= 1'b0; req_d <= 1'b0; go_o <= 1'b0;
        end else begin
            req_d <= req_i;
            n  <= !rom_rst_n ? {CW{1'b0}} : up ? n : n + 1'b1;
            up <= rom_rst_n & (up | (n == CW'(HOLD - 1)));
            pend <= (pend | rise) & ~go;
            go_o <= go;
        end
endmodule
