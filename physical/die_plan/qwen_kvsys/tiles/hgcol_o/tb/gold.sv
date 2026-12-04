// GENERATED: the odd column as the sealed R5f flat wrapper wires it (gold of the exactness bench)
`timescale 1ns/1ps
module hgcol_o_gold (
    input  wire clk,
    input  wire rel_i,
    input  wire clk_t1,
    input  wire clk_t2,
    input  wire clk_t3,
    input  wire clk_c1,
    input  wire clk_c2,
    input  wire clk_c3,
    input  wire clk_c4,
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
    wire [31:0] w_head2_e1_g_t_2_u_stk_kp_o;
    wire [0:0] w_head2_e1_g_t_2_u_stk_kpv_o;
    wire [0:0] w_head2_e1_g_t_2_u_stk_gf_o;
    wire [31:0] w_head2_e1_g_t_3_u_stk_kp_o;
    wire [0:0] w_head2_e1_g_t_3_u_stk_kpv_o;
    wire [0:0] w_head2_e1_g_t_3_u_stk_gf_o;
    kv3_head_eighth_e1 u_e1 (
        .g_t_2_u_l8__clk(clk),
        .g_t_2_u_stin__cr_i(fk_e1_0_i[232:217]),
        .g_t_2_u_stin__dr_i(fk_e1_0_i[216:0]),
        .g_t_2_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r1[0]),
        .g_t_2_u_stk__gf_o(w_head2_e1_g_t_2_u_stk_gf_o),
        .g_t_2_u_stk__kp_o(w_head2_e1_g_t_2_u_stk_kp_o),
        .g_t_2_u_stk__kpv_o(w_head2_e1_g_t_2_u_stk_kpv_o),
        .g_t_2_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r1[0]),
        .g_t_3_u_stin__cr_i(fk_e1_1_i[232:217]),
        .g_t_3_u_stin__dr_i(fk_e1_1_i[216:0]),
        .g_t_3_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r1[0]),
        .g_t_3_u_stk__gf_o(w_head2_e1_g_t_3_u_stk_gf_o),
        .g_t_3_u_stk__kp_o(w_head2_e1_g_t_3_u_stk_kp_o),
        .g_t_3_u_stk__kpv_o(w_head2_e1_g_t_3_u_stk_kpv_o),
        .g_t_3_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r1[0]),
        .strap_bsel(2'b00));
    wire [31:0] w_head2_g_t_2_u_kst0_kp_o;
    wire [0:0] w_head2_g_t_2_u_kst0_kpv_o;
    wire [0:0] w_head2_g_t_2_u_kst0_gf_o;
    ot_qkh_head_kst_native #(.D(1)) u_t2_kst0 (.clk(clk), .gf_i(w_head2_e1_g_t_2_u_stk_gf_o[0]), .gf_o(w_head2_g_t_2_u_kst0_gf_o), .kp_i(w_head2_e1_g_t_2_u_stk_kp_o[31:0]), .kp_o(w_head2_g_t_2_u_kst0_kp_o), .kpv_i(w_head2_e1_g_t_2_u_stk_kpv_o[0]), .kpv_o(w_head2_g_t_2_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_t2_kst1 (.clk(clk), .gf_i(w_head2_g_t_2_u_kst0_gf_o[0]), .gf_o(kp_e1_0_o[33]), .kp_i(w_head2_g_t_2_u_kst0_kp_o[31:0]), .kp_o(kp_e1_0_o[31:0]), .kpv_i(w_head2_g_t_2_u_kst0_kpv_o[0]), .kpv_o(kp_e1_0_o[32]));
    wire [31:0] w_head2_g_t_3_u_kst0_kp_o;
    wire [0:0] w_head2_g_t_3_u_kst0_kpv_o;
    wire [0:0] w_head2_g_t_3_u_kst0_gf_o;
    ot_qkh_head_kst_native #(.D(1)) u_t3_kst0 (.clk(clk), .gf_i(w_head2_e1_g_t_3_u_stk_gf_o[0]), .gf_o(w_head2_g_t_3_u_kst0_gf_o), .kp_i(w_head2_e1_g_t_3_u_stk_kp_o[31:0]), .kp_o(w_head2_g_t_3_u_kst0_kp_o), .kpv_i(w_head2_e1_g_t_3_u_stk_kpv_o[0]), .kpv_o(w_head2_g_t_3_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_t3_kst1 (.clk(clk), .gf_i(w_head2_g_t_3_u_kst0_gf_o[0]), .gf_o(kp_e1_1_o[33]), .kp_i(w_head2_g_t_3_u_kst0_kp_o[31:0]), .kp_o(kp_e1_1_o[31:0]), .kpv_i(w_head2_g_t_3_u_kst0_kpv_o[0]), .kpv_o(kp_e1_1_o[32]));
    wire [31:0] w_head2_e3_g_t_2_u_stk_kp_o;
    wire [0:0] w_head2_e3_g_t_2_u_stk_kpv_o;
    wire [0:0] w_head2_e3_g_t_2_u_stk_gf_o;
    wire [31:0] w_head2_e3_g_t_3_u_stk_kp_o;
    wire [0:0] w_head2_e3_g_t_3_u_stk_kpv_o;
    wire [0:0] w_head2_e3_g_t_3_u_stk_gf_o;
    kv3_head_eighth_e1 u_e3 (
        .g_t_2_u_l8__clk(clk),
        .g_t_2_u_stin__cr_i(fk_e3_0_i[232:217]),
        .g_t_2_u_stin__dr_i(fk_e3_0_i[216:0]),
        .g_t_2_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r3[0]),
        .g_t_2_u_stk__gf_o(w_head2_e3_g_t_2_u_stk_gf_o),
        .g_t_2_u_stk__kp_o(w_head2_e3_g_t_2_u_stk_kp_o),
        .g_t_2_u_stk__kpv_o(w_head2_e3_g_t_2_u_stk_kpv_o),
        .g_t_2_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r3[0]),
        .g_t_3_u_stin__cr_i(fk_e3_1_i[232:217]),
        .g_t_3_u_stin__dr_i(fk_e3_1_i[216:0]),
        .g_t_3_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r3[0]),
        .g_t_3_u_stk__gf_o(w_head2_e3_g_t_3_u_stk_gf_o),
        .g_t_3_u_stk__kp_o(w_head2_e3_g_t_3_u_stk_kp_o),
        .g_t_3_u_stk__kpv_o(w_head2_e3_g_t_3_u_stk_kpv_o),
        .g_t_3_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r3[0]),
        .strap_bsel(2'b01));
    wire [31:0] w_head2_g_t_6_u_kst0_kp_o;
    wire [0:0] w_head2_g_t_6_u_kst0_kpv_o;
    wire [0:0] w_head2_g_t_6_u_kst0_gf_o;
    ot_qkh_head_kst_native #(.D(1)) u_t6_kst0 (.clk(clk), .gf_i(w_head2_e3_g_t_2_u_stk_gf_o[0]), .gf_o(w_head2_g_t_6_u_kst0_gf_o), .kp_i(w_head2_e3_g_t_2_u_stk_kp_o[31:0]), .kp_o(w_head2_g_t_6_u_kst0_kp_o), .kpv_i(w_head2_e3_g_t_2_u_stk_kpv_o[0]), .kpv_o(w_head2_g_t_6_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_t6_kst1 (.clk(clk), .gf_i(w_head2_g_t_6_u_kst0_gf_o[0]), .gf_o(kp_e3_0_o[33]), .kp_i(w_head2_g_t_6_u_kst0_kp_o[31:0]), .kp_o(kp_e3_0_o[31:0]), .kpv_i(w_head2_g_t_6_u_kst0_kpv_o[0]), .kpv_o(kp_e3_0_o[32]));
    wire [31:0] w_head2_g_t_7_u_kst0_kp_o;
    wire [0:0] w_head2_g_t_7_u_kst0_kpv_o;
    wire [0:0] w_head2_g_t_7_u_kst0_gf_o;
    ot_qkh_head_kst_native #(.D(1)) u_t7_kst0 (.clk(clk), .gf_i(w_head2_e3_g_t_3_u_stk_gf_o[0]), .gf_o(w_head2_g_t_7_u_kst0_gf_o), .kp_i(w_head2_e3_g_t_3_u_stk_kp_o[31:0]), .kp_o(w_head2_g_t_7_u_kst0_kp_o), .kpv_i(w_head2_e3_g_t_3_u_stk_kpv_o[0]), .kpv_o(w_head2_g_t_7_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_t7_kst1 (.clk(clk), .gf_i(w_head2_g_t_7_u_kst0_gf_o[0]), .gf_o(kp_e3_1_o[33]), .kp_i(w_head2_g_t_7_u_kst0_kp_o[31:0]), .kp_o(kp_e3_1_o[31:0]), .kpv_i(w_head2_g_t_7_u_kst0_kpv_o[0]), .kpv_o(kp_e3_1_o[32]));
    wire [31:0] w_head2_e5_g_t_10_u_stk_kp_o;
    wire [0:0] w_head2_e5_g_t_10_u_stk_kpv_o;
    wire [0:0] w_head2_e5_g_t_10_u_stk_gf_o;
    wire [31:0] w_head2_e5_g_t_11_u_stk_kp_o;
    wire [0:0] w_head2_e5_g_t_11_u_stk_kpv_o;
    wire [0:0] w_head2_e5_g_t_11_u_stk_gf_o;
    kv3_head_eighth_e5 u_e5 (
        .g_t_10_u_l8__clk(clk),
        .g_t_10_u_stin__cr_i(fk_e5_0_i[232:217]),
        .g_t_10_u_stin__dr_i(fk_e5_0_i[216:0]),
        .g_t_10_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r5[0]),
        .g_t_10_u_stk__gf_o(w_head2_e5_g_t_10_u_stk_gf_o),
        .g_t_10_u_stk__kp_o(w_head2_e5_g_t_10_u_stk_kp_o),
        .g_t_10_u_stk__kpv_o(w_head2_e5_g_t_10_u_stk_kpv_o),
        .g_t_10_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r5[0]),
        .g_t_11_u_stin__cr_i(fk_e5_1_i[232:217]),
        .g_t_11_u_stin__dr_i(fk_e5_1_i[216:0]),
        .g_t_11_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r5[0]),
        .g_t_11_u_stk__gf_o(w_head2_e5_g_t_11_u_stk_gf_o),
        .g_t_11_u_stk__kp_o(w_head2_e5_g_t_11_u_stk_kp_o),
        .g_t_11_u_stk__kpv_o(w_head2_e5_g_t_11_u_stk_kpv_o),
        .g_t_11_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r5[0]),
        .strap_bsel(2'b10));
    wire [31:0] w_head2_g_t_10_u_kst0_kp_o;
    wire [0:0] w_head2_g_t_10_u_kst0_kpv_o;
    wire [0:0] w_head2_g_t_10_u_kst0_gf_o;
    ot_qkh_head_kst_native #(.D(1)) u_t10_kst0 (.clk(clk), .gf_i(w_head2_e5_g_t_10_u_stk_gf_o[0]), .gf_o(w_head2_g_t_10_u_kst0_gf_o), .kp_i(w_head2_e5_g_t_10_u_stk_kp_o[31:0]), .kp_o(w_head2_g_t_10_u_kst0_kp_o), .kpv_i(w_head2_e5_g_t_10_u_stk_kpv_o[0]), .kpv_o(w_head2_g_t_10_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_t10_kst1 (.clk(clk), .gf_i(w_head2_g_t_10_u_kst0_gf_o[0]), .gf_o(kp_e5_0_o[33]), .kp_i(w_head2_g_t_10_u_kst0_kp_o[31:0]), .kp_o(kp_e5_0_o[31:0]), .kpv_i(w_head2_g_t_10_u_kst0_kpv_o[0]), .kpv_o(kp_e5_0_o[32]));
    wire [31:0] w_head2_g_t_11_u_kst0_kp_o;
    wire [0:0] w_head2_g_t_11_u_kst0_kpv_o;
    wire [0:0] w_head2_g_t_11_u_kst0_gf_o;
    ot_qkh_head_kst_native #(.D(1)) u_t11_kst0 (.clk(clk), .gf_i(w_head2_e5_g_t_11_u_stk_gf_o[0]), .gf_o(w_head2_g_t_11_u_kst0_gf_o), .kp_i(w_head2_e5_g_t_11_u_stk_kp_o[31:0]), .kp_o(w_head2_g_t_11_u_kst0_kp_o), .kpv_i(w_head2_e5_g_t_11_u_stk_kpv_o[0]), .kpv_o(w_head2_g_t_11_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_t11_kst1 (.clk(clk), .gf_i(w_head2_g_t_11_u_kst0_gf_o[0]), .gf_o(kp_e5_1_o[33]), .kp_i(w_head2_g_t_11_u_kst0_kp_o[31:0]), .kp_o(kp_e5_1_o[31:0]), .kpv_i(w_head2_g_t_11_u_kst0_kpv_o[0]), .kpv_o(kp_e5_1_o[32]));
    wire [31:0] w_head2_e7_g_t_10_u_stk_kp_o;
    wire [0:0] w_head2_e7_g_t_10_u_stk_kpv_o;
    wire [0:0] w_head2_e7_g_t_10_u_stk_gf_o;
    wire [31:0] w_head2_e7_g_t_11_u_stk_kp_o;
    wire [0:0] w_head2_e7_g_t_11_u_stk_kpv_o;
    wire [0:0] w_head2_e7_g_t_11_u_stk_gf_o;
    kv3_head_eighth_e5 u_e7 (
        .g_t_10_u_l8__clk(clk),
        .g_t_10_u_stin__cr_i(fk_e7_0_i[232:217]),
        .g_t_10_u_stin__dr_i(fk_e7_0_i[216:0]),
        .g_t_10_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r7[0]),
        .g_t_10_u_stk__gf_o(w_head2_e7_g_t_10_u_stk_gf_o),
        .g_t_10_u_stk__kp_o(w_head2_e7_g_t_10_u_stk_kp_o),
        .g_t_10_u_stk__kpv_o(w_head2_e7_g_t_10_u_stk_kpv_o),
        .g_t_10_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r7[0]),
        .g_t_11_u_stin__cr_i(fk_e7_1_i[232:217]),
        .g_t_11_u_stin__dr_i(fk_e7_1_i[216:0]),
        .g_t_11_u_stin__rst_n(rs_ri_head2_u_score_rst_n_r7[0]),
        .g_t_11_u_stk__gf_o(w_head2_e7_g_t_11_u_stk_gf_o),
        .g_t_11_u_stk__kp_o(w_head2_e7_g_t_11_u_stk_kp_o),
        .g_t_11_u_stk__kpv_o(w_head2_e7_g_t_11_u_stk_kpv_o),
        .g_t_11_u_stk__rst_n(rs_ri_head2_u_score_rst_n_r7[0]),
        .strap_bsel(2'b11));
    wire [31:0] w_head2_g_t_14_u_kst0_kp_o;
    wire [0:0] w_head2_g_t_14_u_kst0_kpv_o;
    wire [0:0] w_head2_g_t_14_u_kst0_gf_o;
    ot_qkh_head_kst_native #(.D(1)) u_t14_kst0 (.clk(clk), .gf_i(w_head2_e7_g_t_10_u_stk_gf_o[0]), .gf_o(w_head2_g_t_14_u_kst0_gf_o), .kp_i(w_head2_e7_g_t_10_u_stk_kp_o[31:0]), .kp_o(w_head2_g_t_14_u_kst0_kp_o), .kpv_i(w_head2_e7_g_t_10_u_stk_kpv_o[0]), .kpv_o(w_head2_g_t_14_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_t14_kst1 (.clk(clk), .gf_i(w_head2_g_t_14_u_kst0_gf_o[0]), .gf_o(kp_e7_0_o[33]), .kp_i(w_head2_g_t_14_u_kst0_kp_o[31:0]), .kp_o(kp_e7_0_o[31:0]), .kpv_i(w_head2_g_t_14_u_kst0_kpv_o[0]), .kpv_o(kp_e7_0_o[32]));
    wire [31:0] w_head2_g_t_15_u_kst0_kp_o;
    wire [0:0] w_head2_g_t_15_u_kst0_kpv_o;
    wire [0:0] w_head2_g_t_15_u_kst0_gf_o;
    ot_qkh_head_kst_native #(.D(1)) u_t15_kst0 (.clk(clk), .gf_i(w_head2_e7_g_t_11_u_stk_gf_o[0]), .gf_o(w_head2_g_t_15_u_kst0_gf_o), .kp_i(w_head2_e7_g_t_11_u_stk_kp_o[31:0]), .kp_o(w_head2_g_t_15_u_kst0_kp_o), .kpv_i(w_head2_e7_g_t_11_u_stk_kpv_o[0]), .kpv_o(w_head2_g_t_15_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_t15_kst1 (.clk(clk), .gf_i(w_head2_g_t_15_u_kst0_gf_o[0]), .gf_o(kp_e7_1_o[33]), .kp_i(w_head2_g_t_15_u_kst0_kp_o[31:0]), .kp_o(kp_e7_1_o[31:0]), .kpv_i(w_head2_g_t_15_u_kst0_kpv_o[0]), .kpv_o(kp_e7_1_o[32]));
endmodule
