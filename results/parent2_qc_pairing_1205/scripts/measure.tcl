# internal (register to register) FF hold: top-level IO paths removed, every endpoint
set_false_path -from [all_inputs -no_clocks]
set_false_path -to [all_outputs]
puts "ST_REGS [llength [all_registers]]"
set p [lindex [find_timing_paths -path_delay min -group_path_count 1 -sort_by_slack] 0]
puts "ST_WNS [get_property $p slack] [get_full_name [get_property $p startpoint]] -> [get_full_name [get_property $p endpoint]]"
set n 0
foreach pe [find_timing_paths -path_delay min -slack_max 0 -group_path_count 100000 -endpoint_path_count 1 -sort_by_slack] { if {[get_property $pe slack] < 0} { incr n; if {$n <= 5} { puts "ST_VIOL [get_property $pe slack] [get_full_name [get_property $pe startpoint]] -> [get_full_name [get_property $pe endpoint]]" } } }
puts "ST_NVIOL $n"
report_checks -path_delay min -sort_by_slack -group_path_count 1 -format full_clock_expanded -digits 2
puts ST_COMPLETE
exit
