set corner ff
set odb_file /eco/winning.odb
source /eco/common.tcl
estimate_parasitics -global_routing
ot_rc_signal_table
set names {}
set paths [find_timing_paths -path_delay min -from [all_registers -clock_pins] -to [all_registers -data_pins] -group_path_count 1200 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack]
foreach pe $paths {
 foreach pt [get_property $pe points] {
  set pin [get_property $pt pin]; set net [$pin net]
  if {$net ne "" && $net ne "NULL"} {dict set names [get_full_name $net] 1}
 }
}
set f [open /eco/protected_ff.txt w]; puts $f [join [lsort [dict keys $names]] \n]; close $f
puts "DETOUR_PROTECTED [llength $paths] FF near-worst paths [dict size $names] nets"
