`timescale 1ns/1ps
// S81 link lane, receive enable held back until the link has been live long enough.
// Why: after a reset the lane's receive path (landing ring, SerDes pipeline) can still hold a word of the partner from
// before the reset.  Its old acknowledge number is link fault code 2 at the new endpoint, sticky until the next reset.
// The lane takes a word only with rx[0] (rxv) high, so rxv stays low until 'live' has been 1 for LIVE clocks in a row;
// by then the old words have left the path.  A fixed count from the lane's own release is not enough: a partner that is
// released later delivers the old words after the count has run out.
// Placed in the slice wrapper in the lane's own clock region, between the landed rxv and the lane rx word: no port and
// no hard core changes (u_lep and u_ln<i> keep their netlists).  Used only with +define+OT_S81SL_RXV_LIVE.
// One register on rxv; once open it stays open until the next reset, so rx data latency does not change.
// Whole-link RTL simulation, single reset, S81 to S81: 16 and 64 live clocks fail (32 of 65 each), 128 passes 65 of 65, 256 passes
// 130 of 130.  LIVE below 256 is not released.
module ot_s81_rxv_live #(parameter integer LIVE = 256) (
    input  wire ck,
    input  wire rs,      // the lane's reset leaf (same as u_ln<i>.rs)
    input  wire live,    // PHY status of the lane's own rx port, rx<i>[513]
    input  wire en_i,    // rxv as landed from the endpoint
    output reg  en_o     // -> lane rx[0]
);
    localparam integer CW = $clog2(LIVE);
    reg live_q; reg [CW-1:0] cnt;
    always @(posedge ck or negedge rs)
        if (!rs) begin live_q <= 1'b0; cnt <= {CW{1'b0}}; en_o <= 1'b0; end
        else begin
            live_q <= live;
            if (!en_o) begin
                if (!(live_q && en_i)) cnt <= {CW{1'b0}};
                else if (cnt == CW'(LIVE-1)) en_o <= 1'b1;
                else cnt <= cnt + 1'b1;
            end
        end
endmodule
