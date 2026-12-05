// KV-GRID: the flat bind statements the west-strip exactness bench extracts (verbatim from kv3_hgi_part.sv, R5f bind)
  ot_dp_rrelay u_cland_raw_o_0 (.clk(clk), .d(rst_rl_331), .q(cland_raw_o_0));
  ot_dp_rrelay u_cland_raw_o_1 (.clk(clk), .d(cland_raw_o_0), .q(cland_raw_o_1));
  ot_dp_rrelay u_cland_raw_o_2 (.clk(clk), .d(cland_raw_o_1), .q(cland_raw_o_2));
 ot_dp_landing_origin_s #(.PADW(1)) u_cland_origin (
        .clk(clk), .rst_raw_n(cland_raw_o_2), .p_start(cland_tstart_in), .strap_efall(strap_ca_efall), .strap_pad(strap_ca_pad), .start(cland_start), .start_d(cland_start_d));
  ot_dp_landing_relay u_cland_reader_start_ft6_i_0 (.clk(clk), .rst_raw_n(rr_t10), .d(cland_start), .q(cland_reader_start_ft6_i_0));
  ot_dp_landing_relay u_cland_reader_start_ft6_i_1 (.clk(clk), .rst_raw_n(rr_t10), .d(cland_reader_start_ft6_i_0), .q(cland_reader_start_ft6_i_1));
  ot_dp_landing_relay u_cland_reader_start_ft6_i_2 (.clk(clk), .rst_raw_n(rr_t10), .d(cland_reader_start_ft6_i_1), .q(cland_reader_start_ft6_i_2));
  ot_dp_landing_relay u_cland_reader_start_ft6_i_3 (.clk(clk), .rst_raw_n(rr_t10), .d(cland_reader_start_ft6_i_2), .q(cland_reader_start_ft6_i_3));
  ot_dp_landing_relay_rep #(.N(35)) u_cland_reader_start_ft6_i_4 (.clk(clk), .rst_raw_n(rr_t10), .d(cland_reader_start_ft6_i_3), .q(cland_reader_start_ft6_i_4), .qx(cland_reader_start_ft6_i_4_x));
 ot_dp_clk_landing_cas #(.W(1057), .DEPTH(4), .CONTROL_STATUS_COPY(1), .STATUS_REG(1), .GUARD_REG(1), .WFALL(1), .WREG(1), .DSREP(8), .RSTREP(35)) u_cland_ft6_i (
        .fclk(fclk_in_ft6_i), .t_rst_n(cland_fstart_in_ft6_i), .clk(clk), .rst_n(cland_reader_start_ft6_i_4), .strap_k(strap_ca_k_ft6_i), .rst_xn(cland_reader_start_ft6_i_4_x), .d(ft6_i), .q(cland_ft6_i),
        .ready(landing_ready_ft6_i), .fault(landing_fault_ft6_i));
 ot_dp_rrelay u_cland_reset_rst_n_t15 (.clk(clk), .d(rst_rl_204), .q(cland_reset_rst_n_t15));
 ot_dp_landing_collect #(.N(1)) u_cland_collect_rst_n_t15 (
        .clk(clk), .rst_n(cland_reset_rst_n_t15), .ready_i({landing_ready_ft6_i}),
        .fault_i({landing_fault_ft6_i}), .ready_o(cland_r_rst_n_t15), .fault_o(cland_f_rst_n_t15));
 ot_dp_st #(.W(1056)) u_ft_ft6_o_0 (.clk(clk), .rst_n(rst_n), .d(cland_ft6_i[1055:0]), .ea(cland_ft6_i[1056]), .q(ft6_o_s0[1055:0]), .eq(ft6_o_s0[1056]));
