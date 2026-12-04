# PHYSLOOP DRC-RES: marker-seeded rip-up + incremental re-route on a routed database (the eco2 DRC-seeded step without the timing
# phases, so it needs only the ODB).  ER_MODE: facts (shapes/kinds under each marker), nets (rip the nets the markers name),
# box (also every signal net with a wire within ER_MARGIN_UM of a marker), move (box + shift the unfixed std cells there),
# plant (control: short one net's segment onto another).  Clock, supply and special nets are never ripped.
proc env_or {k d} { expr {[info exists ::env($k)] && $::env($k) ne "" ? $::env($k) : $d} }
proc say {args} { puts "ER [join $args]"; flush stdout }
read_db $::env(ER_DB)
set blk [ord::get_db_block]
set dbu [$blk getDbUnitsPerMicron]
set out $::env(ER_OUT)
set mode $::env(ER_MODE)
set_thread_count [env_or ER_THREADS 8]

proc find_net {nm} {
  set n [$::blk findNet $nm]
  if {$n eq "NULL" || $n eq ""} { set n [$::blk findNet [string map {\\\[ \[ \\\] \]} $nm]] }
  return [expr {$n eq "NULL" ? "" : $n}]
}
proc is_clock {n} {
  if {[$n getSigType] eq "CLOCK" || [regexp {^clknet} [$n getName]]} { return 1 }
  foreach it [$n getITerms] { if {[[$it getMTerm] getSigType] eq "CLOCK"} { return 1 } }
  return 0
}
proc is_pg {n} { expr {[$n getSigType] in {POWER GROUND} || [$n isSpecial]} }
# markers file: one per line "layer x0 y0 x1 y1 srcs..." (um)
set marks {}
if {[env_or ER_MARKS ""] ne ""} {
  set fh [open $::env(ER_MARKS)]
  foreach l [split [read $fh] \n] { if {$l ne ""} { lappend marks [split $l \t] } }
  close $fh
}
# srcs split on blanks, not as a Tcl list: list parsing drops the backslashes of OpenDB's escaped bus-bit names (a\[3\])
proc srcs_of {m} { return [regexp -all -inline {\S+} [lindex $m 5]] }
proc marker_nets {m} {
  set nets {}
  foreach s [srcs_of $m] {
    if {[string match net:* $s]} {
      set n [find_net [string range $s 4 end]]
      if {$n ne ""} { lappend nets $n } else { say "marker net not in the DB: [string range $s 4 end]" }
    } elseif {[string match iterm:* $s]} {
      set p [string range $s 6 end]; set i [string last / $p]
      set inst [$::blk findInst [string range $p 0 $i-1]]
      if {$inst ne "NULL"} { set it [$inst findITerm [string range $p $i+1 end]]; if {$it ne "NULL" && [$it getNet] ne "NULL"} { lappend nets [$it getNet] } }
    }
  }
  return $nets
}
# nets with a wire shape or via inside any marker box grown by margin (all layers: the blocker may sit one layer away)
proc box_nets {marks margin} {
  set boxes {}
  foreach m $marks {
    lassign $m ly x0 y0 x1 y1
    lappend boxes [list [expr {int(($x0-$margin)*$::dbu)}] [expr {int(($y0-$margin)*$::dbu)}] [expr {int(($x1+$margin)*$::dbu)}] [expr {int(($y1+$margin)*$::dbu)}]]
  }
  set itr [odb::dbWireShapeItr]; set shp [odb::dbShape]; set res {}
  foreach n [$::blk getNets] {
    if {[is_pg $n]} continue
    set w [$n getWire]; if {$w eq "NULL" || $w eq ""} continue
    $itr begin $w
    set hit 0
    while {!$hit && [$itr next $shp]} {
      set sx0 [$shp xMin]; set sy0 [$shp yMin]; set sx1 [$shp xMax]; set sy1 [$shp yMax]
      foreach b $boxes {
        if {$sx1 >= [lindex $b 0] && $sx0 <= [lindex $b 2] && $sy1 >= [lindex $b 1] && $sy0 <= [lindex $b 3]} { set hit 1; break }
      }
    }
    if {$hit} { lappend res $n }
  }
  return $res
}

