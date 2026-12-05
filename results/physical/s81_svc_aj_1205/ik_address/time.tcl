foreach l [glob lib/*.lib] {read_liberty $l}
read_verilog $::env(FORM).v
link_design top
create_clock -name clk -period 833 [get_ports clk]
set_input_delay -clock clk 0 [get_ports {header base* page* column*}]
set_output_delay -clock clk 0 [get_ports addresses*]
report_units
report_worst_slack -max -digits 2
report_checks -from [all_registers -clock clk -output_pins] -to [all_registers -clock clk -data_pins] -path_delay max -format full -digits 2
exit
