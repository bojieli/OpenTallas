namespace eval ::g3_reset_data {}
proc ::g3_reset_data::run {} {
set b [ord::get_db_block]; set db [ord::get_db]; set u [$b getDbUnitsPerMicron]
proc ::g3_reset_data::center {pin} {
 set box [$pin getBBox]
 return [list [expr {([$box xMin]+[$box xMax])/2}] [expr {([$box yMin]+[$box yMax])/2}]]
}
set added {}; set trace [open /work/reset_copy_data_legs.tsv w]; set n 0
set target [$db findMaster BUFx12f_ASAP7_75t_SL]
if {$target eq "NULL"} {error "No target buffer master"}
foreach i [$b getInsts] {
 if {![string match *__rtap_clk* [$i getName]] || ![string match DFF* [[$i getMaster] getName]]} continue
 set p [$i findITerm D]
 if {$p eq "NULL" || [$p getNet] eq "NULL"} continue
 set net [$p getNet]
 if {[$net getSigType] ne "SIGNAL"} continue
 set drivers {}; foreach t [$net getITerms] {if {[[$t getMTerm] getIoType] eq "OUTPUT"} {lappend drivers $t}}
 if {[llength $drivers]!=1} continue
 lassign [center [lindex $drivers 0]] x0 y0; lassign [center $p] x1 y1
 set length [expr {double(abs($x1-$x0)+abs($y1-$y0))/$u}]
 if {$length<210} continue
 set count [expr {int(ceil($length/100.0))}]
 set wire $net
 for {set j 0} {$j<$count} {incr j} {
  set fraction [expr {($j+0.14)/$count}]
  set name g3_reset_data_${n}_$j
  set inst [odb::dbInst_create $b $target $name]
  set next [odb::dbNet_create $b ${name}_Y]
  $inst setLocation [expr {int($x0+$fraction*($x1-$x0))}] [expr {int($y0+$fraction*($y1-$y0))}]
  $inst setPlacementStatus PLACED
  [$inst findITerm A] connect $wire; [$inst findITerm Y] connect $next
  set wire $next; dict set added [$inst getId] 1
 }
 $p connect $wire
 puts $trace "[[[lindex $drivers 0] getInst] getName]\t[$i getName]\t$length\t$count"
 incr n
}
close $trace
puts "RESET_DATA_LONG_LEGS $n, BUFFERS [dict size $added]"
# The preceding native reset-tap hook creates movable cells that still need legalization.
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
check_placement
}
::g3_reset_data::run
