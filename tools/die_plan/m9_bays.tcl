# BAYS_M89 (found by LEAF-REFUSED): m9stack destroys every M8 / M9 obstruction, the die bays included, and die_bays.tcl reserved
# only through the ceiling the kit had at PDN: obstruct every clock bay on M8 and M9 again (die_bays_off.tcl removes them)
if {[info exists ::env(RESULTS_DIR)] && [file exists $::env(RESULTS_DIR)/die_bays.tsv]} {
  set lrb_blk [ord::get_db_block]; set lrb_u [$lrb_blk getDbUnitsPerMicron]; set lrb_n 0
  set lrb_f [open $::env(RESULTS_DIR)/die_bays.tsv r]; gets $lrb_f
  while {[gets $lrb_f lrb_line] >= 0} {
    lassign [split $lrb_line "\t"] a b c d lrb_top lrb_kind
    if {$lrb_kind ne "clock" && $lrb_kind ne "die_clock"} continue
    foreach lrb_l {M8 M9} {
      odb::dbObstruction_create $lrb_blk [[ord::get_db_tech] findLayer $lrb_l] [expr {int(round($a * $lrb_u))}] [expr {int(round($b * $lrb_u))}] [expr {int(round($c * $lrb_u))}] [expr {int(round($d * $lrb_u))}]
    }
    incr lrb_n
  }
  close $lrb_f
  puts "BAYS_M89 $lrb_n clock bays obstructed on M8 and M9"
}
