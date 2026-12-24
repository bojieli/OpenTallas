###############################################################################
# Created by write_sdc
###############################################################################
current_design dsdv_bksel_q
###############################################################################
# Timing Constraints
###############################################################################
create_clock -name clk -period 833.0000 [get_ports {ck}]
set_clock_uncertainty -setup 0.0000 clk
set_clock_uncertainty -hold 25.0000 clk
set_propagated_clock [get_clocks {clk}]
create_clock -name vclk -period 833.0000 
set_clock_uncertainty -setup 0.0000 vclk
set_clock_uncertainty -hold 25.0000 vclk
set_clock_latency -source 790.1000 [get_clocks {vclk}]
set_clock_uncertainty -rise_from [get_clocks {clk}] -rise_to [get_clocks {vclk}]  -hold 12.5000
set_clock_uncertainty -rise_from [get_clocks {clk}] -rise_to [get_clocks {vclk}]  -setup 0.0000
set_clock_uncertainty -rise_from [get_clocks {clk}] -fall_to [get_clocks {vclk}]  -hold 12.5000
set_clock_uncertainty -rise_from [get_clocks {clk}] -fall_to [get_clocks {vclk}]  -setup 0.0000
set_clock_uncertainty -fall_from [get_clocks {clk}] -rise_to [get_clocks {vclk}]  -hold 12.5000
set_clock_uncertainty -fall_from [get_clocks {clk}] -rise_to [get_clocks {vclk}]  -setup 0.0000
set_clock_uncertainty -fall_from [get_clocks {clk}] -fall_to [get_clocks {vclk}]  -hold 12.5000
set_clock_uncertainty -fall_from [get_clocks {clk}] -fall_to [get_clocks {vclk}]  -setup 0.0000
set_clock_uncertainty -rise_from [get_clocks {vclk}] -rise_to [get_clocks {clk}]  -hold 12.5000
set_clock_uncertainty -rise_from [get_clocks {vclk}] -rise_to [get_clocks {clk}]  -setup 0.0000
set_clock_uncertainty -rise_from [get_clocks {vclk}] -fall_to [get_clocks {clk}]  -hold 12.5000
set_clock_uncertainty -rise_from [get_clocks {vclk}] -fall_to [get_clocks {clk}]  -setup 0.0000
set_clock_uncertainty -fall_from [get_clocks {vclk}] -rise_to [get_clocks {clk}]  -hold 12.5000
set_clock_uncertainty -fall_from [get_clocks {vclk}] -rise_to [get_clocks {clk}]  -setup 0.0000
set_clock_uncertainty -fall_from [get_clocks {vclk}] -fall_to [get_clocks {clk}]  -hold 12.5000
set_clock_uncertainty -fall_from [get_clocks {vclk}] -fall_to [get_clocks {clk}]  -setup 0.0000
set_input_delay -40.0000 -clock [get_clocks {vclk}] -min -add_delay [get_ports {f_c[0]}]
set_input_delay 166.6000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {f_c[0]}]
set_input_delay -40.0000 -clock [get_clocks {vclk}] -min -add_delay [get_ports {f_c[1]}]
set_input_delay 166.6000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {f_c[1]}]
set_input_delay -40.0000 -clock [get_clocks {vclk}] -min -add_delay [get_ports {f_cr}]
set_input_delay 166.6000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {f_cr}]
set_input_delay -40.0000 -clock [get_clocks {vclk}] -min -add_delay [get_ports {lane[0]}]
set_input_delay 166.6000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {lane[0]}]
set_input_delay -40.0000 -clock [get_clocks {vclk}] -min -add_delay [get_ports {lane[1]}]
set_input_delay 166.6000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {lane[1]}]
set_input_delay -40.0000 -clock [get_clocks {vclk}] -min -add_delay [get_ports {rst}]
set_input_delay 166.6000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {rst}]
set_output_delay 0.0000 -clock [get_clocks {vclk}] -min -add_delay [get_ports {t_o[0]}]
set_output_delay 166.6000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {t_o[0]}]
set_output_delay 0.0000 -clock [get_clocks {vclk}] -min -add_delay [get_ports {t_o[1]}]
set_output_delay 166.6000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {t_o[1]}]
set_output_delay 0.0000 -clock [get_clocks {vclk}] -min -add_delay [get_ports {t_s[0]}]
set_output_delay 166.6000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {t_s[0]}]
set_output_delay 0.0000 -clock [get_clocks {vclk}] -min -add_delay [get_ports {t_s[1]}]
set_output_delay 166.6000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {t_s[1]}]
###############################################################################
# Environment
###############################################################################
set_load -pin_load 2.0000 [get_ports {t_o[1]}]
set_load -pin_load 2.0000 [get_ports {t_o[0]}]
set_load -pin_load 2.0000 [get_ports {t_s[1]}]
set_load -pin_load 2.0000 [get_ports {t_s[0]}]
set_driving_cell -lib_cell BUFx4_ASAP7_75t_R -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {f_cr}]
set_driving_cell -lib_cell BUFx4_ASAP7_75t_R -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {rst}]
set_driving_cell -lib_cell BUFx4_ASAP7_75t_R -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {f_c[1]}]
set_driving_cell -lib_cell BUFx4_ASAP7_75t_R -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {f_c[0]}]
set_driving_cell -lib_cell BUFx4_ASAP7_75t_R -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {lane[1]}]
set_driving_cell -lib_cell BUFx4_ASAP7_75t_R -pin {Y} -input_transition_rise 0.0000 -input_transition_fall 0.0000 [get_ports {lane[0]}]
###############################################################################
# Design Rules
###############################################################################
