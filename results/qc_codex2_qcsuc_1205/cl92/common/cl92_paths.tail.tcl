puts "CL92 calibrated placement TT [sta::worst_slack -max] ps"
report_checks -path_delay max -format full_clock_expanded -fields {capacitance slew fanout input_pin net} -group_path_count 30 -endpoint_path_count 1 -slack_max -42 > /work/cts_paths.txt
puts "CL92 done"
