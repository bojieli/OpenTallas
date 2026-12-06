read_db /work/eco4.odb
set b [ord::get_db_block]
set tracked {}
foreach i [$b getInsts] {
 if {[string match sinklat_* [$i getName]]} {dict set tracked [$i getName] [$i getLocation]}
}
detailed_placement -incremental -use_diamond_legalizer -max_displacement {100 100}
foreach n [dict keys $tracked] {puts "ECO_MOVE $n [dict get $tracked $n] [[$b findInst $n] getLocation]"}
write_db /out/placed.odb
check_placement -verbose
puts PLACEMENT_PASS
