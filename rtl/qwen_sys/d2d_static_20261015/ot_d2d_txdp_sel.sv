`timescale 1ns/1ps
// TXDP-SEL 2026-12-25: selectable capture delay of one TX port of the static pair link.  Used only with
// +define+OT_TXDP_SEL and TXDP_MAX > 0; without them the link end builds the constant shift register of TXDP as before.
//   last_d = din delayed by sel - 1 edges; the caller's capture flop adds the last one, so the port delay is sel edges.
//   Legal sel: 1..MAX.  sel = 0 or sel > MAX gives last_d = 0 for ever: the port never captures, the producer's record is a
//   stray and the end faults (never a silent wrong delay).  The bind refuses such a tie first (txdp_sel_check.py).
//   sel is a strap: tied outside the hardened block, constant from before reset release.  It is not synchronised.
module ot_d2d_txdp_sel #(parameter integer MAX = 32) (
    input  wire       ck,
    input  wire       rst_n,
    input  wire       din,
    input  wire [7:0] sel,
    output wire       last_d
);
    generate if (MAX < 2 || MAX > 255) begin : g_bad_max
        D2D_TXDP_MAX_OUT_OF_RANGE__2_to_255 u_bad_max ();
    end endgenerate
    reg  [MAX-2:0] sr;                    // sr[i] = din delayed i + 1 edges
    always @(posedge ck or negedge rst_n)
        if (!rst_n) sr <= {(MAX-1){1'b0}};
        else        sr <= {sr, din};
    wire [255:0] v = {{(256-MAX){1'b0}}, sr, din};   // v[i] = din delayed i edges; positions >= MAX are 0
    wire [7:0]   i = sel - 8'd1;                      // sel = 0 -> 255, always a 0 position because MAX <= 255
    assign last_d = v[i];
endmodule
