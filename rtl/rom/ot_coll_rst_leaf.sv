`timescale 1ns/1ps
// reset leaf (moved from ot_rom_oneshot_die_m.sv, el1011-q-coll 2026-10-11): async assert, 2-flop synchronous release
// STAGES 3 (OT_TP8S_RST3 of ot_coll_tp8_static): two more registers after the synchroniser (ot_coll_rst_third), release two clocks later.
module ot_coll_rst_leaf #(parameter integer STAGES = 2) (input wire clk, input wire arst_n, output wire q);
    (* async_reg = "true" *) reg [1:0] s;
    always @(posedge clk or negedge arst_n) if (!arst_n) s <= 2'b00; else s <= {s[0], 1'b1};
    generate if (STAGES == 3) begin : g_3
        ot_coll_rst_third u_r (.clk(clk), .d(s[1]), .q(q));
    end else begin : g_2
        assign q = s[1];
    end endgenerate
endmodule

// QC cores (OWNER DECISION 13): synchronous 2-stage relay, same release depth; selected by ot_coll_fold_slice SYNC_RST = 1.
// Defined here, next to the async leaf, so every source list that names ot_coll_rst_leaf.sv also resolves it.
module ot_qc_coll_rst_leaf (input wire clk, input wire arst_n, output wire q);
    reg [1:0] s;   // QC kit patch (OWNER DECISION 13): synchronous 2-stage relay, same release depth
    always @(posedge clk) if (!arst_n) s <= 2'b00; else s <= {s[0], 1'b1};
    assign q = s[1];
endmodule

// Two ordinary registers after a two-stage synchroniser (its sinks lie up to 750 um away: two hops).  No async pin: they fall one and two
// clocks after the synchroniser (the clock runs during reset) and have no reset leg of their own.  The reset copy step may copy them per
// region; the synchroniser stays single.
(* keep_hierarchy = 1 *) module ot_coll_rst_third (input wire clk, input wire d, output wire q);
    reg r_a, r_b;
    always @(posedge clk) begin r_a <= d; r_b <= r_a; end
`ifdef OT_COLL_RST4
    // three hops instead of two (coll_core trial 3: copies of the last register up to 459 um from their source)
    reg r_c;
    always @(posedge clk) r_c <= r_b;
    assign q = r_c;
`else
    assign q = r_b;
`endif
endmodule
