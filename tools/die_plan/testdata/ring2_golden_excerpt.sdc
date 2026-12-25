create_clock -name fclk_in_crec_rx_s1_i -period 833.0000 [get_ports fclk_in_crec_rx_s1_i]
create_clock -name fclk_in_crec_rx_s2_i -period 833.0000 [get_ports fclk_in_crec_rx_s2_i]
create_clock -name fclk_in_crec_tx_s1_i -period 833.0000 [get_ports fclk_in_crec_tx_s1_i]
create_clock -name fclk_in_crec_tx_s2_i -period 833.0000 [get_ports fclk_in_crec_tx_s2_i]
create_clock -name fclk_in_fltk_i -period 833.0000 [get_ports fclk_in_fltk_i]
create_clock -name fclk_in_fltv_i -period 833.0000 [get_ports fclk_in_fltv_i]
create_clock -name fclk_in_cland_dn_0 -period 833.0000 [get_ports fclk_in_cland_dn_0]
# source-synchronous ring inputs (COORD 10-29 21:11): timed against their forwarded write clock, not vclk (landing_contract.ring_input_sdc)
# OT_FWD_RING_MIN -85.0000
# OT_FWD_RING_INPUTS fclk_in_crec_rx_s1_i crec_rx_s1_i[*] cland_fstart_in_crec_rx_s1_i
set_input_delay -max 245.0000 -clock fclk_in_crec_rx_s1_i [get_ports {crec_rx_s1_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_crec_rx_s1_i [get_ports {crec_rx_s1_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_crec_rx_s1_i [get_ports {cland_fstart_in_crec_rx_s1_i}]
set_input_delay -min -85.0000 -clock fclk_in_crec_rx_s1_i [get_ports {cland_fstart_in_crec_rx_s1_i}]
# OT_FWD_RING_INPUTS fclk_in_crec_rx_s2_i crec_rx_s2_i[*] cland_fstart_in_crec_rx_s2_i
set_input_delay -max 245.0000 -clock fclk_in_crec_rx_s2_i [get_ports {crec_rx_s2_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_crec_rx_s2_i [get_ports {crec_rx_s2_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_crec_rx_s2_i [get_ports {cland_fstart_in_crec_rx_s2_i}]
set_input_delay -min -85.0000 -clock fclk_in_crec_rx_s2_i [get_ports {cland_fstart_in_crec_rx_s2_i}]
# OT_FWD_RING_INPUTS fclk_in_crec_tx_s1_i crec_tx_s1_i[*] cland_fstart_in_crec_tx_s1_i
set_input_delay -max 245.0000 -clock fclk_in_crec_tx_s1_i [get_ports {crec_tx_s1_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_crec_tx_s1_i [get_ports {crec_tx_s1_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_crec_tx_s1_i [get_ports {cland_fstart_in_crec_tx_s1_i}]
set_input_delay -min -85.0000 -clock fclk_in_crec_tx_s1_i [get_ports {cland_fstart_in_crec_tx_s1_i}]
# OT_FWD_RING_INPUTS fclk_in_crec_tx_s2_i crec_tx_s2_i[*] cland_fstart_in_crec_tx_s2_i
set_input_delay -max 245.0000 -clock fclk_in_crec_tx_s2_i [get_ports {crec_tx_s2_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_crec_tx_s2_i [get_ports {crec_tx_s2_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_crec_tx_s2_i [get_ports {cland_fstart_in_crec_tx_s2_i}]
set_input_delay -min -85.0000 -clock fclk_in_crec_tx_s2_i [get_ports {cland_fstart_in_crec_tx_s2_i}]
# OT_FWD_RING_INPUTS fclk_in_fltk_i fltk_i[*] cland_fstart_in_fltk_i
set_input_delay -max 245.0000 -clock fclk_in_fltk_i [get_ports {fltk_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_fltk_i [get_ports {fltk_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_fltk_i [get_ports {cland_fstart_in_fltk_i}]
set_input_delay -min -85.0000 -clock fclk_in_fltk_i [get_ports {cland_fstart_in_fltk_i}]
# OT_FWD_RING_INPUTS fclk_in_fltv_i fltv_i[*] cland_fstart_in_fltv_i
set_input_delay -max 245.0000 -clock fclk_in_fltv_i [get_ports {fltv_i[*]}]
set_input_delay -min -85.0000 -clock fclk_in_fltv_i [get_ports {fltv_i[*]}]
set_input_delay -max 166.6000 -clock fclk_in_fltv_i [get_ports {cland_fstart_in_fltv_i}]
set_input_delay -min -85.0000 -clock fclk_in_fltv_i [get_ports {cland_fstart_in_fltv_i}]
