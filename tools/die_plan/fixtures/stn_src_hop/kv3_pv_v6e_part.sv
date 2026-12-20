module kv3_pv_v6e_part (input clk, input rst_n);
    wire [255:0] i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_q;
    wire [286:0] i_vport_E_N_vo_d2_q;
    wire [286:0] i_vport_W_N_vo_d2_q;
    ot_dp_st #(.W(256)) u_bin_i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data (.clk(clk), .rst_n(rst_n), .d(cland_i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data[255:0]), .ea(cland_i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data[256]), .q(i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_q), .eq(i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_eq));
    ot_dp_st #(.W(287)) u_bin_i_vport_E_N_vo_d2 (.clk(clk), .rst_n(rst_n), .d(cland_i_vport_E_N_vo_d2[286:0]), .ea(cland_i_vport_E_N_vo_d2[287]), .q(i_vport_E_N_vo_d2_q), .eq(i_vport_E_N_vo_d2_eq));
    ot_dp_st #(.W(287)) u_bin_i_vport_W_N_vo_d2 (.clk(clk), .rst_n(rst_n), .d(cland_i_vport_W_N_vo_d2[286:0]), .ea(cland_i_vport_W_N_vo_d2[287]), .q(i_vport_W_N_vo_d2_q), .eq(i_vport_W_N_vo_d2_eq));
    ot_dp_st #(.W(768)) u_ist_o_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_p_2_0 (.clk(clk), .rst_n(rst_n), .d({i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_q[127:0], i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_q[255:128], i_vport_E_N_vo_d2_q[127:0], i_vport_E_N_vo_d2_q[255:128], i_vport_W_N_vo_d2_q[158:31], i_vport_W_N_vo_d2_q[286:159]}), .ea(rst_n), .q(o_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_p_2_is0_q), .eq(o_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_p_2_is0_eq));  // kit_istations: FIRM plan station
endmodule
