module stub_qfd_dv_s6_stm #(parameter integer HARD = 1, parameter integer MUT = 0, parameter integer TSLICE = 0) (
    input  wire           ck,
    input  wire           rst_n,
    input  wire [3:0]     sid,
    input  wire [30:0]    stm_cfg,
    input  wire [1087:0]  sw_i,
    input  wire [1087:0]  se_i,
    output wire [1087:0]  so_e,
    output wire [1087:0]  so_w,
    input  wire [7:0]     vm_we,
    input  wire [8*24-1:0] vm_waddr,
    input  wire [8*32-1:0] vm_wdata,
    input  wire [8:0]     treq_i,
    output wire           tw_we,
    output wire [1:0]     tw_kind,
    output wire [23:0]    tw_addr,
    output wire [1023:0]  tw_data,
    output wire           xt_v,
    output wire [23:0]    xt_a,
    output wire [1023:0]  xt_d,
    output wire           xt_bad,
    output wire           stm_fault,
    output wire           tld_fault
);
  assign so_e='0;
  assign so_w='0;
  assign tw_we='0;
  assign tw_kind='0;
  assign tw_addr='0;
  assign tw_data='0;
  assign xt_v='0;
  assign xt_a='0;
  assign xt_d='0;
  assign xt_bad='0;
  assign stm_fault='0;
  assign tld_fault='0;
endmodule

module stub_ot_hdc_sfu_exp_t #(
    parameter integer LA = 4,
    parameter integer LM = 5
) (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        v,
    input  wire [31:0] x,
    output wire  [31:0] y,
    output wire         vo,
    output wire         fault
);
  assign y='0;
  assign vo='0;
  assign fault='0;
endmodule

module stub_ot_hdc_sfu_rcp_t #(
    parameter integer LA = 4,
    parameter integer LM = 5
) (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        v,
    input  wire [31:0] x,
    output wire  [31:0] y,
    output wire         vo,
    output wire         fault
);
  assign y='0;
  assign vo='0;
  assign fault='0;
endmodule

module stub_ot_hdc_sfu_rsq_t #(
    parameter integer LA = 4,
    parameter integer LM = 5
) (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        v,
    input  wire [31:0] x,
    output wire  [31:0] y,
    output wire         vo,
    output wire         fault
);
  assign y='0;
  assign vo='0;
  assign fault='0;
endmodule

module stub_qfd_dv_s5_sc2_leaf #(parameter integer HARD_PINREG =
`ifdef OT_QC_HARD_PINREG
    `OT_QC_HARD_PINREG
`else
    0
`endif
) (
    input  wire            ck,
    input  wire            rst_n,
    input  wire [100:0]    sc_cfg,
    input  wire [47:0]     dn_i,
    output wire [47:0]     dn_o,
    input  wire [47:0]     up_i,
    output wire [47:0]     up_o,
    input  wire            red_we,
    input  wire [23:0]     red_addr,
    input  wire [31:0]     red_data,
    input  wire [7:0]      vm_we,
    input  wire [1:0]      vm_win0,
    input  wire [31:0]     vm_wdata0,
    input  wire            am_v,
    input  wire [23:0]     am_idx,
    input  wire [31:0]     am_val,
    input  wire [1:0]      am_u,
    output wire            w1_we,
    output wire [23:0]     w1_addr,
    output wire [31:0]     w1_data,
    output wire            tok_v,
    output wire [23:0]     tok_idx,
    output wire            tok_own,
    output wire [31:0]     tok_val,
    output wire [1:0]      tok_user,
    output wire            busy,
    output wire            fault
);
  assign dn_o='0;
  assign up_o='0;
  assign w1_we='0;
  assign w1_addr='0;
  assign w1_data='0;
  assign tok_v='0;
  assign tok_idx='0;
  assign tok_own='0;
  assign tok_val='0;
  assign tok_user='0;
  assign busy='0;
  assign fault='0;
endmodule

