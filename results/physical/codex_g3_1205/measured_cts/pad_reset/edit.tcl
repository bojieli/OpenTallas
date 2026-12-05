read_db /seed/padded.odb
set b [ord::get_db_block]; set db [ord::get_db]; set new {}
set master [$db findMaster BUFx12f_ASAP7_75t_SL]
if {$master eq "NULL"} {error "missing SL buffer"}
foreach bt [$b getBTerms] {
 set name [string map {\\ {}} [$bt getName]]
 if {![regexp {^ri_kvpc[0-3](_f)?_rst_n\[0\]$} $name]} continue
 if {[$bt getIoType] ne "INPUT"} {error "reset interface mismatch $name"}
 set net [$bt getNet]; set pins [$net getITerms]
 if {[llength [$net getBTerms]]!=1} {error "multiply exported port $name"}
 if {[llength $pins]<2} continue
 foreach pin $pins {if {[[$pin getMTerm] getIoType] ne "INPUT"} {error "unexpected driver on $name"}}
 set bp [lindex [$bt getBPins] 0]; set shape [lindex [$bp getBoxes] 0]
 set x [expr {([$shape xMin]+[$shape xMax])/2}]
 set y [expr {([$shape yMin]+[$shape yMax])/2}]
 set stem [regsub -all {[^a-zA-Z0-9_]} $name _]
 set drv [odb::dbInst_create $b $master codex_reset_source_$stem]
 set branch [odb::dbNet_create $b codex_reset_trunk_$stem]
 foreach pin $pins {$pin connect $branch}
 [$drv findITerm A] connect $net
 [$drv findITerm Y] connect $branch
 $drv setLocation $x $y; $drv setPlacementStatus PLACED
 dict set new [$drv getId] 1
 if {[llength [$net getITerms]]!=1 || [llength [$branch getITerms]]!=[llength $pins]+1} {error "load count mismatch"}
 puts "RESET_SOURCE $name input_loads [llength $pins] -> 1 location_dbu $x $y"
}
if {![dict size $new]} {error "No reset ports with multiple direct loads"}
set frozen {}
foreach i [$b getInsts] {if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $new [$i getId]]} {$i setPlacementStatus FIRM; lappend frozen $i}}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach i $frozen {$i setPlacementStatus PLACED}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all g3_reset_source
ot_pg_require_bound g3_reset_source



set b [ord::get_db_block]; set db [ord::get_db]; set u [$b getDbUnitsPerMicron]
proc center {pin} {
 set box [$pin getBBox]
 return [list [expr {([$box xMin]+[$box xMax])/2}] [expr {([$box yMin]+[$box yMax])/2}]]
}
set added {}; set trace [open /trial/legs.tsv w]; set n 0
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
  set name g3_post_reset_extra_${n}_$j
  set inst [odb::dbInst_create $b $target $name]
  set next [odb::dbNet_create $b ${name}_Y]
  $inst setLocation [expr {int($x0+$fraction*($x1-$x0))}] [expr {int($y0+$fraction*($y1-$y0))}]
  $inst setPlacementStatus PLACED
  [$inst findITerm A] connect $wire; [$inst findITerm Y] connect $next
  set wire $next; dict set added [$inst getId] 1
 }
 $p connect $wire
 puts $trace "[[$drivers getInst] getName]\t[$i getName]\t$length\t$count"
 incr n
}
close $trace
puts "RESET_DATA_LONG_LEGS $n, BUFFERS [dict size $added]"
set frozen {}
foreach i [$b getInsts] {if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $added [$i getId]]} {$i setPlacementStatus FIRM; lappend frozen $i}}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach i $frozen {$i setPlacementStatus PLACED}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all g3_post_reset_extra
ot_pg_require_bound g3_post_reset_extra
write_db /trial/edited.odb
