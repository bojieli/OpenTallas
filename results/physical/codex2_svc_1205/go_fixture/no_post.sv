module ot_dsrom_su_hcpost_lane_pr #(
    parameter integer ML = 5,
    parameter integer AL = 4,
    parameter integer MUTANT = 0
) (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        v,
    // PATH-S81 V1 (2026-10-25, COORD-approved tie census): r0..r3 carry BF16 rows; their low halves were constant 0 at
    // the only instantiation (ot_s81sl_vp {li[k], 16'd0}), i.e. 64 tied partition pins per lane (81,920 on the S81 die).
    // As for o: the pins keep their [31:16] bit names; the zero low half is formed inside this hard core.
    input  wire [31:16] r0, r1, r2, r3,
    input  wire [31:0] y,
    input  wire [31:0] c0, c1, c2, c3, p,
    output wire        vo,
    // OWNER DECISION 8 (2026-10-24): the lane's o[15:0] is constant 0 (BF16 result {hi, 16'd0}); it is not a pin of
    // this hard core (no constant output pins).  o keeps its [31:16] bit names (same pins as the closed view).
    output wire [31:16] o,
    output wire        fault
);
assign vo=0;assign o=0;assign fault=0;always @(posedge clk)if(rst_n && v)$fatal(1,"POST active");endmodule
