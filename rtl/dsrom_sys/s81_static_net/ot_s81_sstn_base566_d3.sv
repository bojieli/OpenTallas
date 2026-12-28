`timescale 1ns/1ps
// S81 D2 station core (frozen plan D2): ot_s81_sstn_base566_d3 with 3 registers per bit on cc / xa / xb (production: 2); status path so unchanged (2).
module ot_s81_sstn_base566_d3 (
    input wire ck, rs, input wire [14:0] cci, input wire [282:0] xai, input wire [265:0] xbi,
    input wire [1:0] e0, e1, c0, c1, si, input wire nf,
    output wire [14:0] cc, output wire [282:0] xa, output wire [265:0] xb, output wire [1:0] so);
    reg [281:0] ra, ral; reg [265:0] rb, rbl; reg xv, xvl; reg [14:0] rc, rcl; reg [1:0] status, e0l, e1l, c0l, c1l, sil; reg nfl;
    reg [281:0] ma0; reg [265:0] mb0; reg mv0; reg [14:0] mc0;
    always @(posedge ck) begin ral <= xai[281:0]; rbl <= xbi; ma0 <= ral; mb0 <= rbl; ra <= ma0; rb <= mb0; end
    always @(posedge ck or negedge rs)
        if (!rs) begin xvl <= 1'b0; rcl <= 15'd0; xv <= 1'b0; rc <= 15'd0; status <= 2'b00; e0l <= 2'b00; e1l <= 2'b00; c0l <= 2'b00; c1l <= 2'b00; sil <= 2'b00; nfl <= 1'b0; mv0 <= 1'b0; mc0 <= 15'd0; end
        else begin xvl <= xai[282]; rcl <= cci; mv0 <= xvl; mc0 <= rcl; xv <= mv0; rc <= mc0;
            e0l <= e0; e1l <= e1; c0l <= c0; c1l <= c1; sil <= si; nfl <= nf; status <= e0l | e1l | c0l | c1l | sil | {nfl, 1'b0}; end
    assign xa = {xv, ra}; assign xb = rb; assign cc = rc; assign so = status;
endmodule
