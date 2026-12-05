set regs [all_registers]
puts "AO_REGS [llength $regs]"
proc measure {tag args} {
 global delay
 set path [lindex [find_timing_paths {*}$args -path_delay $delay -group_path_count 1 -sort_by_slack] 0]
 puts "AO_SLACK $tag [get_property $path slack] [get_full_name [get_property $path startpoint]] [get_full_name [get_property $path endpoint]]"
}
foreach lane {0 1 2 3} {
 set cell [get_cells u_bound.u_lane$lane]
 set pins [get_pins -of_objects $cell -filter {name =~ c_i*}]
 if {[llength $pins]!=760} {error "missing lane $lane pins"}
 measure DATA$lane -from $regs -through $pins -to $regs
}
measure INTERNAL -from $regs -to $regs
report_checks -from $regs -to $regs -path_delay $delay -sort_by_slack -group_path_count 4 -format full_clock_expanded -digits 4
puts AO_STA_COMPLETE
exit
