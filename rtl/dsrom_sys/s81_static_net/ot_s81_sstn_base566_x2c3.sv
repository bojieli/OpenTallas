`timescale 1ns/1ps
// S81 D2 station core (frozen plan D2): ot_s81_sstn_base566_x2c3: xa / xb 2 registers per bit, cc 3 (production 2 / 2); status path so unchanged (2).
module ot_s81_sstn_base566_x2c3 (
    input wire ck, rs, input wire [14:0] cci, input wire [282:0] xai, input wire [265:0] xbi,
    input wire [1:0] e0, e1, c0, c1, si, input wire nf,
    output wire [14:0] cc, output wire [282:0] xa, output wire [265:0] xb, output wire [1:0] so);
    reg [281:0] ra0, ra1; reg [265:0] rb0, rb1; reg xv0, xv1; reg [14:0] rc0, rc1, rc2;
    reg [1:0] status, e0l, e1l, c0l, c1l, sil; reg nfl;
    always @(posedge ck) begin ra0 <= xai[281:0]; ra1 <= ra0; rb0 <= xbi; rb1 <= rb0; end
    always @(posedge ck or negedge rs)
        if (!rs) begin xv0 <= 1'b0; xv1 <= 1'b0; rc0 <= 15'd0; rc1 <= 15'd0; rc2 <= 15'd0; status <= 2'b00; e0l <= 2'b00; e1l <= 2'b00; c0l <= 2'b00; c1l <= 2'b00; sil <= 2'b00; nfl <= 1'b0; end
        else begin xv0 <= xai[282]; xv1 <= xv0; rc0 <= cci; rc1 <= rc0; rc2 <= rc1;
            e0l <= e0; e1l <= e1; c0l <= c0; c1l <= c1; sil <= si; nfl <= nf; status <= e0l | e1l | c0l | c1l | sil | {nfl, 1'b0}; end
    assign xa = {xv1, ra1}; assign xb = rb1; assign cc = rc2; assign so = status;
endmodule
