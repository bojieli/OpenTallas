read_db $::env(FINAL_DB)
set_routing_layers -signal M2-M7 -clock M4-M7
set box [[ord::get_db_block] getDieArea]
drt::check_drc -box [list [$box xMin] [$box yMin] [$box xMax] [$box yMax]] -output_file /work/fresh.rpt -marker_name KV_EA_FINAL
set f [open /work/fresh.rpt r]
set counts {}
while {[gets $f line] >= 0} {
    if {[regexp {^violation type: (.*)$} $line -> rule]} {dict incr counts $rule}
}
close $f
puts "Full-die drt::check_drc markers by rule: $counts"
