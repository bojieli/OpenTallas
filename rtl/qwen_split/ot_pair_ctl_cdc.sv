`timescale 1ns/1ps
// =====================================================================================================================
// KV die -> ROM die control pads (epoch strobe, link reset).  The ROM die runs from the KV die's forwarded clock: same
// frequency, unknown and slowly drifting phase (LINK.md "Clock").  Each module has the ports, D and nominal delay of the
// ot_dp_dly it replaces in the bound part, so no calendar date moves; the receive date of the strobe is D or D + 1 edges after the
// edge that first can see it, one of them per epoch.  That spread is only legal with OT_PAIR_ELASTIC on both dies.
// Default off: nothing instantiates these modules until a plan row asks for them.
//
//   ot_pair_strobe_tx   KV die, in place of u_d5_d2d_kv_fwd_epoch: first edge as ot_dp_dly, then held HOLD cycles.  A level pulse,
//                       not a toggle: the idle state is always 0, so a reset of only one die creates no strobe.
//   ot_pair_strobe_rx   ROM die, in place of u_d5_bump_fwd_epoch: SYNC synchroniser stages, rising edge detect, D stages in all.
//   ot_pair_rst_rx      ROM die, in place of u_d5_bump_fwd_lrst: asserts without a clock edge, releases D edges later.
// No reset pin, as ot_dp_dly: the chains flush in SYNC + 1 edges, the consumers must be held in reset that long after clock start.
// Two strobes must be at least HOLD + SYNC + 2 cycles apart.
// =====================================================================================================================
module ot_pair_strobe_tx #(parameter integer W = 1, D = 5, HOLD = 4) (
    input  wire         clk,
    input  wire [W-1:0] d,
    output reg  [W-1:0] q
);
    initial if (D < 2 || HOLD < 3) $error("ot_pair_strobe_tx: D >= 2 and HOLD >= 3 required");
    reg [W-1:0] r [0:D+HOLD-3];              // r[D-2] is the last stage before q; the later ones keep q high
    reg [W-1:0] any; integer i;
    always @* begin any = {W{1'b0}}; for (i = D - 2; i < D + HOLD - 2; i = i + 1) any = any | r[i]; end
    always @(posedge clk) begin
        r[0] <= d; for (i = 1; i < D + HOLD - 2; i = i + 1) r[i] <= r[i-1];
        q <= any;                            // flop at the pad: no glitch on the package wire
    end
endmodule

module ot_pair_strobe_rx #(parameter integer W = 1, D = 5, SYNC = 3) (
    input  wire         clk,
    input  wire [W-1:0] d,                   // asynchronous to clk
    output wire [W-1:0] q                    // one cycle per strobe
);
    initial if (SYNC < 2 || D < SYNC + 1) $error("ot_pair_strobe_rx: SYNC >= 2 and D >= SYNC + 1 required");
    genvar b;
    generate for (b = 0; b < W; b = b + 1) begin : g_b
        (* keep = "true", dont_touch = "true", async_reg = "true" *) reg [SYNC-1:0] sync_r;
        reg seen; reg [D-SYNC-1:0] p;
        wire rise = sync_r[SYNC-1] & ~seen;
        always @(posedge clk) begin
            sync_r <= {sync_r[SYNC-2:0], d[b]};
            seen   <= sync_r[SYNC-1];
            p      <= (p << 1) | (D - SYNC)'(rise);
        end
        assign q[b] = p[D-SYNC-1];
    end endgenerate
endmodule

module ot_pair_rst_rx #(parameter integer W = 1, D = 5) (
    input  wire         clk,
    input  wire [W-1:0] d,                   // active low, asynchronous to clk
    output wire [W-1:0] q                    // active low: asserts at once, releases on clk
);
    initial if (D < 2) $error("ot_pair_rst_rx: D >= 2 required");
    genvar b;
    generate for (b = 0; b < W; b = b + 1) begin : g_b
        (* keep = "true", dont_touch = "true", async_reg = "true" *) reg [D-1:0] sync_r;
        always @(posedge clk or negedge d[b])
            if (!d[b]) sync_r <= {D{1'b0}};
            else       sync_r <= {sync_r[D-2:0], 1'b1};
        assign q[b] = sync_r[D-1];
    end endgenerate
endmodule
