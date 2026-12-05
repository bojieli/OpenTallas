foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/$::env(DB).odb
read_sdc /work/constraint.sdc
if {$::env(C) eq "ff"} {source /work/vclk_ff.sdc}
set_clock_uncertainty 60 -setup [all_clocks]
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
estimate_parasitics -global_routing
set f [open /work/slow-$::env(DB).tsv w]
foreach pe [find_timing_paths -path_delay max -slack_max -25 -group_path_count 500 -endpoint_path_count 1 -sort_by_slack] {
 set ep [get_full_name [$pe pin]]
 foreach pt [get_property $pe points] {
  set pin [get_property $pt pin]
  set it [sta::sta_to_db_pin $pin]
  if {$it eq "NULL" || [catch {set i [$it getInst]}]} continue
  puts $f [join [list $ep [get_full_name $pin] [get_property $pt arrival] [[$i getMaster] getName] [$i getLocation] [[$it getNet] getName]] "\t"]
 }
}
close $f
