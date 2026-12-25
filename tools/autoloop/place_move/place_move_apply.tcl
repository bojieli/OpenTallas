# place_move_apply.tcl: apply MOVES (name x y um), legalise, report.  env PM_MOVES.
set pm_blk [ord::get_db_block]; set pm_u [expr {double([$pm_blk getDbUnitsPerMicron])}]
set pm_n 0; set pm_s 0.0
set f [open $::env(PM_MOVES)]
while {[gets $f l] >= 0} {
  lassign [split $l "\t"] n x y
  set i [$pm_blk findInst $n]; if {$i eq "NULL"} continue
  if {[$i getPlacementStatus] ne "PLACED"} continue
  set m [$i getMaster]; set b [$i getBBox]
  set x0 [expr {([$b xMin]+[$b xMax])/2.0}]; set y0 [expr {([$b yMin]+[$b yMax])/2.0}]
  $i setLocation [expr {int($x*$pm_u - [$m getWidth]/2)}] [expr {int($y*$pm_u - [$m getHeight]/2)}]
  incr pm_n; set pm_s [expr {$pm_s + (abs($x*$pm_u-$x0)+abs($y*$pm_u-$y0))/$pm_u}]
}
close $f
detailed_placement
check_placement
puts "PM_APPLY moved $pm_n mean_um [format %.1f [expr {$pm_n ? $pm_s/$pm_n : 0}]]"
