# CLOSED-STRIPS 12-25 (S81-LEAF, plan type key closed_strips): a narrow gap the plan declares closed must stay empty.  Each strip gets a hard
# placement blockage and routing obstructions on the signal layers MIN_ROUTING_LAYER .. MAX_ROUTING_LAYER (or .. the strip's own top_layer).
# Supply straps, rails and their vias may cross: the obstruction is cut around them by one layer spacing, which leaves no room for a wire.
# Tap / endcap cells of the floorplan stay: the blockage is cut around them (check_placement counts a fixed cell under a blockage as not placed).
#
#   ot_cs_lay gpl      after the kit's PRE_GLOBAL_PLACE hook: refuse a strip that holds a pin, a core or a fixed cell with signals, then lay it
#   ot_cs_lay dpl|grt  after the kit's hook of that stage: lay it again (other hooks clear M8 / M9 obstructions), say what was missing
#   ot_cs_remove       after the kit's POST_DETAIL_ROUTE hook: the obstructions go, the routed database and the abstract carry real metal only
# ot_cs_lay ends with ot_cs_open, which reads the blockages back from the database: a piece of a strip left open is an error.
# Everything made here carries the integer property OT_CLOSED_STRIP.   ::ot_closed_strips = {{name x0 y0 x1 y1 top} ...} in um (closed_strips_data.tcl)
set ::ot_cs_prop OT_CLOSED_STRIP
# box minus cuts -> list of disjoint boxes.  A long box is worked in pieces of 43200 dbu, so that the time grows with its length only
proc ot_cs_sub {box cuts} {
  lassign $box X0 Y0 X1 Y1
  set seg 43200; set nx [expr {($X1-$X0+$seg-1)/$seg}]; set ny [expr {($Y1-$Y0+$seg-1)/$seg}]
  if {$nx <= 1 && $ny <= 1} { return [ot_cs_sub1 $box $cuts] }
  array set bin {}
  foreach c $cuts {
    lassign $c a b d e
    if {$d <= $X0 || $a >= $X1 || $e <= $Y0 || $b >= $Y1} continue
    for {set i [expr {max(0,($a-$X0)/$seg)}]} {$i <= min($nx-1,($d-$X0)/$seg)} {incr i} {
      for {set j [expr {max(0,($b-$Y0)/$seg)}]} {$j <= min($ny-1,($e-$Y0)/$seg)} {incr j} { lappend bin($i,$j) $c }
    }
  }
  set out {}
  for {set i 0} {$i < $nx} {incr i} {
    for {set j 0} {$j < $ny} {incr j} {
      set b [list [expr {$X0+$i*$seg}] [expr {$Y0+$j*$seg}] [expr {min($X1,$X0+($i+1)*$seg)}] [expr {min($Y1,$Y0+($j+1)*$seg)}]]
      lappend out {*}[ot_cs_sub1 $b [expr {[info exists bin($i,$j)] ? $bin($i,$j) : {}}]]
    }
  }
  return $out
}
# one piece: slabs in y, equal neighbours joined
proc ot_cs_sub1 {box cuts} {
  lassign $box X0 Y0 X1 Y1
  set in {}; set ys [list $Y0 $Y1]
  foreach c $cuts {
    lassign $c a b d e
    set a [expr {max($a,$X0)}]; set b [expr {max($b,$Y0)}]; set d [expr {min($d,$X1)}]; set e [expr {min($e,$Y1)}]
    if {$a >= $d || $b >= $e} continue
    lappend in [list $a $b $d $e]; lappend ys $b $e
  }
  set ys [lsort -integer -unique $ys]; set in [lsort -integer -index 0 $in]
  set out {}; set last ""; set ly0 0; set ly1 0
  for {set k 0} {$k < [llength $ys]-1} {incr k} {
    set b [lindex $ys $k]; set e [lindex $ys [expr {$k+1}]]
    set x $X0; set free {}
    foreach c $in {
      lassign $c a cb d ce
      if {$cb > $b || $ce < $e} continue
      if {$a > $x} { lappend free $x $a }
      if {$d > $x} { set x $d }
    }
    if {$x < $X1} { lappend free $x $X1 }
    if {$k > 0 && $free eq $last} { set ly1 $e } else {
      foreach {p q} $last { lappend out [list $p $ly0 $q $ly1] }
      set last $free; set ly0 $b; set ly1 $e
    }
  }
  foreach {p q} $last { lappend out [list $p $ly0 $q $ly1] }
  return $out
}
proc ot_cs_box {b} { return [list [$b xMin] [$b yMin] [$b xMax] [$b yMax]] }
proc ot_cs_hit {r s {tol 0}} {
  return [expr {min([lindex $r 2],[lindex $s 2]) - max([lindex $r 0],[lindex $s 0]) > $tol && min([lindex $r 3],[lindex $s 3]) - max([lindex $r 1],[lindex $s 1]) > $tol}]
}
proc ot_cs_strips {} {
  set u [[ord::get_db_block] getDbUnitsPerMicron]; set out {}
  foreach s $::ot_closed_strips {
    lassign $s n x0 y0 x1 y1 top
    lappend out [list $n [list [expr {round($x0*$u)}] [expr {round($y0*$u)}] [expr {round($x1*$u)}] [expr {round($y1*$u)}]] $top]
  }
  return $out
}
# signal layer names of a strip
proc ot_cs_layers {top} {
  set t [ord::get_db_tech]
  set lo [expr {[info exists ::env(MIN_ROUTING_LAYER)] ? $::env(MIN_ROUTING_LAYER) : "M2"}]
  if {$top eq ""} {
    if {![info exists ::env(MAX_ROUTING_LAYER)]} { error "OT_CLOSED_STRIP FAIL: MAX_ROUTING_LAYER is not set, the signal layers are unknown" }
    set top $::env(MAX_ROUTING_LAYER)
  }
  set a [$t findLayer $lo]; set b [$t findLayer $top]
  if {$a eq "NULL" || $b eq "NULL"} { error "OT_CLOSED_STRIP FAIL: layer $lo or $top is not in the technology" }
  set out {}
  for {set l [$a getRoutingLevel]} {$l <= [$b getRoutingLevel]} {incr l} { lappend out [[$t findRoutingLayer $l] getName] }
  return $out
}
# layer name -> supply metal over one of the strips, grown by one layer spacing
proc ot_cs_supply {strips} {
  set t [ord::get_db_tech]; set out [dict create]
  foreach n [[ord::get_db_block] getNets] {
    if {[$n getSigType] ni {POWER GROUND}} continue
    foreach sw [$n getSWires] {
      foreach b [$sw getWires] {
        set r [ot_cs_box $b]; set near 0
        foreach s $strips { if {[ot_cs_hit $r [lindex $s 1] -400]} { set near 1; break } }
        if {!$near} continue
        if {[$b isVia]} {
          set v [$b getTechVia]; if {$v eq "NULL"} { set v [$b getBlockVia] }
          set ls [list [$v getBottomLayer] [$v getTopLayer]]
        } else { set ls [list [$b getTechLayer]] }
        foreach l $ls {
          if {$l eq "NULL"} continue
          set g [expr {max([$l getSpacing], [$l getWidth])}]
          dict lappend out [$l getName] [list [expr {[lindex $r 0]-$g}] [expr {[lindex $r 1]-$g}] [expr {[lindex $r 2]+$g}] [expr {[lindex $r 3]+$g}]]
        }
      }
    }
  }
  return $out
}
proc ot_cs_tagged {o} { return [expr {[odb::dbIntProperty_find $o $::ot_cs_prop] ne "NULL"}] }
# cells of the strips: {physical boxes} {fixed cells with signals} {other placed cells with signals} {cores}
proc ot_cs_cells {strips} {
  set phys {}; set fix {}; set mov {}; set core {}
  set tol [expr {round(0.06*[[ord::get_db_block] getDbUnitsPerMicron])}]
  foreach i [[ord::get_db_block] getInsts] {
    set st [$i getPlacementStatus]
    if {$st in {NONE UNPLACED}} continue
    set r [ot_cs_box [$i getBBox]]; set in ""
    foreach s $strips { if {[ot_cs_hit $r [lindex $s 1]]} { set in $s; break } }
    if {$in eq ""} continue
    if {[[$i getMaster] isBlock]} { if {[ot_cs_hit $r [lindex $in 1] $tol]} { lappend core "[lindex $in 0]:[$i getName]" }; continue }
    set sig 0
    foreach mt [[$i getMaster] getMTerms] { if {[$mt getSigType] ni {POWER GROUND}} { set sig 1; break } }
    if {!$sig} { lappend phys $r } elseif {$st in {FIRM LOCKED COVER}} { lappend fix "[lindex $in 0]:[$i getName]" } else { lappend mov "[lindex $in 0]:[$i getName]" }
  }
  return [list $phys $fix $mov $core]
}
# what the database leaves open: {strip place|layer {box ..}} ..
proc ot_cs_open {strips supply phys} {
  set blk [ord::get_db_block]; set out {}
  set pb $phys; foreach b [$blk getBlockages] { if {![$b isSoft] && [$b getMaxDensity] == 0} { lappend pb [ot_cs_box [$b getBBox]] } }
  set ob [dict create]
  foreach o [$blk getObstructions] { set b [$o getBBox]; dict lappend ob [[$b getTechLayer] getName] [ot_cs_box $b] }
  foreach s $strips {
    lassign $s n box top
    set left [ot_cs_sub $box $pb]
    if {[llength $left]} { lappend out [list $n place $left] }
    foreach l [ot_cs_layers $top] {
      set c {}
      if {[dict exists $ob $l]} { set c [dict get $ob $l] }
      if {[dict exists $supply $l]} { lappend c {*}[dict get $supply $l] }
      set left [ot_cs_sub $box $c]
      if {[llength $left]} { lappend out [list $n $l $left] }
    }
  }
  return $out
}
proc ot_cs_lay {stage} {
  set blk [ord::get_db_block]; set tech [ord::get_db_tech]
  set strips [ot_cs_strips]
  if {![llength $strips]} { error "OT_CLOSED_STRIP FAIL: the kit has the hook and no strip" }
  lassign [ot_cs_cells $strips] phys fix mov core
  if {$stage eq "gpl"} {
    set bad {}
    foreach c $core { lappend bad "core $c" }
    foreach c $fix { lappend bad "fixed cell $c" }
    foreach bt [$blk getBTerms] {
      if {[$bt getSigType] in {POWER GROUND}} continue
      foreach bp [$bt getBPins] { foreach b [$bp getBoxes] { foreach s $strips { if {[ot_cs_hit [ot_cs_box $b] [lindex $s 1]]} { lappend bad "pin [lindex $s 0]:[$bt getName]" } } } }
    }
    set bad [lsort -unique $bad]
    if {[llength $bad]} { error "OT_CLOSED_STRIP FAIL: [llength $bad] object(s) inside a closed strip: [join [lrange $bad 0 9] {, }]" }
  } elseif {[llength $fix] || [llength $mov]} {
    set c [concat $fix $mov]; puts "OT_CLOSED_STRIP WARN stage=$stage: [llength $c] cell(s) with signals stand in a closed strip: [join [lrange $c 0 9] {, }]"
  }
  set supply [ot_cs_supply $strips]
  if {$stage ne "gpl"} {
    set gone [ot_cs_open $strips $supply $phys]
    if {[llength $gone]} { set w {}; foreach g $gone { lappend w "[lindex $g 0]:[lindex $g 1]" }; puts "OT_CLOSED_STRIP stage=$stage: another hook had opened [join $w {, }]; laid again" }
  }
  foreach b [$blk getBlockages] { if {[ot_cs_tagged $b]} { odb::dbBlockage_destroy $b } }
  foreach o [$blk getObstructions] { if {[ot_cs_tagged $o]} { odb::dbObstruction_destroy $o } }
  set np 0; set no 0
  foreach s $strips {
    lassign $s n box top
    foreach r [ot_cs_sub $box $phys] { odb::dbIntProperty_create [odb::dbBlockage_create $blk {*}$r] $::ot_cs_prop 1; incr np }
    foreach l [ot_cs_layers $top] {
      set lay [$tech findLayer $l]
      foreach r [ot_cs_sub $box [expr {[dict exists $supply $l] ? [dict get $supply $l] : {}}]] { odb::dbIntProperty_create [odb::dbObstruction_create $blk $lay {*}$r] $::ot_cs_prop 1; incr no }
    }
  }
  if {[info commands ot_cs_test_hook] ne ""} { ot_cs_test_hook }
  set open [ot_cs_open $strips $supply $phys]
  if {[llength $open]} { error "OT_CLOSED_STRIP FAIL: stage=$stage, still open in the database: [join [lrange $open 0 5] {; }] (dbu)" }
  puts "OT_CLOSED_STRIP stage=$stage: [llength $strips] strip(s) closed, $np placement blockage(s), $no routing obstruction(s), layers [ot_cs_layers [lindex $strips 0 2]], [llength $phys] tap / endcap cell(s) kept"
}
proc ot_cs_remove {} {
  set n 0
  foreach o [[ord::get_db_block] getObstructions] { if {[ot_cs_tagged $o]} { odb::dbObstruction_destroy $o; incr n } }
  puts "OT_CLOSED_STRIP removed $n routing obstruction(s) after detailed route"
}
