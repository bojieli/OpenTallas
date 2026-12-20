# pg_phy_vss_bridge.tcl (S81-SERDES 12-07): tie the VSS grid of a PHY supply region to the block's core VSS grid.  The region's own M6
# straps (VSS + VDDPHY) are off the core grid's phase and the core M7 straps stop at the region edge, so the region VSS was a second
# network (die plan: ground is the common VSS).  Each region VSS M6 strap is extended past the left / right region edge to the nearest
# core VSS M7 strap that runs the region's height, with the core grid's own M6-M7 via there.  A strap that would come within the margin of
# any other net's metal on M6, or whose via pad would on M7, is skipped.  Input: set pvb_rects {{x0 y0 x1 y1} ...} (um, the region
# rects of phy_pg.json) before sourcing.  Idempotent.  Usable after pdngen, before global route, and on a routed database.
set pvb_blk [ord::get_db_block]
set pvb_dbu [$pvb_blk getDbUnitsPerMicron]
set pvb_vss [$pvb_blk findNet VSS]
if {[odb::dbBoolProperty_find $pvb_blk ot_phy_vss_bridge] ne "NULL"} { puts "PHY_VSS_BRIDGE already in this database"; return }
set pvb_m6 [[ord::get_db_tech] findLayer M6]
set pvb_margin [expr {int(0.09 * $pvb_dbu)}]
proc pvb_via {sbox} { set v [$sbox getBlockVia]; if {$v eq "NULL"} { set v [$sbox getTechVia] }; return $v }
proc pvb_via_layers {v} { set l {}; foreach b [$v getBoxes] { set t [$b getTechLayer]; if {$t ne "NULL"} { lappend l [$t getName] } }; return $l }
set pvb_h {}; set pvb_v {}; set pvb_swire NULL; set pvb_via ""; set pvb_old 0
foreach sw [$pvb_vss getSWires] {
  foreach s [$sw getWires] {
    if {[$s isVia]} {
      if {$pvb_via eq ""} {
        set v [pvb_via $s]; set ls [pvb_via_layers $v]
        if {[lsearch $ls M6] >= 0 && [lsearch $ls M7] >= 0 && [expr {[$s yMax] - [$s yMin]}] >= int(0.28 * $pvb_dbu)} { set pvb_via $v }
      }
      continue
    }
    set t [[$s getTechLayer] getName]
    if {$t eq "M6"} { lappend pvb_h [list [$s xMin] [$s yMin] [$s xMax] [$s yMax]]; set pvb_swire $sw }
    if {$t eq "M7"} { lappend pvb_v [list [$s xMin] [$s yMin] [$s xMax] [$s yMax]] }
  }
}
if {$pvb_via eq "" || $pvb_swire eq "NULL"} { error "PHY_VSS_BRIDGE: no core M6-M7 VSS via / M6 strap found" }
set pvb_c {}
foreach r $pvb_rects {
  lassign [lmap q $r {expr {int(round($q * $pvb_dbu))}}] rx0 ry0 rx1 ry1
  # core M7 VSS straps outside the region that run (almost) its whole height, nearest first on each side
  set left {}; set right {}
  foreach s $pvb_v {
    lassign $s x0 y0 x1 y1
    if {$y0 > $ry0 || $y1 < $ry1 - 12 * $pvb_dbu} continue
    if {$x1 <= $rx0 && $rx0 - $x1 < 40 * $pvb_dbu} { lappend left $s }
    if {$x0 >= $rx1 && $x0 - $rx1 < 40 * $pvb_dbu} { lappend right $s }
  }
  set L [lindex [lsort -integer -decreasing -index 0 $left] 0]
  set R [lindex [lsort -integer -index 0 $right] 0]
  foreach s $pvb_h {
    lassign $s x0 y0 x1 y1
    if {$x0 < $rx0 - 2 * $pvb_dbu || $x1 > $rx1 + 2 * $pvb_dbu || $y0 < $ry0 || $y1 > $ry1} continue
    if {$L ne "" && $y1 < [lindex $L 3] && $x0 - [lindex $L 2] < 40 * $pvb_dbu} {
      lappend pvb_c [list [lindex $L 0] $y0 [expr {$x0 + $pvb_dbu}] $y1 [expr {([lindex $L 0] + [lindex $L 2]) / 2}]]
    }
    if {$R ne "" && $y1 < [lindex $R 3] && [lindex $R 0] - $x1 < 40 * $pvb_dbu} {
      lappend pvb_c [list [expr {$x1 - $pvb_dbu}] $y0 [lindex $R 2] $y1 [expr {([lindex $R 0] + [lindex $R 2]) / 2}]]
    }
  }
}
if {![llength $pvb_c]} { error "PHY_VSS_BRIDGE: no strap candidate for regions $pvb_rects" }
# foreign metal near a candidate (M6 strap, M7 via pad)
set pvb_bins [dict create]; set pvb_bin [expr {4 * $pvb_dbu}]; set k 0
set pvb_x0 [lindex $pvb_c 0 0]; set pvb_x1 [lindex $pvb_c 0 2]; set pvb_y0 [lindex $pvb_c 0 1]; set pvb_y1 [lindex $pvb_c 0 3]
foreach c $pvb_c {
  lassign $c x0 y0 x1 y1
  for {set g [expr {($y0 - $pvb_margin) / $pvb_bin}]} {$g <= ($y1 + $pvb_margin) / $pvb_bin} {incr g} { dict lappend pvb_bins $g $k }
  set pvb_x0 [expr {min($pvb_x0, $x0)}]; set pvb_x1 [expr {max($pvb_x1, $x1)}]; set pvb_y0 [expr {min($pvb_y0, $y0)}]; set pvb_y1 [expr {max($pvb_y1, $y1)}]
  incr k
}
set pvb_bad [dict create]
proc pvb_mark {layer x0 y0 x1 y1} {
  global pvb_c pvb_bins pvb_bin pvb_margin pvb_bad pvb_x0 pvb_x1 pvb_y0 pvb_y1 pvb_dbu
  if {$x1 < $pvb_x0 - $pvb_margin || $x0 > $pvb_x1 + $pvb_margin || $y1 < $pvb_y0 - $pvb_margin || $y0 > $pvb_y1 + $pvb_margin} return
  for {set g [expr {$y0 / $pvb_bin}]} {$g <= $y1 / $pvb_bin} {incr g} {
    if {![dict exists $pvb_bins $g]} continue
    foreach i [dict get $pvb_bins $g] {
      lassign [lindex $pvb_c $i] a b c d xv
      if {$layer eq "M7"} { set a [expr {$xv - int(0.15 * $pvb_dbu)}]; set c [expr {$xv + int(0.15 * $pvb_dbu)}] }
      if {$x0 < $c + $pvb_margin && $x1 > $a - $pvb_margin && $y0 < $d + $pvb_margin && $y1 > $b - $pvb_margin} { dict set pvb_bad $i 1 }
    }
  }
}
set pvb_dec [odb::dbWireDecoder]
set pvb_it [odb::dbWirePathItr]; set pvb_path [odb::dbWirePath]; set pvb_ps [odb::dbWirePathShape]
foreach n [$pvb_blk getNets] {
  if {[$n getName] eq "VSS"} continue
  foreach sw [$n getSWires] {
    foreach s [$sw getWires] {
      if {[$s xMax] < $pvb_x0 - $pvb_margin || [$s xMin] > $pvb_x1 + $pvb_margin || [$s yMax] < $pvb_y0 - $pvb_margin || [$s yMin] > $pvb_y1 + $pvb_margin} continue
      if {[$s isVia]} {
        foreach t [pvb_via_layers [pvb_via $s]] { if {$t eq "M6" || $t eq "M7"} { pvb_mark $t [$s xMin] [$s yMin] [$s xMax] [$s yMax] } }
      } else {
        set t [[$s getTechLayer] getName]
        if {$t eq "M6" || $t eq "M7"} { pvb_mark $t [$s xMin] [$s yMin] [$s xMax] [$s yMax] }
      }
    }
  }
  set w [$n getWire]
  if {$w eq "NULL"} continue
  $pvb_it begin $w
  while {[$pvb_it getNextPath $pvb_path]} {
    while {[$pvb_it getNextShape $pvb_ps]} {
      set sh [odb::dbWirePathShape_shape_get $pvb_ps]
      if {[$sh xMax] < $pvb_x0 - $pvb_margin || [$sh xMin] > $pvb_x1 + $pvb_margin || [$sh yMax] < $pvb_y0 - $pvb_margin || [$sh yMin] > $pvb_y1 + $pvb_margin} continue
      if {[$sh isVia]} {
        set v [$sh getTechVia]; if {$v eq "NULL"} { set v [$sh getVia] }
        foreach t [pvb_via_layers $v] { if {$t eq "M6" || $t eq "M7"} { pvb_mark $t [$sh xMin] [$sh yMin] [$sh xMax] [$sh yMax] } }
      } else {
        set t [[$sh getTechLayer] getName]
        if {$t eq "M6" || $t eq "M7"} { pvb_mark $t [$sh xMin] [$sh yMin] [$sh xMax] [$sh yMax] }
      }
    }
  }
  # dbWirePathItr omits DEF RECT. Decode offsets at the current reference point.
  set patch_budget [expr {[info exists ::env(OT_WIRE_DECODE_MAX_OPS)] ? $::env(OT_WIRE_DECODE_MAX_OPS) : max(1000, [$w length] + 16)}]
  $pvb_dec begin $w
  while {[set op [$pvb_dec next]] != $odb::dbWireDecoder_END_DECODE} {
    if {[incr patch_budget -1] < 0} {error "wire decoder did not reach END_DECODE"}
    if {$op != $odb::dbWireDecoder_RECT} continue
    set j [$pvb_dec getJunctionId]
    lassign [$pvb_dec getPoint] px py
    set dx0 [$w getData $j]; set dy0 [$w getData [expr {$j+1}]]
    set dx1 [$w getData [expr {$j+2}]]; set dy1 [$w getData [expr {$j+3}]]
    set x0 [expr {$px + min($dx0,$dx1)}]; set x1 [expr {$px + max($dx0,$dx1)}]
    set y0 [expr {$py + min($dy0,$dy1)}]; set y1 [expr {$py + max($dy0,$dy1)}]
    set layer [[$pvb_dec getLayer] getName]
    if {$layer in {M6 M7}} { pvb_mark $layer $x0 $y0 $x1 $y1 }
  }
}
set pvb_n 0; set k 0
foreach c $pvb_c {
  if {![dict exists $pvb_bad $k]} {
    lassign $c x0 y0 x1 y1 xv
    odb::dbSBox_create $pvb_swire $pvb_m6 $x0 $y0 $x1 $y1 STRIPE
    odb::dbSBox_create $pvb_swire $pvb_via $xv [expr {($y0 + $y1) / 2}] STRIPE
    incr pvb_n
  }
  incr k
}
odb::dbBoolProperty_create $pvb_blk ot_phy_vss_bridge 1
puts "PHY_VSS_BRIDGE candidates [llength $pvb_c] skipped_foreign_metal [dict size $pvb_bad] added $pvb_n (M6 strap + M6-M7 via [$pvb_via getName])"
if {$pvb_n == 0} { error "PHY_VSS_BRIDGE: every candidate is blocked" }
