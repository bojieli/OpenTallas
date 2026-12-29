`timescale 1ns/1ps
// One-clock-entry form of ot_s81sl_capc5r (S81-CAPC5R, COORD GO 28 Dec). The five-clock module is unchanged and kept.
// Logical view only: every region clock is ck. The physical block builds the regional offset inside
// (rt ahead of cw/ce/rn/rs by 60 ps TT / 47 ps FF); that is in the ECO database and its libraries, not here.
module ot_s81sl_capc5r_1ck #(
    parameter integer MUT = 0
) (
    input wire [279:0] rt_w,
    input wire [279:0] rt_e,
    input wire cfg_v,
    input wire [159:0] cfg_d,
    output wire [5:0] cw_s_v,
    output wire [71:0] cw_s_a,
    output wire [191:0] cw_s_d,
    output wire [3:0] cw_n_v,
    output wire [47:0] cw_n_a,
    output wire [127:0] cw_n_d,
    output wire fault,
    input wire ck,
    input wire rst_n_rt,
    input wire rst_n_cw,
    input wire rst_n_ce,
    input wire rst_n_rn,
    input wire rst_n_rs
);
    ot_s81sl_capc5r #(.MUT(MUT)) u_core (
        .rt_w(rt_w), .rt_e(rt_e), .cfg_v(cfg_v), .cfg_d(cfg_d),
        .cw_s_v(cw_s_v), .cw_s_a(cw_s_a), .cw_s_d(cw_s_d), .cw_n_v(cw_n_v), .cw_n_a(cw_n_a), .cw_n_d(cw_n_d), .fault(fault),
        .ck_rt(ck), .ck_cw(ck), .ck_ce(ck), .ck_rn(ck), .ck_rs(ck),
        .rst_n_rt(rst_n_rt), .rst_n_cw(rst_n_cw), .rst_n_ce(rst_n_ce), .rst_n_rn(rst_n_rn), .rst_n_rs(rst_n_rs));
endmodule
