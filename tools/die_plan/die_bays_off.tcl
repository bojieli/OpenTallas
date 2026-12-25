# die_bays: at POST_DETAIL_ROUTE, remove the bays' routing obstructions so the exported database and abstract show the
# bays as free space (the die's bay maps and openings then use them).  Placement blockages stay.
# ORFS sources stage hooks inside a proc (source_env_var_if_exists): run at global level, which the procs below need
if {[info level] > 0} { uplevel #0 [list source [info script]]; return }
if {[file exists $::env(RESULTS_DIR)/die_bays.tsv]} {
  set blk [ord::get_db_block]
  set dbu [$blk getDbUnitsPerMicron]
  set f [open $::env(RESULTS_DIR)/die_bays.tsv r]
  gets $f
  array unset ot_bay
  set boxes {}
  while {[gets $f line] >= 0} {
    lassign [split $line "\t"] a b c d
    lappend boxes [list [expr {int(round($a * $dbu))}] [expr {int(round($b * $dbu))}] [expr {int(round($c * $dbu))}] [expr {int(round($d * $dbu))}]]
  }
  close $f
  foreach r $boxes { lassign $r x0 y0 x1 y1; set ot_bay($x0,$x1) 1; lappend ot_y($x0,$x1) [list $y0 $y1] }
  set n 0
  foreach o [$blk getObstructions] {
    set q [$o getBBox]
    set key [$q xMin],[$q xMax]
    if {![info exists ot_bay($key)]} continue
    foreach yy $ot_y($key) {
      if {[$q yMin] >= [lindex $yy 0] && [$q yMax] <= [lindex $yy 1]} { odb::dbObstruction_destroy $o; incr n; break }
    }
  }
  # TAP-STATION-OBS: a cell+stack obstruction is a window INSIDE its bay (x range narrower than the bay): the bay key above misses it.
  # Only with the switch (the kit config exports it); the default path above is untouched.
  if {[info exists ::env(OT_TAP_STATION_OBS)] && [string trim $::env(OT_TAP_STATION_OBS)] eq "cell+stack"} {
    set ot_bin [expr {int(round(20.0 * $dbu))}]
    array unset ot_in
    foreach b $boxes {
      lassign $b x0 y0 x1 y1
      for {set i [expr {$x0 / $ot_bin}]} {$i <= $x1 / $ot_bin} {incr i} { for {set j [expr {$y0 / $ot_bin}]} {$j <= $y1 / $ot_bin} {incr j} { lappend ot_in($i,$j) $b } }
    }
    foreach o [$blk getObstructions] {
      set q [$o getBBox]
      set k [expr {[$q xMin] / $ot_bin}],[expr {[$q yMin] / $ot_bin}]
      if {![info exists ot_in($k)]} continue
      foreach b $ot_in($k) {
        lassign $b x0 y0 x1 y1
        if {[$q xMin] >= $x0 && [$q xMax] <= $x1 && [$q yMin] >= $y0 && [$q yMax] <= $y1} { odb::dbObstruction_destroy $o; incr n; break }
      }
    }
  }
  puts "OT_DIE_BAYS_OFF obstructions_removed=$n"
}
