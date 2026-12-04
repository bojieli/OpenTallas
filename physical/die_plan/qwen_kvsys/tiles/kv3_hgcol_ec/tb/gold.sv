// GENERATED: the even column exactly as the flat R5f wrapper wires it (gold of the exactness bench)
`timescale 1ns/1ps
module kv3_hgcol_ec_gold (
    input  wire clk,
    input  wire rel_i,
    input  wire [1:0] strap_hid,
    input  wire clk_t1,
    input  wire clk_t2,
    input  wire clk_t3,
    input  wire clk_c1,
    input  wire clk_c2,
    input  wire clk_c3,
    input  wire clk_c4,
    output wire [232:0] fk_e1_0_o,
    output wire [232:0] fk_e1_1_o,
    output wire [232:0] fk_e3_0_o,
    output wire [232:0] fk_e3_1_o,
    output wire [232:0] fk_e5_0_o,
    output wire [232:0] fk_e5_1_o,
    output wire [232:0] fk_e7_0_o,
    output wire [232:0] fk_e7_1_o,
    input  wire [33:0] kp_e1_0_i,
    input  wire [33:0] kp_e1_1_i,
    input  wire [33:0] kp_e3_0_i,
    input  wire [33:0] kp_e3_1_i,
    input  wire [33:0] kp_e5_0_i,
    input  wire [33:0] kp_e5_1_i,
    input  wire [33:0] kp_e7_0_i,
    input  wire [33:0] kp_e7_1_i,
    input  wire [1558:0] g_bc_t,
    input  wire [15:0] g_bc_e,
    output wire [33:0] g_res
);
    wire [3:0] lk_head3_e0_g_front_0_u_front_c_in;
    wire [15:0] lk_head3_e0_g_front_0_u_front_e_in;
    wire [232:0] w_head3_e0_g_front_0_u_front_f_t2;
    wire [232:0] w_head3_e0_g_front_0_u_front_f_t3;
    wire [11:0] lk_head3_e0_g_front_0_u_front_lt_in;
    wire [0:0] w_head3_e0_g_front_0_u_front_pack_fault;
    wire [5:0] lk_head3_e0_g_front_0_u_front_q_beat_in;
    wire [511:0] lk_head3_e0_g_front_0_u_front_q_data_in;
    wire [0:0] lk_head3_e0_g_front_0_u_front_q_valid_in;
    wire [255:0] lk_head3_e0_g_front_0_u_front_row_in;
    wire [0:0] lk_head3_e0_g_front_0_u_front_rst_n;
    wire [0:0] lk_head3_e0_g_t_0_u_stin_rst_n;
    wire [0:0] lk_head3_e0_g_t_0_u_stk_rst_n;
    wire [0:0] lk_head3_e0_g_t_1_u_stin_rst_n;
    wire [0:0] lk_head3_e0_g_t_1_u_stk_rst_n;
    wire [0:0] w_head3_e0_u_kt_g_f;
    wire [13:0] lk_head3_e0_u_kt_gf_in;
    wire [447:0] lk_head3_e0_u_kt_kp_in;
    wire [13:0] lk_head3_e0_u_kt_kpv_in;
    wire [0:0] lk_head3_e0_u_kt_rst_n;
    wire [31:0] w_head3_e0_u_kt_sc_d;
    wire [0:0] w_head3_e0_u_kt_sc_f;
    wire [3:0] lk_head3_e2_g_front_1_u_front_c_in;
    wire [15:0] lk_head3_e2_g_front_1_u_front_e_in;
    wire [232:0] w_head3_e2_g_front_1_u_front_f_t2;
    wire [232:0] w_head3_e2_g_front_1_u_front_f_t3;
    wire [11:0] lk_head3_e2_g_front_1_u_front_lt_in;
    wire [0:0] w_head3_e2_g_front_1_u_front_pack_fault;
    wire [5:0] lk_head3_e2_g_front_1_u_front_q_beat_in;
    wire [511:0] lk_head3_e2_g_front_1_u_front_q_data_in;
    wire [0:0] lk_head3_e2_g_front_1_u_front_q_valid_in;
    wire [255:0] lk_head3_e2_g_front_1_u_front_row_in;
    wire [0:0] lk_head3_e2_g_front_1_u_front_rst_n;
    wire [0:0] lk_head3_e2_g_t_4_u_stin_rst_n;
    wire [0:0] w_head3_e2_g_t_4_u_stk_gf_o;
    wire [31:0] w_head3_e2_g_t_4_u_stk_kp_o;
    wire [0:0] w_head3_e2_g_t_4_u_stk_kpv_o;
    wire [0:0] lk_head3_e2_g_t_4_u_stk_rst_n;
    wire [0:0] lk_head3_e2_g_t_5_u_stin_rst_n;
    wire [0:0] w_head3_e2_g_t_5_u_stk_gf_o;
    wire [31:0] w_head3_e2_g_t_5_u_stk_kp_o;
    wire [0:0] w_head3_e2_g_t_5_u_stk_kpv_o;
    wire [0:0] lk_head3_e2_g_t_5_u_stk_rst_n;
    wire [3:0] lk_head3_e4_g_front_3_u_front_c_in;
    wire [15:0] lk_head3_e4_g_front_3_u_front_e_in;
    wire [232:0] w_head3_e4_g_front_3_u_front_f_t2;
    wire [232:0] w_head3_e4_g_front_3_u_front_f_t3;
    wire [11:0] lk_head3_e4_g_front_3_u_front_lt_in;
    wire [0:0] w_head3_e4_g_front_3_u_front_pack_fault;
    wire [5:0] lk_head3_e4_g_front_3_u_front_q_beat_in;
    wire [511:0] lk_head3_e4_g_front_3_u_front_q_data_in;
    wire [0:0] lk_head3_e4_g_front_3_u_front_q_valid_in;
    wire [255:0] lk_head3_e4_g_front_3_u_front_row_in;
    wire [0:0] lk_head3_e4_g_front_3_u_front_rst_n;
    wire [0:0] lk_head3_e4_g_t_12_u_stin_rst_n;
    wire [0:0] w_head3_e4_g_t_12_u_stk_gf_o;
    wire [31:0] w_head3_e4_g_t_12_u_stk_kp_o;
    wire [0:0] w_head3_e4_g_t_12_u_stk_kpv_o;
    wire [0:0] lk_head3_e4_g_t_12_u_stk_rst_n;
    wire [0:0] lk_head3_e4_g_t_13_u_stin_rst_n;
    wire [0:0] w_head3_e4_g_t_13_u_stk_gf_o;
    wire [31:0] w_head3_e4_g_t_13_u_stk_kp_o;
    wire [0:0] w_head3_e4_g_t_13_u_stk_kpv_o;
    wire [0:0] lk_head3_e4_g_t_13_u_stk_rst_n;
    wire [3:0] lk_head3_e6_g_front_3_u_front_c_in;
    wire [15:0] lk_head3_e6_g_front_3_u_front_e_in;
    wire [232:0] w_head3_e6_g_front_3_u_front_f_t2;
    wire [232:0] w_head3_e6_g_front_3_u_front_f_t3;
    wire [11:0] lk_head3_e6_g_front_3_u_front_lt_in;
    wire [0:0] w_head3_e6_g_front_3_u_front_pack_fault;
    wire [5:0] lk_head3_e6_g_front_3_u_front_q_beat_in;
    wire [511:0] lk_head3_e6_g_front_3_u_front_q_data_in;
    wire [0:0] lk_head3_e6_g_front_3_u_front_q_valid_in;
    wire [255:0] lk_head3_e6_g_front_3_u_front_row_in;
    wire [0:0] lk_head3_e6_g_front_3_u_front_rst_n;
    wire [0:0] lk_head3_e6_g_t_12_u_stin_rst_n;
    wire [0:0] w_head3_e6_g_t_12_u_stk_gf_o;
    wire [31:0] w_head3_e6_g_t_12_u_stk_kp_o;
    wire [0:0] w_head3_e6_g_t_12_u_stk_kpv_o;
    wire [0:0] lk_head3_e6_g_t_12_u_stk_rst_n;
    wire [0:0] lk_head3_e6_g_t_13_u_stin_rst_n;
    wire [0:0] w_head3_e6_g_t_13_u_stk_gf_o;
    wire [31:0] w_head3_e6_g_t_13_u_stk_kp_o;
    wire [0:0] w_head3_e6_g_t_13_u_stk_kpv_o;
    wire [0:0] lk_head3_e6_g_t_13_u_stk_rst_n;
    wire [1558:0] w_hst3_t2_ti_b;
    wire [15:0] w_hst3_t2_e_b;
    wire [0:0] rs_ri_head2_u_score_rst_n_r9;
    wire [0:0] w_head3_g_t_15_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_14_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_13_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_12_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_11_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_10_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_9_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_8_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_7_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_6_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_5_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_4_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_3_u_kst1_gf_o;
    wire [0:0] w_head3_g_t_2_u_kst1_gf_o;
    wire [31:0] w_head3_g_t_15_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_14_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_13_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_12_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_11_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_10_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_9_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_8_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_7_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_6_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_5_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_4_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_3_u_kst1_kp_o;
    wire [31:0] w_head3_g_t_2_u_kst1_kp_o;
    wire [0:0] w_head3_g_t_15_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_14_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_13_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_12_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_11_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_10_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_9_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_8_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_7_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_6_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_5_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_4_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_3_u_kst1_kpv_o;
    wire [0:0] w_head3_g_t_2_u_kst1_kpv_o;
    wire [0:0] w_head3_u_score_kt_rst_n;
    wire [0:0] rs_ri_head2_u_score_rst_n_r11;
    wire [0:0] rs_ri_head2_u_score_rst_n_r13;
    wire [0:0] rs_ri_head2_u_score_rst_n_r15;
    wire [0:0] w_head3_g_t_2_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_2_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_2_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_3_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_3_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_3_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_4_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_4_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_4_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_5_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_5_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_5_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_6_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_6_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_6_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_7_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_7_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_7_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_8_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_8_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_8_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_9_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_9_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_9_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_10_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_10_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_10_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_11_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_11_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_11_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_12_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_12_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_12_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_13_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_13_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_13_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_14_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_14_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_14_u_kst0_kpv_o;
    wire [0:0] w_head3_g_t_15_u_kst0_gf_o;
    wire [31:0] w_head3_g_t_15_u_kst0_kp_o;
    wire [0:0] w_head3_g_t_15_u_kst0_kpv_o;
    wire [3:0] lp_head3_u_score_pack_fault_0;
    wire [0:0] w_head3_u_score_gf_o;
    wire [0:0] rs_ri_head2_u_score_rst_n_r17;
    wire [31:0] w_head3_u_score_sc_o;
    wire [0:0] w_head3_u_score_sf_o;
    wire [15:0] w_hst3_g_e_b;
    wire [1558:0] w_hst3_g_ti_b;
    wire [15:0] w_head2_u_ftg_e_b;
    wire [1558:0] w_head2_u_ftg_ti_b;
    wire [33:0] w_hst3_s1_s_b;
    wire [33:0] w_head2_u_fts_s_b;
    kv3_head_eighth_e0  u_head3_e0 (
        .g_front_0_u_front__c_in(lk_head3_e0_g_front_0_u_front_c_in),
        .g_front_0_u_front__clk(clk),
        .g_front_0_u_front__e_in(lk_head3_e0_g_front_0_u_front_e_in),
        .g_front_0_u_front__f_t2(w_head3_e0_g_front_0_u_front_f_t2),
        .g_front_0_u_front__f_t3(w_head3_e0_g_front_0_u_front_f_t3),
        .g_front_0_u_front__lt_in(lk_head3_e0_g_front_0_u_front_lt_in),
        .g_front_0_u_front__pack_fault(w_head3_e0_g_front_0_u_front_pack_fault),
        .g_front_0_u_front__q_beat_in(lk_head3_e0_g_front_0_u_front_q_beat_in),
        .g_front_0_u_front__q_data_in(lk_head3_e0_g_front_0_u_front_q_data_in),
        .g_front_0_u_front__q_valid_in(lk_head3_e0_g_front_0_u_front_q_valid_in),
        .g_front_0_u_front__row_in(lk_head3_e0_g_front_0_u_front_row_in),
        .g_front_0_u_front__rst_n(lk_head3_e0_g_front_0_u_front_rst_n),
        .g_t_0_u_stin__rst_n(lk_head3_e0_g_t_0_u_stin_rst_n),
        .g_t_0_u_stk__rst_n(lk_head3_e0_g_t_0_u_stk_rst_n),
        .g_t_1_u_stin__rst_n(lk_head3_e0_g_t_1_u_stin_rst_n),
        .g_t_1_u_stk__rst_n(lk_head3_e0_g_t_1_u_stk_rst_n),
        .strap_bsel(2'b00),
        .strap_hid(strap_hid),
        .u_kt__g_f(w_head3_e0_u_kt_g_f),
        .u_kt__gf_in(lk_head3_e0_u_kt_gf_in),
        .u_kt__kp_in(lk_head3_e0_u_kt_kp_in),
        .u_kt__kpv_in(lk_head3_e0_u_kt_kpv_in),
        .u_kt__rst_n(lk_head3_e0_u_kt_rst_n),
        .u_kt__sc_d(w_head3_e0_u_kt_sc_d),
        .u_kt__sc_f(w_head3_e0_u_kt_sc_f));
    kv3_head_eighth_e2  u_head3_e2 (
        .g_front_1_u_front__c_in(lk_head3_e2_g_front_1_u_front_c_in),
        .g_front_1_u_front__clk(clk),
        .g_front_1_u_front__e_in(lk_head3_e2_g_front_1_u_front_e_in),
        .g_front_1_u_front__f_t2(w_head3_e2_g_front_1_u_front_f_t2),
        .g_front_1_u_front__f_t3(w_head3_e2_g_front_1_u_front_f_t3),
        .g_front_1_u_front__lt_in(lk_head3_e2_g_front_1_u_front_lt_in),
        .g_front_1_u_front__pack_fault(w_head3_e2_g_front_1_u_front_pack_fault),
        .g_front_1_u_front__q_beat_in(lk_head3_e2_g_front_1_u_front_q_beat_in),
        .g_front_1_u_front__q_data_in(lk_head3_e2_g_front_1_u_front_q_data_in),
        .g_front_1_u_front__q_valid_in(lk_head3_e2_g_front_1_u_front_q_valid_in),
        .g_front_1_u_front__row_in(lk_head3_e2_g_front_1_u_front_row_in),
        .g_front_1_u_front__rst_n(lk_head3_e2_g_front_1_u_front_rst_n),
        .g_t_4_u_stin__rst_n(lk_head3_e2_g_t_4_u_stin_rst_n),
        .g_t_4_u_stk__gf_o(w_head3_e2_g_t_4_u_stk_gf_o),
        .g_t_4_u_stk__kp_o(w_head3_e2_g_t_4_u_stk_kp_o),
        .g_t_4_u_stk__kpv_o(w_head3_e2_g_t_4_u_stk_kpv_o),
        .g_t_4_u_stk__rst_n(lk_head3_e2_g_t_4_u_stk_rst_n),
        .g_t_5_u_stin__rst_n(lk_head3_e2_g_t_5_u_stin_rst_n),
        .g_t_5_u_stk__gf_o(w_head3_e2_g_t_5_u_stk_gf_o),
        .g_t_5_u_stk__kp_o(w_head3_e2_g_t_5_u_stk_kp_o),
        .g_t_5_u_stk__kpv_o(w_head3_e2_g_t_5_u_stk_kpv_o),
        .g_t_5_u_stk__rst_n(lk_head3_e2_g_t_5_u_stk_rst_n),
        .strap_bsel(2'b01),
        .strap_hid(strap_hid));
    kv3_head_eighth_e6  u_head3_e4 (
        .g_front_3_u_front__c_in(lk_head3_e4_g_front_3_u_front_c_in),
        .g_front_3_u_front__clk(clk),
        .g_front_3_u_front__e_in(lk_head3_e4_g_front_3_u_front_e_in),
        .g_front_3_u_front__f_t2(w_head3_e4_g_front_3_u_front_f_t2),
        .g_front_3_u_front__f_t3(w_head3_e4_g_front_3_u_front_f_t3),
        .g_front_3_u_front__lt_in(lk_head3_e4_g_front_3_u_front_lt_in),
        .g_front_3_u_front__pack_fault(w_head3_e4_g_front_3_u_front_pack_fault),
        .g_front_3_u_front__q_beat_in(lk_head3_e4_g_front_3_u_front_q_beat_in),
        .g_front_3_u_front__q_data_in(lk_head3_e4_g_front_3_u_front_q_data_in),
        .g_front_3_u_front__q_valid_in(lk_head3_e4_g_front_3_u_front_q_valid_in),
        .g_front_3_u_front__row_in(lk_head3_e4_g_front_3_u_front_row_in),
        .g_front_3_u_front__rst_n(lk_head3_e4_g_front_3_u_front_rst_n),
        .g_t_12_u_stin__rst_n(lk_head3_e4_g_t_12_u_stin_rst_n),
        .g_t_12_u_stk__gf_o(w_head3_e4_g_t_12_u_stk_gf_o),
        .g_t_12_u_stk__kp_o(w_head3_e4_g_t_12_u_stk_kp_o),
        .g_t_12_u_stk__kpv_o(w_head3_e4_g_t_12_u_stk_kpv_o),
        .g_t_12_u_stk__rst_n(lk_head3_e4_g_t_12_u_stk_rst_n),
        .g_t_13_u_stin__rst_n(lk_head3_e4_g_t_13_u_stin_rst_n),
        .g_t_13_u_stk__gf_o(w_head3_e4_g_t_13_u_stk_gf_o),
        .g_t_13_u_stk__kp_o(w_head3_e4_g_t_13_u_stk_kp_o),
        .g_t_13_u_stk__kpv_o(w_head3_e4_g_t_13_u_stk_kpv_o),
        .g_t_13_u_stk__rst_n(lk_head3_e4_g_t_13_u_stk_rst_n),
        .strap_bsel(2'b10),
        .strap_hid(strap_hid));
    kv3_head_eighth_e6  u_head3_e6 (
        .g_front_3_u_front__c_in(lk_head3_e6_g_front_3_u_front_c_in),
        .g_front_3_u_front__clk(clk),
        .g_front_3_u_front__e_in(lk_head3_e6_g_front_3_u_front_e_in),
        .g_front_3_u_front__f_t2(w_head3_e6_g_front_3_u_front_f_t2),
        .g_front_3_u_front__f_t3(w_head3_e6_g_front_3_u_front_f_t3),
        .g_front_3_u_front__lt_in(lk_head3_e6_g_front_3_u_front_lt_in),
        .g_front_3_u_front__pack_fault(w_head3_e6_g_front_3_u_front_pack_fault),
        .g_front_3_u_front__q_beat_in(lk_head3_e6_g_front_3_u_front_q_beat_in),
        .g_front_3_u_front__q_data_in(lk_head3_e6_g_front_3_u_front_q_data_in),
        .g_front_3_u_front__q_valid_in(lk_head3_e6_g_front_3_u_front_q_valid_in),
        .g_front_3_u_front__row_in(lk_head3_e6_g_front_3_u_front_row_in),
        .g_front_3_u_front__rst_n(lk_head3_e6_g_front_3_u_front_rst_n),
        .g_t_12_u_stin__rst_n(lk_head3_e6_g_t_12_u_stin_rst_n),
        .g_t_12_u_stk__gf_o(w_head3_e6_g_t_12_u_stk_gf_o),
        .g_t_12_u_stk__kp_o(w_head3_e6_g_t_12_u_stk_kp_o),
        .g_t_12_u_stk__kpv_o(w_head3_e6_g_t_12_u_stk_kpv_o),
        .g_t_12_u_stk__rst_n(lk_head3_e6_g_t_12_u_stk_rst_n),
        .g_t_13_u_stin__rst_n(lk_head3_e6_g_t_13_u_stin_rst_n),
        .g_t_13_u_stk__gf_o(w_head3_e6_g_t_13_u_stk_gf_o),
        .g_t_13_u_stk__kp_o(w_head3_e6_g_t_13_u_stk_kp_o),
        .g_t_13_u_stk__kpv_o(w_head3_e6_g_t_13_u_stk_kpv_o),
        .g_t_13_u_stk__rst_n(lk_head3_e6_g_t_13_u_stk_rst_n),
        .strap_bsel(2'b11),
        .strap_hid(strap_hid));
    ot_dp_lk #(.W(4)) u_lk_nk_head3_e0_g_front_0_u_front_c_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[3:0]),
        .q(lk_head3_e0_g_front_0_u_front_c_in));
    ot_dp_lk #(.W(16)) u_lk_nk_head3_e0_g_front_0_u_front_e_in (
        .clk(clk),
        .d(w_hst3_t2_e_b[15:0]),
        .q(lk_head3_e0_g_front_0_u_front_e_in));
    ot_dp_lk #(.W(12)) u_lk_nk_head3_e0_g_front_0_u_front_lt_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1039:1028]),
        .q(lk_head3_e0_g_front_0_u_front_lt_in));
    ot_dp_lk #(.W(6)) u_lk_nk_head3_e0_g_front_0_u_front_q_beat_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1046:1041]),
        .q(lk_head3_e0_g_front_0_u_front_q_beat_in));
    ot_dp_lk #(.W(512)) u_lk_nk_head3_e0_g_front_0_u_front_q_data_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1558:1047]),
        .q(lk_head3_e0_g_front_0_u_front_q_data_in));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e0_g_front_0_u_front_q_valid_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1040]),
        .q(lk_head3_e0_g_front_0_u_front_q_valid_in));
    ot_dp_lk #(.W(256)) u_lk_nk_head3_e0_g_front_0_u_front_row_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[259:4]),
        .q(lk_head3_e0_g_front_0_u_front_row_in));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e0_g_front_0_u_front_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r9[0]),
        .q(lk_head3_e0_g_front_0_u_front_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e0_g_t_0_u_stin_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r9[0]),
        .q(lk_head3_e0_g_t_0_u_stin_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e0_g_t_0_u_stk_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r9[0]),
        .q(lk_head3_e0_g_t_0_u_stk_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e0_g_t_1_u_stin_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r9[0]),
        .q(lk_head3_e0_g_t_1_u_stin_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e0_g_t_1_u_stk_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r9[0]),
        .q(lk_head3_e0_g_t_1_u_stk_rst_n));
    ot_dp_lk #(.W(14)) u_lk_nk_head3_e0_u_kt_gf_in (
        .clk(clk),
        .d({w_head3_g_t_15_u_kst1_gf_o[0], w_head3_g_t_14_u_kst1_gf_o[0], w_head3_g_t_13_u_kst1_gf_o[0], w_head3_g_t_12_u_kst1_gf_o[0], w_head3_g_t_11_u_kst1_gf_o[0], w_head3_g_t_10_u_kst1_gf_o[0], w_head3_g_t_9_u_kst1_gf_o[0], w_head3_g_t_8_u_kst1_gf_o[0], w_head3_g_t_7_u_kst1_gf_o[0], w_head3_g_t_6_u_kst1_gf_o[0], w_head3_g_t_5_u_kst1_gf_o[0], w_head3_g_t_4_u_kst1_gf_o[0], w_head3_g_t_3_u_kst1_gf_o[0], w_head3_g_t_2_u_kst1_gf_o[0]}),
        .q(lk_head3_e0_u_kt_gf_in));
    ot_dp_lk #(.W(448)) u_lk_nk_head3_e0_u_kt_kp_in (
        .clk(clk),
        .d({w_head3_g_t_15_u_kst1_kp_o[31:0], w_head3_g_t_14_u_kst1_kp_o[31:0], w_head3_g_t_13_u_kst1_kp_o[31:0], w_head3_g_t_12_u_kst1_kp_o[31:0], w_head3_g_t_11_u_kst1_kp_o[31:0], w_head3_g_t_10_u_kst1_kp_o[31:0], w_head3_g_t_9_u_kst1_kp_o[31:0], w_head3_g_t_8_u_kst1_kp_o[31:0], w_head3_g_t_7_u_kst1_kp_o[31:0], w_head3_g_t_6_u_kst1_kp_o[31:0], w_head3_g_t_5_u_kst1_kp_o[31:0], w_head3_g_t_4_u_kst1_kp_o[31:0], w_head3_g_t_3_u_kst1_kp_o[31:0], w_head3_g_t_2_u_kst1_kp_o[31:0]}),
        .q(lk_head3_e0_u_kt_kp_in));
    ot_dp_lk #(.W(14)) u_lk_nk_head3_e0_u_kt_kpv_in (
        .clk(clk),
        .d({w_head3_g_t_15_u_kst1_kpv_o[0], w_head3_g_t_14_u_kst1_kpv_o[0], w_head3_g_t_13_u_kst1_kpv_o[0], w_head3_g_t_12_u_kst1_kpv_o[0], w_head3_g_t_11_u_kst1_kpv_o[0], w_head3_g_t_10_u_kst1_kpv_o[0], w_head3_g_t_9_u_kst1_kpv_o[0], w_head3_g_t_8_u_kst1_kpv_o[0], w_head3_g_t_7_u_kst1_kpv_o[0], w_head3_g_t_6_u_kst1_kpv_o[0], w_head3_g_t_5_u_kst1_kpv_o[0], w_head3_g_t_4_u_kst1_kpv_o[0], w_head3_g_t_3_u_kst1_kpv_o[0], w_head3_g_t_2_u_kst1_kpv_o[0]}),
        .q(lk_head3_e0_u_kt_kpv_in));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e0_u_kt_rst_n (
        .clk(clk),
        .d(w_head3_u_score_kt_rst_n[0]),
        .q(lk_head3_e0_u_kt_rst_n));
    ot_dp_lk #(.W(4)) u_lk_nk_head3_e2_g_front_1_u_front_c_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[3:0]),
        .q(lk_head3_e2_g_front_1_u_front_c_in));
    ot_dp_lk #(.W(16)) u_lk_nk_head3_e2_g_front_1_u_front_e_in (
        .clk(clk),
        .d(w_hst3_t2_e_b[15:0]),
        .q(lk_head3_e2_g_front_1_u_front_e_in));
    ot_dp_lk #(.W(12)) u_lk_nk_head3_e2_g_front_1_u_front_lt_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1039:1028]),
        .q(lk_head3_e2_g_front_1_u_front_lt_in));
    ot_dp_lk #(.W(6)) u_lk_nk_head3_e2_g_front_1_u_front_q_beat_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1046:1041]),
        .q(lk_head3_e2_g_front_1_u_front_q_beat_in));
    ot_dp_lk #(.W(512)) u_lk_nk_head3_e2_g_front_1_u_front_q_data_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1558:1047]),
        .q(lk_head3_e2_g_front_1_u_front_q_data_in));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e2_g_front_1_u_front_q_valid_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1040]),
        .q(lk_head3_e2_g_front_1_u_front_q_valid_in));
    ot_dp_lk #(.W(256)) u_lk_nk_head3_e2_g_front_1_u_front_row_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[515:260]),
        .q(lk_head3_e2_g_front_1_u_front_row_in));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e2_g_front_1_u_front_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r11[0]),
        .q(lk_head3_e2_g_front_1_u_front_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e2_g_t_4_u_stin_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r11[0]),
        .q(lk_head3_e2_g_t_4_u_stin_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e2_g_t_4_u_stk_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r11[0]),
        .q(lk_head3_e2_g_t_4_u_stk_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e2_g_t_5_u_stin_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r11[0]),
        .q(lk_head3_e2_g_t_5_u_stin_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e2_g_t_5_u_stk_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r11[0]),
        .q(lk_head3_e2_g_t_5_u_stk_rst_n));
    ot_dp_lk #(.W(4)) u_lk_nk_head3_e4_g_front_3_u_front_c_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[3:0]),
        .q(lk_head3_e4_g_front_3_u_front_c_in));
    ot_dp_lk #(.W(16)) u_lk_nk_head3_e4_g_front_3_u_front_e_in (
        .clk(clk),
        .d(w_hst3_t2_e_b[15:0]),
        .q(lk_head3_e4_g_front_3_u_front_e_in));
    ot_dp_lk #(.W(12)) u_lk_nk_head3_e4_g_front_3_u_front_lt_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1039:1028]),
        .q(lk_head3_e4_g_front_3_u_front_lt_in));
    ot_dp_lk #(.W(6)) u_lk_nk_head3_e4_g_front_3_u_front_q_beat_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1046:1041]),
        .q(lk_head3_e4_g_front_3_u_front_q_beat_in));
    ot_dp_lk #(.W(512)) u_lk_nk_head3_e4_g_front_3_u_front_q_data_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1558:1047]),
        .q(lk_head3_e4_g_front_3_u_front_q_data_in));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e4_g_front_3_u_front_q_valid_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1040]),
        .q(lk_head3_e4_g_front_3_u_front_q_valid_in));
    ot_dp_lk #(.W(256)) u_lk_nk_head3_e4_g_front_3_u_front_row_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[771:516]),
        .q(lk_head3_e4_g_front_3_u_front_row_in));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e4_g_front_3_u_front_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r13[0]),
        .q(lk_head3_e4_g_front_3_u_front_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e4_g_t_12_u_stin_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r13[0]),
        .q(lk_head3_e4_g_t_12_u_stin_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e4_g_t_12_u_stk_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r13[0]),
        .q(lk_head3_e4_g_t_12_u_stk_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e4_g_t_13_u_stin_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r13[0]),
        .q(lk_head3_e4_g_t_13_u_stin_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e4_g_t_13_u_stk_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r13[0]),
        .q(lk_head3_e4_g_t_13_u_stk_rst_n));
    ot_dp_lk #(.W(4)) u_lk_nk_head3_e6_g_front_3_u_front_c_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[3:0]),
        .q(lk_head3_e6_g_front_3_u_front_c_in));
    ot_dp_lk #(.W(16)) u_lk_nk_head3_e6_g_front_3_u_front_e_in (
        .clk(clk),
        .d(w_hst3_t2_e_b[15:0]),
        .q(lk_head3_e6_g_front_3_u_front_e_in));
    ot_dp_lk #(.W(12)) u_lk_nk_head3_e6_g_front_3_u_front_lt_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1039:1028]),
        .q(lk_head3_e6_g_front_3_u_front_lt_in));
    ot_dp_lk #(.W(6)) u_lk_nk_head3_e6_g_front_3_u_front_q_beat_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1046:1041]),
        .q(lk_head3_e6_g_front_3_u_front_q_beat_in));
    ot_dp_lk #(.W(512)) u_lk_nk_head3_e6_g_front_3_u_front_q_data_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1558:1047]),
        .q(lk_head3_e6_g_front_3_u_front_q_data_in));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e6_g_front_3_u_front_q_valid_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1040]),
        .q(lk_head3_e6_g_front_3_u_front_q_valid_in));
    ot_dp_lk #(.W(256)) u_lk_nk_head3_e6_g_front_3_u_front_row_in (
        .clk(clk),
        .d(w_hst3_t2_ti_b[1027:772]),
        .q(lk_head3_e6_g_front_3_u_front_row_in));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e6_g_front_3_u_front_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r15[0]),
        .q(lk_head3_e6_g_front_3_u_front_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e6_g_t_12_u_stin_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r15[0]),
        .q(lk_head3_e6_g_t_12_u_stin_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e6_g_t_12_u_stk_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r15[0]),
        .q(lk_head3_e6_g_t_12_u_stk_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e6_g_t_13_u_stin_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r15[0]),
        .q(lk_head3_e6_g_t_13_u_stin_rst_n));
    ot_dp_lk #(.W(1)) u_lk_nk_head3_e6_g_t_13_u_stk_rst_n (
        .clk(clk),
        .d(rs_ri_head2_u_score_rst_n_r15[0]),
        .q(lk_head3_e6_g_t_13_u_stk_rst_n));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_2_u_kst0 (
        .clk(clk),
        .gf_i(kp_e1_0_i[33]),
        .gf_o(w_head3_g_t_2_u_kst0_gf_o),
        .kp_i(kp_e1_0_i[31:0]),
        .kp_o(w_head3_g_t_2_u_kst0_kp_o),
        .kpv_i(kp_e1_0_i[32]),
        .kpv_o(w_head3_g_t_2_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_2_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_2_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_2_u_kst1_gf_o),
        .kp_i(w_head3_g_t_2_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_2_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_2_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_2_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_3_u_kst0 (
        .clk(clk),
        .gf_i(kp_e1_1_i[33]),
        .gf_o(w_head3_g_t_3_u_kst0_gf_o),
        .kp_i(kp_e1_1_i[31:0]),
        .kp_o(w_head3_g_t_3_u_kst0_kp_o),
        .kpv_i(kp_e1_1_i[32]),
        .kpv_o(w_head3_g_t_3_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_3_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_3_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_3_u_kst1_gf_o),
        .kp_i(w_head3_g_t_3_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_3_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_3_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_3_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_4_u_kst0 (
        .clk(clk),
        .gf_i(w_head3_e2_g_t_4_u_stk_gf_o[0]),
        .gf_o(w_head3_g_t_4_u_kst0_gf_o),
        .kp_i(w_head3_e2_g_t_4_u_stk_kp_o[31:0]),
        .kp_o(w_head3_g_t_4_u_kst0_kp_o),
        .kpv_i(w_head3_e2_g_t_4_u_stk_kpv_o[0]),
        .kpv_o(w_head3_g_t_4_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_4_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_4_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_4_u_kst1_gf_o),
        .kp_i(w_head3_g_t_4_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_4_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_4_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_4_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_5_u_kst0 (
        .clk(clk),
        .gf_i(w_head3_e2_g_t_5_u_stk_gf_o[0]),
        .gf_o(w_head3_g_t_5_u_kst0_gf_o),
        .kp_i(w_head3_e2_g_t_5_u_stk_kp_o[31:0]),
        .kp_o(w_head3_g_t_5_u_kst0_kp_o),
        .kpv_i(w_head3_e2_g_t_5_u_stk_kpv_o[0]),
        .kpv_o(w_head3_g_t_5_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_5_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_5_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_5_u_kst1_gf_o),
        .kp_i(w_head3_g_t_5_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_5_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_5_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_5_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_6_u_kst0 (
        .clk(clk),
        .gf_i(kp_e3_0_i[33]),
        .gf_o(w_head3_g_t_6_u_kst0_gf_o),
        .kp_i(kp_e3_0_i[31:0]),
        .kp_o(w_head3_g_t_6_u_kst0_kp_o),
        .kpv_i(kp_e3_0_i[32]),
        .kpv_o(w_head3_g_t_6_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_6_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_6_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_6_u_kst1_gf_o),
        .kp_i(w_head3_g_t_6_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_6_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_6_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_6_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_7_u_kst0 (
        .clk(clk),
        .gf_i(kp_e3_1_i[33]),
        .gf_o(w_head3_g_t_7_u_kst0_gf_o),
        .kp_i(kp_e3_1_i[31:0]),
        .kp_o(w_head3_g_t_7_u_kst0_kp_o),
        .kpv_i(kp_e3_1_i[32]),
        .kpv_o(w_head3_g_t_7_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_7_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_7_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_7_u_kst1_gf_o),
        .kp_i(w_head3_g_t_7_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_7_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_7_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_7_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_8_u_kst0 (
        .clk(clk),
        .gf_i(w_head3_e4_g_t_12_u_stk_gf_o[0]),
        .gf_o(w_head3_g_t_8_u_kst0_gf_o),
        .kp_i(w_head3_e4_g_t_12_u_stk_kp_o[31:0]),
        .kp_o(w_head3_g_t_8_u_kst0_kp_o),
        .kpv_i(w_head3_e4_g_t_12_u_stk_kpv_o[0]),
        .kpv_o(w_head3_g_t_8_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_8_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_8_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_8_u_kst1_gf_o),
        .kp_i(w_head3_g_t_8_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_8_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_8_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_8_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_9_u_kst0 (
        .clk(clk),
        .gf_i(w_head3_e4_g_t_13_u_stk_gf_o[0]),
        .gf_o(w_head3_g_t_9_u_kst0_gf_o),
        .kp_i(w_head3_e4_g_t_13_u_stk_kp_o[31:0]),
        .kp_o(w_head3_g_t_9_u_kst0_kp_o),
        .kpv_i(w_head3_e4_g_t_13_u_stk_kpv_o[0]),
        .kpv_o(w_head3_g_t_9_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_9_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_9_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_9_u_kst1_gf_o),
        .kp_i(w_head3_g_t_9_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_9_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_9_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_9_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_10_u_kst0 (
        .clk(clk),
        .gf_i(kp_e5_0_i[33]),
        .gf_o(w_head3_g_t_10_u_kst0_gf_o),
        .kp_i(kp_e5_0_i[31:0]),
        .kp_o(w_head3_g_t_10_u_kst0_kp_o),
        .kpv_i(kp_e5_0_i[32]),
        .kpv_o(w_head3_g_t_10_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_10_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_10_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_10_u_kst1_gf_o),
        .kp_i(w_head3_g_t_10_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_10_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_10_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_10_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_11_u_kst0 (
        .clk(clk),
        .gf_i(kp_e5_1_i[33]),
        .gf_o(w_head3_g_t_11_u_kst0_gf_o),
        .kp_i(kp_e5_1_i[31:0]),
        .kp_o(w_head3_g_t_11_u_kst0_kp_o),
        .kpv_i(kp_e5_1_i[32]),
        .kpv_o(w_head3_g_t_11_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_11_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_11_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_11_u_kst1_gf_o),
        .kp_i(w_head3_g_t_11_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_11_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_11_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_11_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_12_u_kst0 (
        .clk(clk),
        .gf_i(w_head3_e6_g_t_12_u_stk_gf_o[0]),
        .gf_o(w_head3_g_t_12_u_kst0_gf_o),
        .kp_i(w_head3_e6_g_t_12_u_stk_kp_o[31:0]),
        .kp_o(w_head3_g_t_12_u_kst0_kp_o),
        .kpv_i(w_head3_e6_g_t_12_u_stk_kpv_o[0]),
        .kpv_o(w_head3_g_t_12_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_12_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_12_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_12_u_kst1_gf_o),
        .kp_i(w_head3_g_t_12_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_12_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_12_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_12_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_13_u_kst0 (
        .clk(clk),
        .gf_i(w_head3_e6_g_t_13_u_stk_gf_o[0]),
        .gf_o(w_head3_g_t_13_u_kst0_gf_o),
        .kp_i(w_head3_e6_g_t_13_u_stk_kp_o[31:0]),
        .kp_o(w_head3_g_t_13_u_kst0_kp_o),
        .kpv_i(w_head3_e6_g_t_13_u_stk_kpv_o[0]),
        .kpv_o(w_head3_g_t_13_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_13_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_13_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_13_u_kst1_gf_o),
        .kp_i(w_head3_g_t_13_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_13_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_13_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_13_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_14_u_kst0 (
        .clk(clk),
        .gf_i(kp_e7_0_i[33]),
        .gf_o(w_head3_g_t_14_u_kst0_gf_o),
        .kp_i(kp_e7_0_i[31:0]),
        .kp_o(w_head3_g_t_14_u_kst0_kp_o),
        .kpv_i(kp_e7_0_i[32]),
        .kpv_o(w_head3_g_t_14_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_14_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_14_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_14_u_kst1_gf_o),
        .kp_i(w_head3_g_t_14_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_14_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_14_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_14_u_kst1_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_15_u_kst0 (
        .clk(clk),
        .gf_i(kp_e7_1_i[33]),
        .gf_o(w_head3_g_t_15_u_kst0_gf_o),
        .kp_i(kp_e7_1_i[31:0]),
        .kp_o(w_head3_g_t_15_u_kst0_kp_o),
        .kpv_i(kp_e7_1_i[32]),
        .kpv_o(w_head3_g_t_15_u_kst0_kpv_o));
    ot_qkh_head_kst_native #(.D(1)) u_head3_g_t_15_u_kst1 (
        .clk(clk),
        .gf_i(w_head3_g_t_15_u_kst0_gf_o[0]),
        .gf_o(w_head3_g_t_15_u_kst1_gf_o),
        .kp_i(w_head3_g_t_15_u_kst0_kp_o[31:0]),
        .kp_o(w_head3_g_t_15_u_kst1_kp_o),
        .kpv_i(w_head3_g_t_15_u_kst0_kpv_o[0]),
        .kpv_o(w_head3_g_t_15_u_kst1_kpv_o));
    ot_dp_dly #(.W(4), .D(1)) u_pc_lp_head3_u_score_pack_fault_0 (
        .clk(clk),
        .d({w_head3_e6_g_front_3_u_front_pack_fault[0], w_head3_e4_g_front_3_u_front_pack_fault[0], w_head3_e2_g_front_1_u_front_pack_fault[0], w_head3_e0_g_front_0_u_front_pack_fault[0]}),
        .q(lp_head3_u_score_pack_fault_0));
    ot_qkh_head_score4_native #(.MUT(0)) u_head3_u_score (
        .clk(clk),
        .gf_i(w_head3_e0_u_kt_g_f[0]),
        .gf_o(w_head3_u_score_gf_o),
        .kt_rst_n(w_head3_u_score_kt_rst_n),
        .pack_fault(lp_head3_u_score_pack_fault_0[3:0]),
        .rst_n(rs_ri_head2_u_score_rst_n_r17[0]),
        .sc_i(w_head3_e0_u_kt_sc_d[31:0]),
        .sc_o(w_head3_u_score_sc_o),
        .sf_i(w_head3_e0_u_kt_sc_f[0]),
        .sf_o(w_head3_u_score_sf_o));
    qkh_head_gather_stage  u_hst3_g (
        .ck(clk),
        .e_a(g_bc_e),
        .e_b(w_hst3_g_e_b),
        .ti_a(g_bc_t),
        .ti_b(w_hst3_g_ti_b));
    qkh_head_gather_stage #(.MUT(0)) u_head2_u_ftg (
        .ck(clk),
        .e_a(w_hst3_g_e_b[15:0]),
        .e_b(w_head2_u_ftg_e_b),
        .ti_a(w_hst3_g_ti_b[1558:0]),
        .ti_b(w_head2_u_ftg_ti_b));
    qkh_head_gather_stage  u_hst3_t2 (
        .ck(clk),
        .e_a(w_head2_u_ftg_e_b[15:0]),
        .e_b(w_hst3_t2_e_b),
        .ti_a(w_head2_u_ftg_ti_b[1558:0]),
        .ti_b(w_hst3_t2_ti_b));
    qkh_head_sstage  u_hst3_s1 (
        .ck(clk),
        .s_a({w_head3_u_score_gf_o[0], w_head3_u_score_sf_o[0], w_head3_u_score_sc_o[31:0]}),
        .s_b(w_hst3_s1_s_b));
    qkh_head_sstage  u_head2_u_fts (
        .ck(clk),
        .s_a(w_hst3_s1_s_b[33:0]),
        .s_b(w_head2_u_fts_s_b));
    ot_dp_rtail #(.D(3)) u_rs_ri_head2_u_score_rst_n_r11 (
        .clk(clk),
        .a(1'b1),
        .d(rel_i),
        .q(rs_ri_head2_u_score_rst_n_r11[0]));
    ot_dp_rtail #(.D(3)) u_rs_ri_head2_u_score_rst_n_r13 (
        .clk(clk),
        .a(1'b1),
        .d(rel_i),
        .q(rs_ri_head2_u_score_rst_n_r13[0]));
    ot_dp_rtail #(.D(3)) u_rs_ri_head2_u_score_rst_n_r15 (
        .clk(clk),
        .a(1'b1),
        .d(rel_i),
        .q(rs_ri_head2_u_score_rst_n_r15[0]));
    ot_dp_rtail #(.D(3)) u_rs_ri_head2_u_score_rst_n_r17 (
        .clk(clk),
        .a(1'b1),
        .d(rel_i),
        .q(rs_ri_head2_u_score_rst_n_r17[0]));
    ot_dp_rtail #(.D(3)) u_rs_ri_head2_u_score_rst_n_r9 (
        .clk(clk),
        .a(1'b1),
        .d(rel_i),
        .q(rs_ri_head2_u_score_rst_n_r9[0]));
    assign fk_e1_0_o = w_head3_e0_g_front_0_u_front_f_t2;
    assign fk_e1_1_o = w_head3_e0_g_front_0_u_front_f_t3;
    assign fk_e3_0_o = w_head3_e2_g_front_1_u_front_f_t2;
    assign fk_e3_1_o = w_head3_e2_g_front_1_u_front_f_t3;
    assign fk_e5_0_o = w_head3_e4_g_front_3_u_front_f_t2;
    assign fk_e5_1_o = w_head3_e4_g_front_3_u_front_f_t3;
    assign fk_e7_0_o = w_head3_e6_g_front_3_u_front_f_t2;
    assign fk_e7_1_o = w_head3_e6_g_front_3_u_front_f_t3;
    assign g_res = w_head2_u_fts_s_b;
endmodule
