# PHYSLOOP DRC-RES: marker-seeded rip-up + incremental re-route on a routed database (the eco2 DRC-seeded step without the timing
# phases, so it needs only the ODB).  ER_MODE: facts (shapes/kinds under each marker), nets (rip the nets the markers name),
# box (also every signal net with a wire within ER_MARGIN_UM of a marker), move (box + shift the unfixed std cells there),
# plant (control: short one net's segment onto another).  Clock, supply and special nets are never ripped.
proc env_or {k d} { expr {[info exists ::env($k)] && $::env($k) ne "" ? $::env($k) : $d} }
proc say {args} { puts "ER [join $args]"; flush stdout }
set libs [env_or ER_LIBS ""]; set sdc [env_or ER_SDC ""]
set freeze [expr {$::env(ER_MODE) ni {facts plant} && $libs ne "" && $sdc ne ""}]
if {$freeze} { foreach f $libs { read_liberty $f } }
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
set frozen [dict create]
proc is_clock {n} {
  if {[dict exists $::frozen [$n getName]]} { return 1 }
  if {[$n getSigType] eq "CLOCK" || [regexp {^clknet} [$n getName]]} { return 1 }
  foreach it [$n getITerms] { if {[[$it getMTerm] getSigType] eq "CLOCK"} { return 1 } }
  return 0
}
# ER_THAW: clock nets that are NOT frozen and may be ripped / re-routed (a clone flop added a clock pin to a routed leaf net: the open pin cannot be routed on a FIXED net)
set thaw [dict create]
if {[env_or ER_THAW ""] ne ""} {
  set fh [open $::env(ER_THAW)]
  foreach l [split [read $fh] "\n"] { set l [string trim $l]; if {$l ne "" && [string index $l 0] ne "#"} { dict set thaw $l 1 } }
  close $fh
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
# centre-line segments of a routed wire widened to the layer width (dbWireShapeItr has no Tcl binding): calls
# "script layer x0 y0 x1 y1" per segment (a via point is a zero-length segment); script returns 1 to stop
proc wire_walk {w script} {
  set dec [odb::dbWireDecoder]
  $dec begin $w
  set prev ""; set layer ""
  # Defense in depth: unrecognized ops are rejected below instead of silently looping;
  # this additionally bounds any other way a wire's decode could fail to reach
  # END_DECODE. A correctness trip-wire, not a build/sim budget -- see the rationale in
  # tools/die_plan/clk_freeze.tcl's ot_clk_wire_ops. [$w length] self-calibrates the cap
  # to this wire's own already-materialized size (not a guessed global constant);
  # OT_WIRE_DECODE_MAX_OPS is shared by every odb::dbWireDecoder loop in this tool family.
  set max_ops [expr {[info exists ::env(OT_WIRE_DECODE_MAX_OPS)] ? $::env(OT_WIRE_DECODE_MAX_OPS) : max(1000, [$w length] + 16)}]
  set iters 0
  while {1} {
    incr iters
    if {$iters > $max_ops} {
      error "ER wire_walk did not reach END_DECODE after $max_ops ops; stuck decode loop"
    }
    set op [$dec next]
    if {$op == $odb::dbWireDecoder_END_DECODE} { return 0 }
    if {$op == $odb::dbWireDecoder_PATH || $op == $odb::dbWireDecoder_JUNCTION || $op == $odb::dbWireDecoder_SHORT || $op == $odb::dbWireDecoder_VWIRE} {
      set layer [$dec getLayer]; set prev ""
    } elseif {$op == $odb::dbWireDecoder_POINT || $op == $odb::dbWireDecoder_POINT_EXT} {
      lassign [$dec getPoint] x y
      set q [expr {$prev eq "" ? [list $x $y] : $prev}]
      lassign $q px py
      set h [expr {[$layer getWidth] / 2}]
      if {[uplevel 1 $script [list $layer [expr {min($px,$x)-$h}] [expr {min($py,$y)-$h}] [expr {max($px,$x)+$h}] [expr {max($py,$y)+$h}]]]} { return 1 }
      set prev [list $x $y]
    } elseif {$op == $odb::dbWireDecoder_VIA || $op == $odb::dbWireDecoder_TECH_VIA} {
      set layer [$dec getLayer]
    } elseif {$op ni {8 9 10 11}} {
      # anything other than RECT(8)/ITERM(9)/BTERM(10)/RULE(11) here is an unrecognized op
      error "ER wire_walk unrecognized wire decode op $op"
    }
  }
}
# ER-TRACKS BEGIN (STACK-TOOLS 12-12, QC tile databases: DRT-0406 "No vertical tracks found in (x0, x1) for layer M13"): a guide whose
# extent across the layer's preferred direction is narrower than the track pitch and holds no track makes DRT stop in track assignment
# (QC-GLUE t46_12: 569 nm windows on M13, pitch 720 nm).  Every such guide is widened to take in the nearest track of its layer.
# tracks of one layer in its preferred direction: list of {org count step} (dbu)
proc er_track_patterns {blk layer} {
  set g [$blk findTrackGrid $layer]
  if {$g eq "NULL" || $g eq ""} { return {} }
  set vert [expr {[$layer getDirection] eq "VERTICAL"}]
  set np [expr {$vert ? [$g getNumGridPatternsX] : [$g getNumGridPatternsY]}]
  set out {}
  for {set i 0} {$i < $np} {incr i} {
    lassign [expr {$vert ? [$g getGridPatternX $i] : [$g getGridPatternY $i]}] org cnt step
    if {$step > 0 && $cnt > 0} { lappend out [list $org $cnt $step] }
  }
  return $out
}
# window [lo, hi] -> {1 {}} when a track lies inside, else {0 nearest_track} ({0 {}} when the layer has no tracks)
proc er_track_in_window {pats lo hi} {
  set best {}; set bd 1e30
  foreach p $pats {
    lassign $p org cnt step
    set k [expr {int(ceil(double($lo - $org) / $step))}]
    foreach kk [list [expr {$k - 1}] $k] {
      if {$kk < 0} { set kk 0 }
      if {$kk >= $cnt} { set kk [expr {$cnt - 1}] }
      set t [expr {$org + $kk * $step}]
      if {$t >= $lo && $t <= $hi} { return [list 1 {}] }
      set d [expr {$t < $lo ? $lo - $t : $t - $hi}]
      if {$d < $bd} { set bd $d; set best $t }
    }
  }
  return [list 0 $best]
}
# widens the track-less guides of every net -> count
proc er_widen_trackless_guides {blk} {
  set n 0; array set pats {}
  foreach net [$blk getNets] {
    foreach g [$net getGuides] {
      set layer [$g getLayer]; set ln [$layer getName]
      if {![info exists pats($ln)]} { set pats($ln) [er_track_patterns $blk $layer] }
      if {![llength $pats($ln)]} continue
      set b [$g getBox]
      if {[$layer getDirection] eq "VERTICAL"} { set lo [$b xMin]; set hi [$b xMax] } else { set lo [$b yMin]; set hi [$b yMax] }
      lassign [er_track_in_window $pats($ln) $lo $hi] has t
      if {$has || $t eq ""} continue
      set lo [expr {min($lo, $t - 1)}]; set hi [expr {max($hi, $t + 1)}]
      if {[$layer getDirection] eq "VERTICAL"} { set r [odb::new_Rect $lo [$b yMin] $hi [$b yMax]] } else { set r [odb::new_Rect [$b xMin] $lo [$b xMax] $hi] }
      if {[catch {odb::dbGuide_create $net $layer [$g getViaLayer] $r [$g isCongested]; odb::dbGuide_destroy $g} err]} {
        puts "ER-TRACKS: cannot widen a guide on $ln: $err"; continue
      }
      incr n
    }
  }
  return $n
}
# ER-TRACKS END
proc in_boxes {boxes layer x0 y0 x1 y1} {
  foreach b $boxes {
    if {$x1 >= [lindex $b 0] && $x0 <= [lindex $b 2] && $y1 >= [lindex $b 1] && $y0 <= [lindex $b 3]} { return 1 }
  }
  return 0
}
# nets with a wire inside any marker box grown by margin (all layers: the blocker may sit one layer away)
proc box_nets {marks margin} {
  set boxes {}
  foreach m $marks {
    lassign $m ly x0 y0 x1 y1
    lappend boxes [list [expr {int(($x0-$margin)*$::dbu)}] [expr {int(($y0-$margin)*$::dbu)}] [expr {int(($x1+$margin)*$::dbu)}] [expr {int(($y1+$margin)*$::dbu)}]]
  }
  set res {}
  foreach n [$::blk getNets] {
    if {[is_pg $n]} continue
    set w [$n getWire]; if {$w eq "NULL" || $w eq ""} continue
    if {[wire_walk $w [list in_boxes $boxes]]} { lappend res $n }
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
  # control: append to net B a copy of one M3 segment of net A (a short by construction)
  proc first_m3 {layer x0 y0 x1 y1} {
    if {[$layer getName] ne "M3"} { return 0 }
    if {$x1-$x0 > 4*($y1-$y0)} { set ::seg [list H $x0 $y0 $x1 $y1] } elseif {$y1-$y0 > 4*($x1-$x0)} { set ::seg [list V $x0 $y0 $x1 $y1] } else { return 0 }
    set ::seg_layer $layer
    return 1
  }
  set a ""; set b ""
  foreach n [$blk getNets] {
    if {[is_pg $n] || [is_clock $n]} continue
    set w [$n getWire]; if {$w eq "NULL" || $w eq ""} continue
    if {$a eq ""} { if {[wire_walk $w first_m3]} { set a $n }; continue }
    set b $n; break
  }
  lassign $seg dir x0 y0 x1 y1
  set enc [odb::dbWireEncoder]
  $enc append [$b getWire]
  $enc newPath $seg_layer ROUTED
  if {$dir eq "H"} { set h [expr {($y1-$y0)/2}]; set cy [expr {$y0+$h}]; $enc addPoint [expr {$x0+$h}] $cy; $enc addPoint [expr {$x1-$h}] $cy } else {
    set h [expr {($x1-$x0)/2}]; set cx [expr {$x0+$h}]; $enc addPoint $cx [expr {$y0+$h}]; $enc addPoint $cx [expr {$y1-$h}] }
  $enc end
  say "planted M3 segment of net [$a getName] onto net [$b getName] box [expr {$x0*1.0/$dbu}] [expr {$y0*1.0/$dbu}] [expr {$x1*1.0/$dbu}] [expr {$y1*1.0/$dbu}]"
  write_db $out/edited.odb
  exit 0
}

# the routed clock network is locked (FIXED wires) through the incremental route and the router's own DRC repair: with the
# kit's libraries + SDC by the shared FLOW-CLKFREEZE census (as eco2), without them every net this file calls a clock
if {$freeze} {
  read_sdc $sdc
  source $out/clk_freeze.tcl
  ot_clk_freeze $out
  foreach nm $::ot_clk_frozen_nets { dict set frozen $nm 1 }
  # ER_THAW with the STA census: the thawed clock nets leave the frozen list (the freeze assert would restore their pre-ECO wire) and lose dont-touch
  foreach nm [dict keys $thaw] {
    set i [lsearch -exact $::ot_clk_frozen_nets $nm]
    if {$i >= 0} { set ::ot_clk_frozen_nets [lreplace $::ot_clk_frozen_nets $i $i] }
    set tn [$blk findNet $nm]; if {$tn ne "NULL"} { $tn setDoNotTouch 0; say "clock net thawed: $nm" }
  }
} else {
  source $out/clk_freeze.tcl
  set ::ot_clk_frozen 1; set ::ot_clk_frozen_nets {}
  foreach n [$blk getNets] {
    if {[is_pg $n] || ![is_clock $n]} continue
    if {[dict exists $thaw [$n getName]]} { say "clock net thawed: [$n getName]"; continue }
    set w [$n getWire]; if {$w eq "NULL" || $w eq ""} continue
    ot_clk_fix_wire $n; $n setDoNotTouch 1; lappend ::ot_clk_frozen_nets [$n getName]
  }
}
say "clock freeze: [llength $::ot_clk_frozen_nets] routed clock nets FIXED ([expr {$freeze ? {STA census} : {name/type census: no libs/SDC}}])"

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
# last rung only (ER_RIP_MARKER_CLOCK=1): a clock net that a marker itself names may be re-routed (a marker against a supply or against the
# clock wire's own fixed shape has no other net to move); every other clock net stays frozen and the result is timed again at sign-off
set unclk [env_or ER_RIP_MARKER_CLOCK 0]
set marked [dict create]
if {$unclk} { foreach m $marks { foreach n [marker_nets $m] { dict set marked [$n getName] 1 } } }
foreach n $cand {
  set nm [$n getName]
  if {[dict exists $seen $nm]} continue
  dict set seen $nm 1
  if {[is_pg $n]} continue
  if {[is_clock $n] && ![dict exists $thaw $nm]} {
    if {!$unclk || ![dict exists $marked $nm]} { incr kept_clk; say "clock net kept: $nm"; continue }
    set i [lsearch -exact $::ot_clk_frozen_nets $nm]
    if {$i >= 0} { set ::ot_clk_frozen_nets [lreplace $::ot_clk_frozen_nets $i $i] }
    $n setDoNotTouch 0
    say "CLOCK NET RE-ROUTED: $nm"
  }
  lappend rip $n
}
set extra_rip 0
if {[env_or ER_RIPNETS ""] ne ""} {
  set fh [open $::env(ER_RIPNETS)]
  foreach nm [split [read $fh] "\n"] {
    set nm [string trim $nm]
    if {$nm eq "" || [string index $nm 0] eq "#" || [dict exists $seen $nm]} continue
    set n [find_net $nm]
    if {$n eq ""} { say "rip-nets: no net $nm"; continue }
    if {[is_pg $n] || ([is_clock $n] && ![dict exists $thaw $nm])} { say "rip-nets: $nm is a supply / clock net: kept"; continue }
    dict set seen $nm 1; lappend rip $n; incr extra_rip
  }
  close $fh
}
say "rip [llength $rip] signal nets (mode $mode margin $margin), $kept_clk clock nets kept, $extra_rip from rip-nets"
if {![llength $rip]} { say "RESULT drvs NONE nets 0 (nothing rippable)"; exit 0 }
set keep [dict create]
foreach n [$blk getNets] {
  if {[is_pg $n] || [dict exists $seen [$n getName]]} continue
  set w [$n getWire]; if {$w ne "NULL" && $w ne ""} { dict set keep [$n getName] [list [$w length] [$w count]] }
}
foreach n $rip { set w [$n getWire]; if {$w ne "NULL" && $w ne ""} { odb::dbWire_destroy $w } }
set keepout_obs {}
if {[env_or ER_KEEPOUTS ""] ne ""} {
  set top [string range [env_or ER_KEEPOUT_TOP M9] 1 end]
  set bot [string range [env_or ER_KEEPOUT_BOTTOM M1] 1 end]
  set fh [open $::env(ER_KEEPOUTS)]
  foreach ln [split [read $fh] "\n"] {
    set f [regexp -all -inline {\S+} $ln]
    if {[llength $f] < 4 || ![string is double -strict [lindex $f 0]] || ![string is double -strict [lindex $f 1]] || ![string is double -strict [lindex $f 2]] || ![string is double -strict [lindex $f 3]]} continue
    lassign $f kx0 ky0 kx1 ky1
    for {set li $bot} {$li <= $top} {incr li} {
      set kl [[ord::get_db_tech] findLayer M$li]
      if {$kl eq "NULL"} continue
      lappend keepout_obs [odb::dbObstruction_create $blk $kl [expr {int(round($kx0*$dbu))}] [expr {int(round($ky0*$dbu))}] [expr {int(round($kx1*$dbu))}] [expr {int(round($ky1*$dbu))}]]
    }
  }
  close $fh
  say "keepouts: [llength $keepout_obs] obstructions (M$bot..M$top) during the incremental route"
}
if {[env_or ER_FASTROUTE_TCL ""] ne ""} { source $::env(ER_FASTROUTE_TCL) } else { set_routing_layers -signal [env_or ER_MIN_LAYER M2]-[env_or ER_MAX_LAYER M7] }
# The rip list already holds exact dbNets. STA pattern lookup can drop escaped bus-bit names.
foreach n $rip { grt::add_net_to_route $n }
# S81-LEAF-OVF F5: a block routed with the die pad keepout (block property OT_PAD_KEEPOUT_ROUTE) gets it again for this GRT / DRT and
# loses it before edited.odb is written (tools/die_plan/pad_keepout.tcl ot_pad_eco_begin / _end); any other block: no-op
# pad_keepout.tcl from ER_PAD_KEEPOUT_TCL, else beside this file (eco_reroute.py copies it to /out), else the kit's /work copy, else the tree
foreach c [list [env_or ER_PAD_KEEPOUT_TCL ""] [file join [file dirname [info script]] pad_keepout.tcl] /work/pad_keepout.tcl \
               [file join [file dirname [info script]] .. .. die_plan pad_keepout.tcl]] {
  if {$c ne "" && [file exists $c]} { unset -nocomplain ::ot_pad_keepout_version; source $c
    if {[info exists ::ot_pad_keepout_version] && $::ot_pad_keepout_version >= 2} break }   ;# review-177 M1: an older copy -> next candidate
}
# review-177 M1: a pad_keepout.tcl counts only at ::ot_pad_keepout_version >= 2 (its ot_pad_eco_end drops tagged leftovers); an older copy
# (a kit's /work copy from #168: begin / end without the drop) is treated like a missing file, so the fallback below decides.
proc ot_pad_eco_file_ok {} {
  expr {[info exists ::ot_pad_keepout_version] && $::ot_pad_keepout_version >= 2 && [llength [info procs ot_pad_eco_begin]] && [llength [info procs ot_pad_eco_end]]}
}
# S81-LEAF-OVF N3 (same proc in hold_eco.tcl, eco2_session.tcl, eco_drt_guard.tcl, eco_reroute.tcl): no pad_keepout.tcl reachable.
# FAIL CLOSED: a block that wants the keepout (OT_PAD_KEEPOUT_ROUTE) or already holds tagged keepouts is refused at begin, before
# anything is routed or written.  OT_PAD_ECO=0 re-routes without it and removes the tagged leftovers by property (pure OpenDB), so no
# output carries them; at end any tagged leftover is removed the same way.  A block with neither: nothing happens.
proc ot_pad_eco_nofile {step tag} {
  if {[info commands odb::dbIntProperty_find] eq ""} { return 0 }
  set b [ord::get_db_block]
  set tagged {}
  foreach o [$b getObstructions] { if {[odb::dbIntProperty_find $o OT_PAD_KEEPOUT] ne "NULL"} { lappend tagged $o } }
  set off [expr {[info exists ::env(OT_PAD_ECO)] && $::env(OT_PAD_ECO) ne "" && !$::env(OT_PAD_ECO)}]
  if {$step eq "begin" && !$off && ([llength $tagged] || [odb::dbIntProperty_find $b OT_PAD_KEEPOUT_ROUTE] ne "NULL")} {
    error "OT_PAD_ECO REFUSED ($tag): the block wants the die pad keepout (OT_PAD_KEEPOUT_ROUTE, [llength $tagged] tagged obstructions) but no pad_keepout.tcl is reachable: nothing routed or written (OT_PAD_ECO=0 re-routes without it)"
  }
  foreach o $tagged { odb::dbObstruction_destroy $o }
  if {[llength $tagged]} { puts "OT_PAD_ECO $tag: [llength $tagged] tagged pad keepouts removed (no pad_keepout.tcl)" }
  return [llength $tagged]
}
if {[ot_pad_eco_file_ok]} { ot_pad_eco_begin eco_reroute } else { ot_pad_eco_nofile begin eco_reroute }
global_route -allow_congestion -verbose
ot_clk_freeze_assert er_grt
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
# ECO-SHORT 12-05: FIXED clock wires -> stop before DRT's first NEARDRC iteration (clk_freeze.tcl ot_drt_fixed_end_iter)
set er_end [env_or ER_END_ITER 64]
if {[llength [info procs ot_drt_fixed_end_iter]]} { set er_end [ot_drt_fixed_end_iter $er_end] }
# ER-TRACKS: no guide may be narrower than a track pitch (DRT-0406)
set er_widened [er_widen_trackless_guides $blk]
if {$er_widened} { say "ER-TRACKS: $er_widened guides held no track of their layer and were widened to the nearest track" }
detailed_route -droute_end_iter $er_end -verbose 1 -output_drc $out/drt.rpt {*}[env_or ER_DRT_ARGS ""]
ot_clk_freeze_assert er_drt
set drvs [drt::detailed_route_num_drvs]
foreach o $keepout_obs { odb::dbObstruction_destroy $o }
if {[llength $keepout_obs]} { say "keepouts removed ([llength $keepout_obs])" }
if {[ot_pad_eco_file_ok]} { ot_pad_eco_end eco_reroute } else { ot_pad_eco_nofile end eco_reroute }
set open {}
foreach n $rip { if {[llength [$n getITerms]] + [llength [$n getBTerms]] >= 2 && ([$n getWire] eq "NULL" || [$n getWire] eq "")} { lappend open [$n getName] } }
set lost 0; set changed 0
dict for {nm sig} $keep {
  set w [[$blk findNet $nm] getWire]
  if {$w eq "NULL" || $w eq ""} { incr lost } elseif {[list [$w length] [$w count]] ne $sig} { incr changed }
}
set ant [check_antennas]
say "RESULT drvs $drvs nets [llength $rip] open [llength $open] kept_lost $lost kept_rerouted $changed antenna $ant"
if {[llength $open] || $lost} { error "ER unrouted nets after DRT" }
write_db $out/edited.odb
exit 0
