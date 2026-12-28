`timescale 1ns/1ps
// S81 D2 station core (frozen plan D2): ot_s81_sstn_payload536_d2m3, data bits 44..535 with 2 registers (as production), meta bits 0..43 with 3.
module ot_s81_sstn_payload536_d2m3 (input wire ck, rs, input wire [535:0] i, output wire [535:0] o);
    reg [530:0] hi, hil; reg [2:0] lo, lol, ml0; reg [38:0] mh0; reg [1:0] valid, validl, mv0;
    always @(posedge ck) begin
        hil <= i[535:5]; lol <= i[3:1]; mh0 <= hil[38:0]; ml0 <= lol;
        hi <= {hil[530:39], mh0}; lo <= ml0;
    end
    always @(posedge ck or negedge rs)
        if (!rs) begin validl <= 2'b00; mv0 <= 2'b00; valid <= 2'b00; end
        else begin validl <= {i[4], i[0]}; mv0 <= validl; valid <= mv0; end
    assign o = {hi, valid[1], lo, valid[0]};
endmodule
