`timescale 1ns/1ps
// core-specific reset leaf of the QC coll_fold cores (OWNER DECISION 13: rst_n of a hard core is a synchronous registered
// input; the 2-flop landing is a synchronous 2-stage relay of the same release depth).  Body = the text qc_core_wave patched
// into the kit of the counted cores (COLL_FOLD_COUNTED_PATCHES).  The shared ot_coll_rst_leaf (asynchronous assert) stays
// as it is for its 9 other users.
module ot_qc_coll_rst_leaf (input wire clk, input wire arst_n, output wire q);
    reg [1:0] s;   // QC kit patch (OWNER DECISION 13): synchronous 2-stage relay, same release depth
    always @(posedge clk) if (!arst_n) s <= 2'b00; else s <= {s[0], 1'b1};
    assign q = s[1];
endmodule
