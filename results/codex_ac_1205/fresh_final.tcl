read_db $::env(FINAL_DB)
set_routing_layers -signal M2-M7 -clock M4-M7
set area [[ord::get_db_block] getDieArea]
set box [list [$area xMin] [$area yMin] [$area xMax] [$area yMax]]
puts "AC_FRESH_DRC die_box_dbu=$box"
drt::check_drc -box $box -output_file /work/fresh_final.rpt -marker_name AC_FINAL_FULL_DIE
set f [open /work/fresh_final.rpt]
set markers 0
while {[gets $f line]>=0} {if {[regexp {^violation type:} $line]} {incr markers}}
close $f
puts "AC_FRESH_DRC markers=$markers"
