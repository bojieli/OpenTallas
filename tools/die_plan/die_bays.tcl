# die_bays (tools/die_plan/die_bays.py): reserve die clock / reset bays inside a block.  Sourced at POST_PDN.
# A bay is 3.24 x 0.81 um (3 rows, 6 die clock cells; fits between the M5 strap pairs) on a 69.12 um lattice: hard placement blockage plus routing
# obstructions through the block's top signal layer.  PG is not cut (the PG is already built; a bay avoids fixed
# cells, macros and PG metal above M2).  The followpin rails stay: they feed the die cells.
# ORFS sources stage hooks inside a proc (source_env_var_if_exists): run at global level, which the procs below need
if {[info level] > 0} { uplevel #0 [list source [info script]]; return }
set blk [ord::get_db_block]
set tech [ord::get_db_tech]
set dbu [$blk getDbUnitsPerMicron]
proc ot_um {v} { upvar #0 dbu d; return [expr {int(round($v * $d))}] }
set ot_top [expr {[info exists ::env(MAX_ROUTING_LAYER)] ? $::env(MAX_ROUTING_LAYER) : "M9"}]
set ot_topn [string range $ot_top 1 end]
if {$ot_topn > 11} { set ot_topn 11 }
set W [ot_um 3.24]; set H [ot_um 0.81]; set PX [ot_um 69.12]; set PY [ot_um 69.12]
set core [$blk getCoreArea]
set cx0 [$core xMin]; set cy0 [$core yMin]; set cx1 [$core xMax]; set cy1 [$core yMax]
set rows {}
foreach r [$blk getRows] { lappend rows [[$r getBBox] yMin] }
set rows [lsort -integer -unique $rows]
# obstacles: fixed instances (taps, end caps, macros with 2 um halo) and PG metal on M3 and above
set B [ot_um 20.0]
array unset ot_ob
proc ot_add {x0 y0 x1 y1} {
  upvar #0 ot_ob ob B B
  for {set j [expr {$y0 / $B}]} {$j <= $y1 / $B} {incr j} {
    for {set i [expr {$x0 / $B}]} {$i <= $x1 / $B} {incr i} { lappend ob($i,$j) [list $x0 $y0 $x1 $y1] } } }
foreach inst [$blk getInsts] {
  if {![$inst isFixed]} continue
  set b [$inst getBBox]
  set h [expr {[[$inst getMaster] isBlock] ? [ot_um 2.0] : 0}]
  ot_add [expr {[$b xMin] - $h}] [expr {[$b yMin] - $h}] [expr {[$b xMax] + $h}] [expr {[$b yMax] + $h}]
}
foreach net [$blk getNets] {
  if {![$net isSpecial]} continue
  foreach sw [$net getSWires] {
    foreach s [$sw getWires] {
      if {[$s isVia]} continue
      set l [[$s getTechLayer] getName]
      if {$l eq "M1" || $l eq "M2"} continue
      ot_add [$s xMin] [$s yMin] [$s xMax] [$s yMax]
    }
  }
}
proc ot_free {x0 y0 x1 y1} {
  upvar #0 ot_ob ob B B
  set m 100
  for {set j [expr {$y0 / $B}]} {$j <= $y1 / $B} {incr j} {
    for {set i [expr {$x0 / $B}]} {$i <= $x1 / $B} {incr i} {
      if {![info exists ob($i,$j)]} continue
      foreach r $ob($i,$j) {
        lassign $r a b c d
        if {$a < $x1 + $m && $c > $x0 - $m && $b < $y1 + $m && $d > $y0 - $m} { return 0 }
      } } }
  return 1
}
set nrows [llength $rows]
set bays {}
set missed 0
set site [ot_um 0.054]
for {set py [expr {$cy0 + $PY / 2}]} {$py < $cy1} {incr py $PY} {
  set k [lsearch -integer -bisect $rows $py]
  if {$k < 0} { set k 0 }
  for {set px [expr {$cx0 + $PX / 4}]} {$px + $W < $cx1} {incr px $PX} {
    set found 0
    foreach dk {0 3 -3 6 -6 9 -9 12 -12 15 -15} {
      set kk [expr {$k + $dk}]
      if {$kk < 0 || $kk + 2 >= $nrows} continue
      set y0 [lindex $rows $kk]
      if {[lindex $rows [expr {$kk + 2}]] - $y0 != [ot_um 0.54]} continue
      for {set off 0} {$off < [ot_um 17.28]} {incr off [expr {$site * 5}]} {
        set x0 [expr {$cx0 + (($px + $off - $cx0) / $site) * $site}]
        if {$x0 + $W > $cx1} break
        if {[ot_free $x0 $y0 [expr {$x0 + $W}] [expr {$y0 + $H}]]} { set found 1; break }
      }
      if {$found} break
    }
    if {!$found} { incr missed; continue }
    lappend bays [list $x0 $y0 [expr {$x0 + $W}] [expr {$y0 + $H}]]
    ot_add $x0 $y0 [expr {$x0 + $W}] [expr {$y0 + $H}]
  }
}
set row_h [ot_um 0.27]; set inset [ot_um 0.045]
foreach r $bays {
  lassign $r x0 y0 x1 y1
  odb::dbBlockage_create $blk $x0 $y0 $x1 $y1
  for {set n 1} {$n <= $ot_topn} {incr n} {
    set L [$tech findLayer M$n]
    if {$L eq "NULL"} continue
    if {$n <= 2} {
      for {set j 0} {$j < 3} {incr j} {
        set a [expr {$y0 + $j * $row_h + $inset}]
        odb::dbObstruction_create $blk $L $x0 $a $x1 [expr {$a + $row_h - 2 * $inset}]
      }
    } else {
      odb::dbObstruction_create $blk $L $x0 $y0 $x1 $y1
    }
  }
}
# die relay flop groups of this type (die plan; block coordinates): cells and M1 / M2 wires stay out; PG may cross
set relays {}
if {[info exists ::env(DIE_BAYS_EXTRA)] && [file exists $::env(DIE_BAYS_EXTRA)]} {
  set f [open $::env(DIE_BAYS_EXTRA) r]
  gets $f
  while {[gets $f line] >= 0} {
    lassign [split $line "\t"] a b c d
    if {$d eq ""} continue
    set x0 [ot_um $a]; set y0 [ot_um $b]; set x1 [ot_um $c]; set y1 [ot_um $d]
    odb::dbBlockage_create $blk $x0 $y0 $x1 $y1
    foreach n {1 2} { odb::dbObstruction_create $blk [$tech findLayer M$n] $x0 [expr {$y0 + $inset}] $x1 [expr {$y1 - $inset}] }
    lappend relays [list $x0 $y0 $x1 $y1]
  }
  close $f
}
set f [open $::env(RESULTS_DIR)/die_bays.tsv w]
puts $f "x0_um\ty0_um\tx1_um\ty1_um\ttop_layer\tkind"
foreach {kind list top} [list clock $bays $ot_topn relay $relays 2] {
  foreach r $list {
    lassign $r x0 y0 x1 y1
    if {$kind eq "relay"} { set y0 [expr {$y0 + $inset}]; set y1 [expr {$y1 - $inset}] }
    puts $f [format "%.3f\t%.3f\t%.3f\t%.3f\tM%d\t%s" [expr {double($x0) / $dbu}] [expr {double($y0) / $dbu}] [expr {double($x1) / $dbu}] [expr {double($y1) / $dbu}] $top $kind]
  }
}
close $f
puts "OT_DIE_BAYS bays=[llength $bays] relay_rects=[llength $relays] lattice_points_without_room=$missed top=M$ot_topn"
