source /work/fast_frame.tcl
set pins [all_registers -data_pins];set clks [all_registers -clock_pins]
set f [open /work/ff_direct.tsv w];set worst 1e20;set sum 0
set paths [find_timing_paths -path_delay min -from $clks -to $pins -group_path_count 40000 -endpoint_path_count 1 -slack_max 0 -unique_paths_to_endpoint]
foreach p $paths {set x [expr {[$p slack]*1e12}];set worst [expr {min($worst,$x)}];set sum [expr {$sum+$x}];puts $f "$x\t[get_full_name [get_property $p startpoint]]\t[get_full_name [$p pin]]"}
close $f
if {![llength $paths]} {set w [find_timing_paths -path_delay min -from $clks -to $pins -group_path_count 1 -endpoint_path_count 1 -sort_by_slack];set worst [expr {[[lindex $w 0] slack]*1e12}]}
puts "CL19_ROUTE_FF GRT internal WNS $worst TNS $sum endpoints [llength $paths]"
