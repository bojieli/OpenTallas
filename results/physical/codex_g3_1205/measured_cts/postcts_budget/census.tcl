set corner $::env(OT_CORNER)
set output [open /trial/paths_$corner.tsv w]
if {$corner eq "FF"} {
 set paths [find_timing_paths -path_delay min -slack_max 0 -group_path_count 100000 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack]
} else {
 set selected {}; set fh [open /trial/paths_FF.tsv]
 while {[gets $fh line]>=0} {set name [lindex [split $line "\t"] 1]; dict set selected $name 1}
 close $fh
 set targets {}
 foreach pin [all_registers -data_pins] {if {[dict exists $selected [get_full_name $pin]]} {lappend targets $pin}}
 foreach pin [all_outputs] {if {[dict exists $selected [get_full_name $pin]]} {lappend targets $pin}}
 if {![llength $targets]} {error "no corresponding setup endpoints"}
 set paths [find_timing_paths -to $targets -path_delay max -group_path_count 100000 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack]
}
foreach path $paths {
 puts $output "[get_full_name [get_property $path startpoint]]\t[get_full_name [get_property $path endpoint]]\t[get_property $path slack]"
}
close $output
puts "CENSUS $corner [llength $paths] WNS_setup [sta::worst_slack -max] WNS_hold [sta::worst_slack -min]"
