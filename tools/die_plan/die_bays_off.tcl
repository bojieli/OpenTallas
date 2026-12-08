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
  puts "OT_DIE_BAYS_OFF obstructions_removed=$n"
}