if {$mode eq "facts"} {
  # one pass over the instances: macros / fixed / movable std cells within 0.3 um of each marker box
  set k 0
  foreach m $marks { set macs($k) {}; set fix($k) 0; set mov($k) 0; incr k }
  set boxes [lmap m $marks { list [expr {([lindex $m 1]-0.3)*$dbu}] [expr {([lindex $m 2]-0.3)*$dbu}] [expr {([lindex $m 3]+0.3)*$dbu}] [expr {([lindex $m 4]+0.3)*$dbu}] }]
  foreach i [$blk getInsts] {
    set bb [$i getBBox]; set x0 [$bb xMin]; set y0 [$bb yMin]; set x1 [$bb xMax]; set y1 [$bb yMax]; set k -1
    foreach b $boxes {
      incr k
      if {$x1 < [lindex $b 0] || $x0 > [lindex $b 2] || $y1 < [lindex $b 1] || $y0 > [lindex $b 3]} continue
      if {[[$i getMaster] isBlock]} { lappend macs($k) [[$i getMaster] getName] } elseif {[$i getPlacementStatus] eq "PLACED"} { incr mov($k) } else { incr fix($k) }
    }
  }
  set fh [open $out/facts.tsv w]
  set k 0
  foreach m $marks {
    set kinds {}
    foreach s [srcs_of $m] {
      set c [string first : $s]; set kd [string range $s 0 $c-1]; set nm [string range $s $c+1 end]
      if {$kd eq "net"} {
        set n [find_net $nm]
        if {$n eq ""} { lappend kinds net:unknown } elseif {[is_pg $n]} { lappend kinds net:pg } elseif {[is_clock $n]} { lappend kinds net:clock } else {
          set mac 0; foreach it [$n getITerms] { if {[[[$it getInst] getMaster] isBlock]} { set mac 1 } }
          lappend kinds [expr {$mac ? "net:signal-macro" : "net:signal"}]
        }
      } elseif {$kd eq "inst" || $kd eq "iterm"} {
        if {$kd eq "iterm"} { set nm [string range $nm 0 [string last / $nm]-1] }
        set i [$::blk findInst $nm]
        lappend kinds [expr {$i ne "NULL" && [[$i getMaster] isBlock] ? "$kd:macro" : "$kd:stdcell"}]
      } else { lappend kinds $kd }
    }
    set nets [lmap n [marker_nets $m] {$n getName}]
    lassign $m ly x0 y0 x1 y1
    puts $fh [join [list $k $ly $x0 $y0 $x1 $y1 [join $kinds ,] [join $macs($k) ,] $fix($k) $mov($k) [join $nets ,]] \t]
    incr k
  }
  close $fh
  say "facts [llength $marks] markers"
  exit 0
}

if {$mode eq "plant"} {
  # control: append to net B a copy of one M3/M2 segment of net A (a short by construction)
  set itr [odb::dbWireShapeItr]; set shp [odb::dbShape]; set a ""; set b ""
  foreach n [$blk getNets] {
    if {[is_pg $n] || [is_clock $n]} continue
    set w [$n getWire]; if {$w eq "NULL" || $w eq ""} continue
    if {$a eq ""} {
      $itr begin $w
      while {[$itr next $shp]} {
        if {[$shp isVia]} continue
        set l [$shp getTechLayer]; if {[$l getName] ne "M3"} continue
        if {[$shp xMax]-[$shp xMin] > 3*([$shp yMax]-[$shp yMin])} { set dir H } elseif {[$shp yMax]-[$shp yMin] > 3*([$shp xMax]-[$shp xMin])} { set dir V } else continue
        set seg [list $dir [$shp xMin] [$shp yMin] [$shp xMax] [$shp yMax]]; set a $n; set layer $l; break
      }
      continue
    }
    set b $n; break
  }
  lassign $seg dir x0 y0 x1 y1
  set enc [odb::dbWireEncoder]
  $enc append [$b getWire]
  $enc newPath $layer ROUTED
  if {$dir eq "H"} { set cy [expr {($y0+$y1)/2}]; set h [expr {($y1-$y0)/2}]; $enc addPoint [expr {$x0+$h}] $cy; $enc addPoint [expr {$x1-$h}] $cy } else {
    set cx [expr {($x0+$x1)/2}]; set h [expr {($x1-$x0)/2}]; $enc addPoint $cx [expr {$y0+$h}]; $enc addPoint $cx [expr {$y1-$h}] }
  $enc end
  say "planted [$layer getName] segment of net [$a getName] onto net [$b getName] box [expr {$x0*1.0/$dbu}] [expr {$y0*1.0/$dbu}] [expr {$x1*1.0/$dbu}] [expr {$y1*1.0/$dbu}]"
  write_db $out/edited.odb
  exit 0
}

