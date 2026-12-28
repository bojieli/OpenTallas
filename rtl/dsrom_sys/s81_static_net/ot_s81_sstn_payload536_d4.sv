`timescale 1ns/1ps
// S81 D2 station core (frozen plan D2): ot_s81_sstn_payload536_d4 with 4 registers per bit, inverting data stages; function = 4 edges, true value at o.
module ot_s81_sstn_payload536_d4 (input wire ck, rs, input wire [535:0] i, output wire [535:0] o);
    reg [530:0] hil, mh0, mh1, hi; reg [2:0] lol, ml0, ml1, lo; reg [1:0] validl, mv0, mv1, valid;
    always @(posedge ck) begin hil <= ~i[535:5]; lol <= ~i[3:1]; mh0 <= ~hil; ml0 <= ~lol; mh1 <= ~mh0; ml1 <= ~ml0; hi <= ~mh1; lo <= ~ml1; end
    always @(posedge ck or negedge rs) if (!rs) begin validl <= 2'b00; mv0 <= 2'b00; mv1 <= 2'b00; valid <= 2'b00; end else begin validl <= {i[4], i[0]}; mv0 <= validl; mv1 <= mv0; valid <= mv1; end
    wire [530:0] ho = hi; wire [2:0] lq = lo;
    assign o = {ho, valid[1], lq, valid[0]};
endmodule
