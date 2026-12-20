# dpl_unstick (STACK-TOOLS R19): before detailed_placement, move every movable std cell whose centre sits inside a hard macro or a
# hard placement blockage to the nearest point just outside, so the legalizer's search starts at free area.  The diamond legalizer
# with a whole-block window otherwise scans from deep inside macros (millions of sites per cell: the silent 1-5 h 3_5 stall).
# Only start positions change; legalization still follows.  OT_DPL_UNSTICK=0 disables.
if {![info exists ::env(OT_DPL_UNSTICK)] || $::env(OT_DPL_UNSTICK) ne "0"} {
  namespace eval ot_unstick {
    variable G 20000
    variable grid
    array unset grid
  }
  set ou_t0 [clock milliseconds]
  set ou_blk [ord::get_db_block]
  set ou_u [$ou_blk getDbUnitsPerMicron]
  set ot_unstick::G [expr {20 * $ou_u}]
  proc ot_unstick::add {x0 y0 x1 y1} {
    variable G
    variable grid
    for {set i [expr {$x0 / $G}]} {$i <= $x1 / $G} {incr i} {
      for {set j [expr {$y0 / $G}]} {$j <= $y1 / $G} {incr j} { lappend grid($i,$j) [list $x0 $y0 $x1 $y1] }
    }
  }
  # the rect containing (x, y), else {}
  proc ot_unstick::hit {x y} {
    variable G
    variable grid
    set k "[expr {$x / $G}],[expr {$y / $G}]"
    if {![info exists grid($k)]} { return {} }
    foreach r $grid($k) {
      lassign $r a b c d
      if {$x > $a && $x < $c && $y > $b && $y < $d} { return $r }
    }
    return {}
  }
  foreach ou_i [$ou_blk getInsts] {
    if {[[$ou_i getMaster] isBlock] && [$ou_i getPlacementStatus] in {FIRM LOCKED}} {
      set ou_b [$ou_i getBBox]
      ot_unstick::add [$ou_b xMin] [$ou_b yMin] [$ou_b xMax] [$ou_b yMax]
    }
  }
  foreach ou_bl [$ou_blk getBlockages] {
    if {![$ou_bl isSoft]} {
      set ou_b [$ou_bl getBBox]
      ot_unstick::add [$ou_b xMin] [$ou_b yMin] [$ou_b xMax] [$ou_b yMax]
    }
  }
  set ou_core [$ou_blk getCoreArea]
  set ou_lim [list [$ou_core xMin] [$ou_core yMin] [$ou_core xMax] [$ou_core yMax]]
  set ou_spread [llength [info commands ot_unstick::spread]]
  set ou_targets {}
  set ou_n 0
  set ou_stuck 0
  set ou_max 0
  set ou_off [expr {$ou_u / 2}]
  foreach ou_i [$ou_blk getInsts] {
    if {[$ou_i getPlacementStatus] ni {PLACED SUGGESTED}} continue
    set ou_m [$ou_i getMaster]
    if {[$ou_m isBlock]} continue
    lassign [$ou_i getLocation] ou_x ou_y
    set ou_w [$ou_m getWidth]
    set ou_h [$ou_m getHeight]
    set ou_cx [expr {$ou_x + $ou_w / 2}]
    set ou_cy [expr {$ou_y + $ou_h / 2}]
    if {[ot_unstick::hit $ou_cx $ou_cy] eq {}} continue
    set ou_best {}
    set ou_bd 1e30
    # walk out of the (chain of) blocking rects in each of the four directions; take the shortest exit
    foreach {ou_dim ou_sign} {0 -1 0 1 1 -1 1 1} {
      set ou_p [list $ou_cx $ou_cy]
      for {set ou_k 0} {$ou_k < 400} {incr ou_k} {
        set ou_r [ot_unstick::hit [lindex $ou_p 0] [lindex $ou_p 1]]
        if {$ou_r eq {}} break
        set ou_edge [lindex $ou_r [expr {$ou_sign < 0 ? $ou_dim : $ou_dim + 2}]]
        lset ou_p $ou_dim [expr {$ou_edge + $ou_sign * $ou_off}]
        if {[lindex $ou_p $ou_dim] <= [lindex $ou_lim $ou_dim] || [lindex $ou_p $ou_dim] >= [lindex $ou_lim [expr {$ou_dim + 2}]]} break
      }
      if {[ot_unstick::hit [lindex $ou_p 0] [lindex $ou_p 1]] ne {}} continue
      set ou_v [lindex $ou_p $ou_dim]
      if {$ou_v <= [lindex $ou_lim $ou_dim] || $ou_v >= [lindex $ou_lim [expr {$ou_dim + 2}]]} continue
      set ou_d [expr {abs([lindex $ou_p 0] - $ou_cx) + abs([lindex $ou_p 1] - $ou_cy)}]
      if {$ou_d < $ou_bd} { set ou_bd $ou_d; set ou_best $ou_p }
    }
    if {$ou_best eq {}} { incr ou_stuck; continue }
    $ou_i setLocation [expr {[lindex $ou_best 0] - $ou_w / 2}] [expr {[lindex $ou_best 1] - $ou_h / 2}]
    if {$ou_spread} {dict set ou_targets $ou_i 1}
    incr ou_n
    if {$ou_bd > $ou_max} { set ou_max $ou_bd }
  }
  puts [format "OT_DPL_UNSTICK moved %d cells out of macros / hard blockages (farthest %.1f um), %d without an exit, %.1f s" \
          $ou_n [expr {double($ou_max) / $ou_u}] $ou_stuck [expr {([clock milliseconds] - $ou_t0) / 1000.0}]]
  if {$ou_spread} {
    ot_unstick::spread $ou_blk $ou_targets
    unset ou_targets
  }
}