set cand {}
foreach m $marks { foreach n [marker_nets $m] { lappend cand $n } }
set margin [env_or ER_MARGIN_UM 0.5]
if {$mode eq "box" || $mode eq "move"} { foreach n [box_nets $marks $margin] { lappend cand $n } }
if {$mode eq "move"} {
  # local cell move: unfixed std cells within the margin that sit on a marker net shift by 2 sites, then legalise
  set moved 0
  set mn [dict create]; foreach m $marks { foreach n [marker_nets $m] { dict set mn [$n getName] 1 } }
  set site 0.054
  foreach i [$blk getInsts] {
    if {[$i getPlacementStatus] ne "PLACED" || [[$i getMaster] isBlock]} continue
    set bb [$i getBBox]; set near 0
    foreach m $marks {
      lassign $m ly x0 y0 x1 y1
      if {[$bb xMax] >= ($x0-$margin)*$dbu && [$bb xMin] <= ($x1+$margin)*$dbu && [$bb yMax] >= ($y0-$margin)*$dbu && [$bb yMin] <= ($y1+$margin)*$dbu} { set near 1 }
    }
    if {!$near} continue
    set clk 0; foreach it [$i getITerms] { set n [$it getNet]; if {$n ne "NULL" && ![is_pg $n] && [is_clock $n]} { set clk 1 } }
    if {$clk} continue
    lassign [$i getLocation] lx ly_
    $i setLocation [expr {$lx + int(2*$site*$dbu)}] $ly_
    incr moved
  }
  set before [dict create]; foreach i [$blk getInsts] { dict set before [$i getName] [$i getLocation] }
  if {$moved} { detailed_placement -max_displacement {5 1}; check_placement }
  set all {}
  foreach i [$blk getInsts] {
    set bb [$i getBBox]; set near 0
    foreach m $marks {
      lassign $m ly x0 y0 x1 y1
      if {[$bb xMax] >= ($x0-$margin-0.2)*$dbu && [$bb xMin] <= ($x1+$margin+0.2)*$dbu && [$bb yMax] >= ($y0-$margin-0.2)*$dbu && [$bb yMin] <= ($y1+$margin+0.2)*$dbu} { set near 1 }
    }
    if {$near || [$i getLocation] ne [dict get $before [$i getName]]} { foreach it [$i getITerms] { set n [$it getNet]; if {$n ne "NULL"} { lappend cand $n } } }
  }
  say "cell move: $moved cells shifted"
}
set rip {}; set kept_clk 0; set seen [dict create]
foreach n $cand {
  set nm [$n getName]
  if {[dict exists $seen $nm]} continue
  dict set seen $nm 1
  if {[is_pg $n]} continue
  if {[is_clock $n]} { incr kept_clk; say "clock net kept: $nm"; continue }
  lappend rip $n
}
say "rip [llength $rip] signal nets (mode $mode margin $margin), $kept_clk clock nets kept"
if {![llength $rip]} { say "RESULT drvs NONE nets 0 (nothing rippable)"; exit 0 }
set keep [dict create]
foreach n [$blk getNets] {
  if {[is_pg $n] || [dict exists $seen [$n getName]]} continue
  set w [$n getWire]; if {$w ne "NULL" && $w ne ""} { dict set keep [$n getName] [list [$w length] [$w count]] }
}
foreach n $rip { set w [$n getWire]; if {$w ne "NULL" && $w ne ""} { odb::dbWire_destroy $w } }
if {[env_or ER_FASTROUTE_TCL ""] ne ""} { source $::env(ER_FASTROUTE_TCL) } else { set_routing_layers -signal [env_or ER_MIN_LAYER M2]-[env_or ER_MAX_LAYER M7] }
set_nets_to_route [lmap n $rip {$n getName}]
global_route -allow_congestion -verbose
# a ripped local net GRT gives no guide gets the gcell box on the two lowest layers (as eco2_session, C-ECO2-GRT-NOGUIDE)
set gx [[$blk getGCellGrid] getGridX]; set gy [[$blk getGCellGrid] getGridY]
set px [expr {[lindex $gx 1]-[lindex $gx 0]}]; set py [expr {[lindex $gy 1]-[lindex $gy 0]}]
set tech [[ord::get_db] getTech]; set l0 [$tech findLayer [env_or ER_MIN_LAYER M2]]; set l1 [$tech findRoutingLayer [expr {[$l0 getRoutingLevel]+1}]]
set noguide 0
foreach n $rip {
  if {[llength [$n getITerms]] + [llength [$n getBTerms]] < 2 || [llength [$n getGuides]]} continue
  set xs {}; set ys {}
  foreach it [$n getITerms] { set bb [[$it getInst] getBBox]; lappend xs [$bb xMin] [$bb xMax]; lappend ys [$bb yMin] [$bb yMax] }
  foreach bt [$n getBTerms] { set bb [$bt getBBox]; lappend xs [$bb xMin] [$bb xMax]; lappend ys [$bb yMin] [$bb yMax] }
  set x0 [expr {[lindex $gx 0]+$px*int(floor(([tcl::mathfunc::min {*}$xs]-[lindex $gx 0])/double($px)))}]
  set y0 [expr {[lindex $gy 0]+$py*int(floor(([tcl::mathfunc::min {*}$ys]-[lindex $gy 0])/double($py)))}]
  set x1 [expr {max($x0+$px, [lindex $gx 0]+$px*int(ceil(([tcl::mathfunc::max {*}$xs]-[lindex $gx 0])/double($px))))}]
  set y1 [expr {max($y0+$py, [lindex $gy 0]+$py*int(ceil(([tcl::mathfunc::max {*}$ys]-[lindex $gy 0])/double($py))))}]
  foreach l [list $l0 $l1] { odb::dbGuide_create $n $l $l [odb::new_Rect $x0 $y0 $x1 $y1] 0 }
  incr noguide
}
if {$noguide} { say "$noguide ripped nets had no guide: gcell-box guides added" }
detailed_route -droute_end_iter [env_or ER_END_ITER 64] -verbose 1 -output_drc $out/drt.rpt {*}[env_or ER_DRT_ARGS ""]
set drvs [drt::detailed_route_num_drvs]
set open {}
foreach n $rip { if {[llength [$n getITerms]] + [llength [$n getBTerms]] >= 2 && ([$n getWire] eq "NULL" || [$n getWire] eq "")} { lappend open [$n getName] } }
set lost 0; set changed 0
dict for {nm sig} $keep {
  set w [[$blk findNet $nm] getWire]
  if {$w eq "NULL" || $w eq ""} { incr lost } elseif {[list [$w length] [$w count]] ne $sig} { incr changed; if {[is_clock [$blk findNet $nm]]} { say "CLOCK wire changed: $nm" } }
}
set ant [check_antennas]
say "RESULT drvs $drvs nets [llength $rip] open [llength $open] kept_lost $lost kept_rerouted $changed antenna $ant"
if {[llength $open] || $lost} { error "ER unrouted nets after DRT" }
write_db $out/edited.odb
exit 0
