read_db /seed/3_place.odb
set b [ord::get_db_block]; set scale [$b getDbUnitsPerMicron]
proc mid {p} {
 set bb [$p getBBox]; return [list [expr {([$bb xMin]+[$bb xMax])/2}] [expr {([$bb yMin]+[$bb yMax])/2}]]
}
proc dist {p q} {
 lassign $p x y; lassign $q a b; return [expr {abs($x-$a)+abs($y-$b)}]
}
proc walk {coords at} {
 set p [lindex $coords 0]
 foreach q [lrange $coords 1 end] {
  set d [dist $p $q]; if {$at<=$d && $d>0} {
   lassign $p x y; lassign $q a b; set f [expr {double($at)/$d}]
   return [list [expr {round($x+$f*($a-$x))}] [expr {round($y+$f*($b-$y))}]]
  }
  set at [expr {$at-$d}]; set p $q
 }
 return $p
}
set blocks {}
foreach i [$b getInsts] {if {[[$i getMaster] isBlock]} {lappend blocks [$i getBBox]}}
proc avoid {p blocks scale} {
 lassign $p x y
 foreach bb $blocks {
  set l [expr {[$bb xMin]-2*$scale}]; set r [expr {[$bb xMax]+2*$scale}]
  set a [expr {[$bb yMin]-2*$scale}]; set z [expr {[$bb yMax]+2*$scale}]
  if {$x<=$l||$x>=$r||$y<=$a||$y>=$z} continue
  set margins [list [expr {$x-$l}] [expr {$r-$x}] [expr {$y-$a}] [expr {$z-$y}]]
  set idx [lsearch -exact $margins [tcl::mathfunc::min {*}$margins]]
  switch $idx {0 {set x $l} 1 {set x $r} 2 {set y $a} 3 {set y $z}}
 }
 return [list $x $y]
}
set trace [open /out/chains.tsv w]; set change {}; set count 0
foreach inst [$b getInsts] {
 if {![regexp {^u_bound\.u_kvpc[0-3](_f)?$} [$inst getName]]} continue
 foreach cap [$inst getITerms] {
  set pin [[$cap getMTerm] getName]
  if {![regexp {^pc__pi\[} $pin]} continue
  set term $cap; set chain {}; set anchor {}; set seen {}
  while {[llength $chain]<80} {
   set n [$term getNet]; if {$n eq "NULL"} break
   set drivers {}; set loads 0
   foreach t [$n getITerms] {
    if {[[$t getMTerm] getIoType] eq "OUTPUT"} {lappend drivers $t} else {incr loads}
   }
   if {[llength $drivers]!=1} break
   set d [lindex $drivers 0]; set i [$d getInst]; set anchor [mid $d]
   if {$loads!=1 || [llength [$n getBTerms]] || [$i getPlacementStatus] ne "PLACED"} break
   set a [$i findITerm A]
   if {![regexp {^(INV|BUF)} [[$i getMaster] getName]] || $a eq "NULL"} break
   if {[dict exists $seen [$i getId]]} {error "combinational loop"}
   dict set seen [$i getId] 1; lappend chain $i; set term $a
  }
  if {[llength $chain]<3 || $anchor eq {} || [llength $chain]==80} continue
  set chain [lreverse $chain]; set pts [list $anchor]
  foreach i $chain {lappend pts [mid $i]}; lappend pts [mid $cap]
  set sum 0; set worst 0; set p [lindex $pts 0]
  foreach q [lrange $pts 1 end] {set ds [dist $p $q]; incr sum $ds; set worst [expr {max($worst,$ds)}]; set p $q}
  set n [llength $chain]; set avg [expr {double($sum)/($n+1)}]
  if {$worst<120*$scale || $worst<1.65*$avg} continue
  set idx 0
  foreach i $chain {
   if {[dict exists $change [$i getId]]} {error "overlapping cones [$i getName]"}
   incr idx; lassign [avoid [walk $pts [expr {$avg*$idx}]] $blocks $scale] x y
   $i setLocation $x $y; dict set change [$i getId] 1
  }
  incr count
  puts $trace "[$inst getName]\t$pin\t$n\t[expr {$sum/double($scale)}]\t[expr {$worst/double($scale)}]"
 }
}
close $trace
puts "PHY_REPACE chains $count moved [dict size $change]"
if {!$count} {error "no uneven PHY routes found"}
set frozen {}
foreach i [$b getInsts] {if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $change [$i getId]]} {$i setPlacementStatus FIRM; lappend frozen $i}}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach i $frozen {$i setPlacementStatus PLACED}
check_placement
write_db /out/3_place.odb
