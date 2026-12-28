`timescale 1ns/1ps
// S81 D2 station core (frozen plan D2): ot_s81_sstn_payload536_d3 with 3 registers per bit (production: 2); extra stages between pin and output registers.
module ot_s81_sstn_payload536_d3 (input wire ck, rs, input wire [535:0] i, output wire [535:0] o);
    reg [530:0] hi, hil; reg [2:0] lo, lol; reg [1:0] valid, validl;
    reg [530:0] mh0; reg [2:0] ml0; reg [1:0] mv0;
    always @(posedge ck) begin hil <= i[535:5]; lol <= i[3:1]; mh0 <= hil; ml0 <= lol; hi <= mh0; lo <= ml0; end
    always @(posedge ck or negedge rs)
        if (!rs) begin validl <= 2'b00; valid <= 2'b00; mv0 <= 2'b00; end
        else begin validl <= {i[4], i[0]}; mv0 <= validl; valid <= mv0; end
    assign o = {hi, valid[1], lo, valid[0]};
endmodule
