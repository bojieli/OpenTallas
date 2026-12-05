source /out/load.tcl
puts "CALIBRATED_PRE [sta::worst_slack -max]"
repair_timing -setup -setup_margin 0 -repair_tns 100
estimate_parasitics -placement
puts "OPT_WNS [sta::worst_slack -max]"
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
check_placement
estimate_parasitics -placement
puts "LEGAL WNS [sta::worst_slack -max]"
report_checks -path_delay max -group_path_count 12000 -unique_paths_to_endpoint -slack_max -38 -fields {slew cap fanout input_pins} -digits 3 > /out/fail.rpt
write_db /out/legal.odb
