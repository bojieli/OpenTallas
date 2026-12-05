create_clock -name clk -period 833 [get_ports clk]
create_clock -name fclk_t -period 833 [get_ports fclk_t]
create_clock -name fclk_e -period 833 [get_ports fclk_e]
create_clock -name vclk -period 833
set_clock_latency -source 250 [get_clocks vclk]
set_clock_uncertainty -setup 60 [all_clocks]
set_clock_uncertainty -hold 25 [all_clocks]
set_clock_uncertainty -from [get_clocks vclk] -to [get_clocks clk] -setup 30
set_clock_uncertainty -from [get_clocks clk] -to [get_clocks vclk] -setup 30
set_clock_uncertainty -from [get_clocks vclk] -to [get_clocks clk] -hold 12.5
set_clock_uncertainty -from [get_clocks clk] -to [get_clocks vclk] -hold 12.5
set ordinary [get_ports {cland_start ft6_reader_start_1 rr_t19 rr_t23 rr_t31 rr_t40 rr_t63 rr_t21 rst_n_t21 rst_n_t58}]
set_input_delay -max 166.6 -clock vclk $ordinary
set_input_delay -min -40 -clock vclk $ordinary
set_output_delay -max 166.6 -clock vclk [all_outputs]
set_output_delay -min 0 -clock vclk [all_outputs]
set_load 2 [all_outputs]
set_driving_cell -lib_cell BUFx4_ASAP7_75t_R -pin Y [all_inputs -no_clocks]
set_false_path -from [get_ports {strap_t[*] strap_e[*]}]
foreach f {fclk_e fclk_t} {
    set_max_delay -ignore_clock_latency 416.5 -from [get_clocks $f] -to [get_clocks clk]
    set_min_delay -ignore_clock_latency 0 -from [get_clocks $f] -to [get_clocks clk]
    set_max_delay -ignore_clock_latency 416.5 -from [get_clocks clk] -to [get_clocks $f]
    set_min_delay -ignore_clock_latency 0 -from [get_clocks clk] -to [get_clocks $f]
}
set_input_delay -max 166.6 -clock fclk_t [get_ports {i_ectl_tN_i[*] writer_t}]
set_input_delay -min -140.5 -clock fclk_t [get_ports {i_ectl_tN_i[*] writer_t}]
set_input_delay -max 166.6 -clock fclk_e [get_ports {i_ectl_eN_i[*] writer_e}]
set_input_delay -min -140.5 -clock fclk_e [get_ports {i_ectl_eN_i[*] writer_e}]
