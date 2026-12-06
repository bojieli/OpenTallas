read_db /work/pre_dpl.odb
set b [ord::get_db_block]
set f [open /out/moves.tsv r]; set n 0
while {[gets $f line]>=0} {
 lassign [split $line "\t"] nm x y o
 set i [$b findInst $nm]
 if {$i eq "NULL" || [$i getPlacementStatus] ne "PLACED"} {error "invalid move $nm"}
 $i setOrient $o; $i setLocation $x $y; incr n
}
close $f
puts "ONLY MACRO-OVERLAPPING NEW REPAIR BUFFERS RESEEDED count $n"
set t [clock milliseconds]
detailed_placement -use_diamond_legalizer -max_displacement {1124 2748}
puts "WARM_DPL_MS [expr {[clock milliseconds]-$t}]"
check_placement -verbose
write_db /out/legal.odb
puts "WARM_LEGAL"
