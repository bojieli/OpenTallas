// GENERATED: the odd column as the sealed R5f flat wrapper wires it (gold of the exactness bench)
`timescale 1ns/1ps
module hgcol_o_gold (
    input  wire clk,
    input  wire rel_i,
    input  wire [232:0] fk_e1_0_i,
    input  wire [232:0] fk_e1_1_i,
    input  wire [232:0] fk_e3_0_i,
    input  wire [232:0] fk_e3_1_i,
    input  wire [232:0] fk_e5_0_i,
    input  wire [232:0] fk_e5_1_i,
    input  wire [232:0] fk_e7_0_i,
    input  wire [232:0] fk_e7_1_i,
    output wire [33:0] kp_e1_0_o,
    output wire [33:0] kp_e1_1_o,
    output wire [33:0] kp_e3_0_o,
    output wire [33:0] kp_e3_1_o,
    output wire [33:0] kp_e5_0_o,
    output wire [33:0] kp_e5_1_o,
    output wire [33:0] kp_e7_0_o,
    output wire [33:0] kp_e7_1_o
);
    wire [0:0] ri_q = rel_i;
    wire [0:0] rs_ri_head2_u_score_rst_n_r1;
    ot_dp_rtail #(.D(3)) u_rs_r1 (.clk(clk), .a(1'b1), .d(ri_q[0]), .q(rs_ri_head2_u_score_rst_n_r1[0]));
    wire [0:0] rs_ri_head2_u_score_rst_n_r3;
    ot_dp_rtail #(.D(3)) u_rs_r3 (.clk(clk), .a(1'b1), .d(ri_q[0]), .q(rs_ri_head2_u_score_rst_n_r3[0]));
    wire [0:0] rs_ri_head2_u_score_rst_n_r5;
    ot_dp_rtail #(.D(3)) u_rs_r5 (.clk(clk), .a(1'b1), .d(ri_q[0]), .q(rs_ri_head2_u_score_rst_n_r5[0]));
    wire [0:0] rs_ri_head2_u_score_rst_n_r7;
    ot_dp_rtail #(.D(3)) u_rs_r7 (.clk(clk), .a(1'b1), .d(ri_q[0]), .q(rs_ri_head2_u_score_rst_n_r7[0]));
    kv3_head_eighth_e1 u_e1 (
        .g_t_2_u_l8__clk(clk),
        .g_t_2_u_stin__cr_i(fk_e1_0_i[232:217]),
        .g_t_2_u_stin__dr_i(fk_e1_0_i[216:0]),
        .g_t_2_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r1[0]),
        .g_t_2_u_stk__gf_o(kp_e1_0_o[33]),
        .g_t_2_u_stk__kp_o(kp_e1_0_o[31:0]),
        .g_t_2_u_stk__kpv_o(kp_e1_0_o[32]),
        .g_t_2_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r1[0]),
        .g_t_3_u_stin__cr_i(fk_e1_1_i[232:217]),
        .g_t_3_u_stin__dr_i(fk_e1_1_i[216:0]),
        .g_t_3_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r1[0]),
        .g_t_3_u_stk__gf_o(kp_e1_1_o[33]),
        .g_t_3_u_stk__kp_o(kp_e1_1_o[31:0]),
        .g_t_3_u_stk__kpv_o(kp_e1_1_o[32]),
        .g_t_3_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r1[0]),
        .strap_bsel(2'b00));
    kv3_head_eighth_e1 u_e3 (
        .g_t_2_u_l8__clk(clk),
        .g_t_2_u_stin__cr_i(fk_e3_0_i[232:217]),
        .g_t_2_u_stin__dr_i(fk_e3_0_i[216:0]),
        .g_t_2_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r3[0]),
        .g_t_2_u_stk__gf_o(kp_e3_0_o[33]),
        .g_t_2_u_stk__kp_o(kp_e3_0_o[31:0]),
        .g_t_2_u_stk__kpv_o(kp_e3_0_o[32]),
        .g_t_2_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r3[0]),
        .g_t_3_u_stin__cr_i(fk_e3_1_i[232:217]),
        .g_t_3_u_stin__dr_i(fk_e3_1_i[216:0]),
        .g_t_3_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r3[0]),
        .g_t_3_u_stk__gf_o(kp_e3_1_o[33]),
        .g_t_3_u_stk__kp_o(kp_e3_1_o[31:0]),
        .g_t_3_u_stk__kpv_o(kp_e3_1_o[32]),
        .g_t_3_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r3[0]),
        .strap_bsel(2'b01));
    kv3_head_eighth_e5 u_e5 (
        .g_t_10_u_l8__clk(clk),
        .g_t_10_u_stin__cr_i(fk_e5_0_i[232:217]),
        .g_t_10_u_stin__dr_i(fk_e5_0_i[216:0]),
        .g_t_10_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r5[0]),
        .g_t_10_u_stk__gf_o(kp_e5_0_o[33]),
        .g_t_10_u_stk__kp_o(kp_e5_0_o[31:0]),
        .g_t_10_u_stk__kpv_o(kp_e5_0_o[32]),
        .g_t_10_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r5[0]),
        .g_t_11_u_stin__cr_i(fk_e5_1_i[232:217]),
        .g_t_11_u_stin__dr_i(fk_e5_1_i[216:0]),
        .g_t_11_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r5[0]),
        .g_t_11_u_stk__gf_o(kp_e5_1_o[33]),
        .g_t_11_u_stk__kp_o(kp_e5_1_o[31:0]),
        .g_t_11_u_stk__kpv_o(kp_e5_1_o[32]),
        .g_t_11_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r5[0]),
        .strap_bsel(2'b10));
    kv3_head_eighth_e5 u_e7 (
        .g_t_10_u_l8__clk(clk),
        .g_t_10_u_stin__cr_i(fk_e7_0_i[232:217]),
        .g_t_10_u_stin__dr_i(fk_e7_0_i[216:0]),
        .g_t_10_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r7[0]),
        .g_t_10_u_stk__gf_o(kp_e7_0_o[33]),
        .g_t_10_u_stk__kp_o(kp_e7_0_o[31:0]),
        .g_t_10_u_stk__kpv_o(kp_e7_0_o[32]),
        .g_t_10_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r7[0]),
        .g_t_11_u_stin__cr_i(fk_e7_1_i[232:217]),
        .g_t_11_u_stin__dr_i(fk_e7_1_i[216:0]),
        .g_t_11_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r7[0]),
        .g_t_11_u_stk__gf_o(kp_e7_1_o[33]),
        .g_t_11_u_stk__kp_o(kp_e7_1_o[31:0]),
        .g_t_11_u_stk__kpv_o(kp_e7_1_o[32]),
        .g_t_11_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r7[0]),
        .strap_bsel(2'b11));
endmodule
