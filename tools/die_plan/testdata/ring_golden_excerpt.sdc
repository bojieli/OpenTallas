79
create_clock -name fclk_in_b_hw_ctl_hc3_i -period 833.0000 [get_ports fclk_in_b_hw_ctl_hc3_i]
create_clock -name fclk_in_x_ctl_i -period 833.0000 [get_ports fclk_in_x_ctl_i]
create_clock -name fclk_in_x_fw_ctl_p2_i -period 833.0000 [get_ports fclk_in_x_fw_ctl_p2_i]
create_clock -name fclk_in_x_fw_i -period 833.0000 [get_ports fclk_in_x_fw_i]
create_clock -name fclk_in_x_hc1_i -period 833.0000 [get_ports fclk_in_x_hc1_i]
create_clock -name fclk_in_x_st_a_i -period 833.0000 [get_ports fclk_in_x_st_a_i]
create_clock -name fclk_in_x_su_l0_ctl_i -period 833.0000 [get_ports fclk_in_x_su_l0_ctl_i]
create_clock -name fclk_in_cland_dn_0 -period 833.0000 [get_ports fclk_in_cland_dn_0]
# source-synchronous ring inputs (COORD 10-29 21:11): timed against their forwarded write clock, not vclk (landing_contract.ring_input_sdc)
# OT_FWD_RING_MIN -85.0000
# OT_FWD_RING_INPUTS fclk_in_b_hw_ctl_hc3_i b_hw_ctl_hc3_i[*] cland_fstart_in_b_hw_ctl_hc3_i
set_input_delay -max 245.0000 -clock fclk_in_b_hw_ctl_hc3_i [get_ports {b_hw_ctl_hc3_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_b_hw_ctl_hc3_i [get_ports {b_hw_ctl_hc3_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_b_hw_ctl_hc3_i [get_ports {cland_fstart_in_b_hw_ctl_hc3_i}]
set_input_delay -min -85.0000 -clock fclk_in_b_hw_ctl_hc3_i [get_ports {cland_fstart_in_b_hw_ctl_hc3_i}]
# OT_FWD_RING_INPUTS fclk_in_x_ctl_i x_ctl_i[*] cland_fstart_in_x_ctl_i
set_input_delay -max 166.6000 -clock fclk_in_x_ctl_i [get_ports {x_ctl_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_x_ctl_i [get_ports {x_ctl_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_x_ctl_i [get_ports {cland_fstart_in_x_ctl_i}]
set_input_delay -min -85.0000 -clock fclk_in_x_ctl_i [get_ports {cland_fstart_in_x_ctl_i}]
# OT_FWD_RING_INPUTS fclk_in_x_fw_ctl_p2_i x_fw_ctl_p2_i[*] cland_fstart_in_x_fw_ctl_p2_i
set_input_delay -max 245.0000 -clock fclk_in_x_fw_ctl_p2_i [get_ports {x_fw_ctl_p2_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_x_fw_ctl_p2_i [get_ports {x_fw_ctl_p2_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_x_fw_ctl_p2_i [get_ports {cland_fstart_in_x_fw_ctl_p2_i}]
set_input_delay -min -85.0000 -clock fclk_in_x_fw_ctl_p2_i [get_ports {cland_fstart_in_x_fw_ctl_p2_i}]
# OT_FWD_RING_INPUTS fclk_in_x_fw_i x_fw_i[*] cland_fstart_in_x_fw_i
set_input_delay -max 166.6000 -clock fclk_in_x_fw_i [get_ports {x_fw_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_x_fw_i [get_ports {x_fw_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_x_fw_i [get_ports {cland_fstart_in_x_fw_i}]
set_input_delay -min -85.0000 -clock fclk_in_x_fw_i [get_ports {cland_fstart_in_x_fw_i}]
# OT_FWD_RING_INPUTS fclk_in_x_hc1_i x_hc1_i[*] cland_fstart_in_x_hc1_i
set_input_delay -max 166.6000 -clock fclk_in_x_hc1_i [get_ports {x_hc1_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_x_hc1_i [get_ports {x_hc1_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_x_hc1_i [get_ports {cland_fstart_in_x_hc1_i}]
set_input_delay -min -85.0000 -clock fclk_in_x_hc1_i [get_ports {cland_fstart_in_x_hc1_i}]
# OT_FWD_RING_INPUTS fclk_in_x_st_a_i x_st_a_i[*] cland_fstart_in_x_st_a_i
set_input_delay -max 166.6000 -clock fclk_in_x_st_a_i [get_ports {x_st_a_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_x_st_a_i [get_ports {x_st_a_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_x_st_a_i [get_ports {cland_fstart_in_x_st_a_i}]
set_input_delay -min -85.0000 -clock fclk_in_x_st_a_i [get_ports {cland_fstart_in_x_st_a_i}]
# OT_FWD_RING_INPUTS fclk_in_x_su_l0_ctl_i x_su_l0_ctl_i[*] cland_fstart_in_x_su_l0_ctl_i
set_input_delay -max 245.0000 -clock fclk_in_x_su_l0_ctl_i [get_ports {x_su_l0_ctl_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_x_su_l0_ctl_i [get_ports {x_su_l0_ctl_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_x_su_l0_ctl_i [get_ports {cland_fstart_in_x_su_l0_ctl_i}]
set_input_delay -min -85.0000 -clock fclk_in_x_su_l0_ctl_i [get_ports {cland_fstart_in_x_su_l0_ctl_i}]