module stub_qfd_dv_s5_xhead3 #(parameter integer HEAD_MUT = 0, parameter integer N_PAD = 0, parameter integer S_PAD = 0, parameter integer SPLIT_STICKY_FAULT =
`ifdef OT_QC_XH_SPLIT_FAULT
 1
`else
 0
`endif
) (
    input  wire           ck,
    input  wire           rst_n,
    input  wire [5:0]     cid,
    input  wire           fault_i,
    input  wire [1566:0]  a_d,
    output wire [515:0]   n_d,
    output wire [515:0]   s_d,
    output wire [1:0]     lw_v, lw_ep, lc_v, lc_ep,
    output wire [11:0]    lw_off,
    output wire [127:0]   lw_m,
    output wire [2047:0]  lw_d,
    output wire [143:0]   lw_ctl,
    output wire [7:0]     lr_v, lr_t, lr_ep,
    output wire [223:0]   lr_p,
    input  wire [511:0]   lq,
    input  wire [7:0]     lq_v,
    input  wire [7:0]     lq_bad,
    output wire           l_rst_n,
    output wire           fault
);
  assign n_d='0;
  assign s_d='0;
  assign lw_v='0;
  assign lw_ep='0;
  assign lc_v='0;
  assign lc_ep='0;
  assign lw_off='0;
  assign lw_m='0;
  assign lw_d='0;
  assign lw_ctl='0;
  assign lr_v='0;
  assign lr_t='0;
  assign lr_ep='0;
  assign lr_p='0;
  assign l_rst_n='0;
  assign fault='0;
endmodule

module stub_qfd_dv_s8_station_tail1 #(
    parameter integer ADD_LAT   = 7,
    parameter integer SKEW      = 14,
    parameter integer SCALE_LAT = 7,       
    parameter integer MUT       = 0,
    parameter integer JB        = 8,
    parameter integer PIN_IN    = 1,       
    parameter integer BT_LAT    = PIN_IN,  
    
    
    
    
    parameter integer SKEW_S    = SKEW,
    parameter integer SKEW_N    = SKEW,
    parameter integer HI_PAD    = 0,
    parameter integer NB_IN_PAD = 0,
    parameter integer RD_PAD    = 0,
    parameter integer NB_PAD    = 0
) (
    input  wire          ck,
    input  wire          rst_n,
    input  wire          cfg_v_p,
    input  wire [1:0]    cfg_mode_p,
    input  wire          cfg_wsrc_p,
    input  wire [7:0]    cfg_nwords_p,
    input  wire [8:0]    cfg_sbase_p,
    input  wire [7:0]    cfg_kcm1_p,
    input  wire [63:0]   rs_s_lo_p, rs_s_hi_p, rs_n_lo_p, rs_n_hi_p,   
    input  wire [3:0]    rs_s_c_p, rs_n_c_p,                       
    input  wire [63:0]   nb_d_p,                                 
    input  wire [1:0]    nb_c_p,                                 
    output wire [63:0]   nb_od,
    output wire [1:0]    nb_oc,
    output wire           bt_re,
    output wire  [8:0]    bt_word,
    input  wire [31:0]   bt_q_p,                                 
    output wire           r_v,
    output wire  [7:0]    r_idx,
    output wire           r_last,
    output wire  [63:0]   r_d,
    input  wire [3:0]    flt_bank_i,                           
    input  wire [3:0]    flt_vld_i,
    output wire [3:0]    flt_bank_o,
    output wire [3:0]    flt_vld_o,
    output wire           fault
);
  assign nb_od='0;
  assign nb_oc='0;
  assign bt_re='0;
  assign bt_word='0;
  assign r_v='0;
  assign r_idx='0;
  assign r_last='0;
  assign r_d='0;
  assign flt_bank_o='0;
  assign flt_vld_o='0;
  assign fault='0;
endmodule

module stub_qfd_dv_s8_tap_bounded(ck,rst_n,sid,hr_q,xt_vcopies,xt_a,xt_d,xt_bad,lq_bad,hw,cid,tap_fault);
endmodule
