# what-if per cell class: apply a class of MOVES, re-estimate, report real STA, restore.  env PM_MOVES
set pm_blk [ord::get_db_block]; set pm_u [expr {double([$pm_blk getDbUnitsPerMicron])}]
proc pm_class {n} {
  if {[regexp {^hold_pad} $n]} { return holdpad }
  if {[regexp {^hold} $n]} { return hold }
  if {[regexp {^(place|wire|fanout|load_slew|rebuffer|split|max_)} $n]} { return repeater }
  return logic
}
set f [open $::env(PM_MOVES)]; set mv {}
while {[gets $f l] >= 0} { lassign [split $l "\t"] n x y; set i [$pm_blk findInst $n]; if {$i eq "NULL"} continue
  set b [$i getBBox]; set m [$i getMaster]
  dict lappend mv [pm_class $n] [list $i [expr {int($x*$pm_u-[$m getWidth]/2)}] [expr {int($y*$pm_u-[$m getHeight]/2)}] [$b xMin] [$b yMin]] }
close $f
dict for {c l} $mv {
  foreach e $l { lassign $e i x y x0 y0; $i setLocation $x $y }
  estimate_parasitics -placement
  pm_stats "class_$c n=[llength $l]"
  foreach e $l { lassign $e i x y x0 y0; $i setLocation $x0 $y0 }
}
estimate_parasitics -placement
pm_stats restored
