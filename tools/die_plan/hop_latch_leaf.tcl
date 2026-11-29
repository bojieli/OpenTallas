# LOCKUP-STATION-1130 (FABLE-CLOSURE-1515 (1)(2), OT_HOP_LATCH_LEAF=1): hop lockup latches ride their LAUNCH flop's clock
# LEAF.  clock_taps.tcl (PRE_CTS) parks every u_fl_* DLL/DHL latch it can trace to a launch flop (CLK disconnected) and
# lists "latch<TAB>launch" in /work/hop_latch_leaf.tsv, so the tap solve, the cap passes and TritonCTS see exactly the
# sinks of the kit without latches (t39 proof without parking: 26,592 latch pins on their launch taps, 10 taps over cap,
# clk_t6 15,062 sinks, CTS setup tns -400k vs -37k).  This POST_CTS step (cts_post.tcl, first, and again after
# leaf_affinity.tcl so a moved launch flop takes its latches along) connects each latch CLK to the net on its launch flop's
# CLK pin: launch -> latch shares the whole tree (CRPR to the leaf), latch -> capture keeps ~T/2 of hold.  The tap
# balance, leaf repeat and every later stage then see the latch loads.  Unless OT_HOP_LATCH_LEAF_SITE=keep, a latch
# placed more than OT_HOP_LATCH_LEAF_UM (default 20) from its launch flop moves next to it (the leaf wire stays short;
# the hop wire is on the latch -> capture leg, inside its T/2 window); the next legalisation places it.
# LOCKUP-STATION-R2 (t39 proof4): the resizer may swap a hop lockup latch (DLLx*) for a DFFLQx* falling-edge FLOP with the
# same pins (3_place: 988 of 28,649 u_fl_nl latches).  That is a function change LEC on 1_synth never sees, and the hop-latch
# passes skip the cell.  ot_latch_restore puts every u_fl_* / u_lk_nk_* cell that is not a latch back on a DLLx2 of its Vt
# (u_fx_* hop flops are flops by design and stay).  dont_touch is not used: ODB then refuses the CLK / D edits of CTS and repair.
proc ot_latch_restore {tag} {
  set blk [ord::get_db_block]; set db [ord::get_db]; set n 0; set miss 0
  foreach i [$blk getInsts] {
    set nm [$i getName]
    if {![regexp {(^|[./])(u_fl_|u_lk_nk_)} $nm] || [regexp {(^|[./])u_fx_} $nm]} continue
    set m [[$i getMaster] getName]
    if {[regexp {^(DLL|DHL)} $m] || ![regexp {^DFFL} $m]} continue
    set vt R; regexp {_75t_([RLS])$} $m -> vt
    set nm2 ""
    foreach lib [$db getLibs] { set c [$lib findMaster "DLLx2_ASAP7_75t_$vt"]; if {$c ne "NULL"} { set nm2 $c; break } }
    if {$nm2 eq "" || [catch {$i swapMaster $nm2}]} { incr miss; continue }
    incr n
  }
  puts "OT_LATCH_RESTORE $tag: $n lockup cell(s) swapped back from a flop to DLLx2, $miss failed"
}
proc hll_clk {inst} {
  foreach it [$inst getITerms] { if {[[$it getMTerm] getName] in {CLK CK}} { return $it } }
  return ""
}
# HOPLATCH-CAPTURE-SIDE (TOOL-STAGEBAL 11-29, FABLE-KV-PV-CLKRST Row F; kv3_pv classes 7-9, ~1,330 ends to -620 ps): a latch
# seated at its launch flop waits for its opening edge (T/2) and the whole hop wire lands on the latch -> capture leg (T/2 minus
# the latch delay: 336 ps against 440-840 ps of data on 320-580 um hops).  When the launch -> capture distance exceeds
# OT_HOP_LATCH_CAPTURE_UM (flow default 150 since the 11-29 A/B; 0 = off, the launch seat of LOCKUP-STATION-1130), the latch sits at the CAPTURE end instead and rides the capture flop's leaf (a macro capture:
# the leaf of the nearest flop, only with OT_HOP_LATCH_CAPTURE_MACRO=1): the long wire then runs launch -> latch with the full cycle up to the latch closing edge (time
# borrowing), the latch -> capture leg is a few um.  Hold: launch -> latch has the whole hop wire against the latch closing edge,
# latch -> capture keeps the half cycle.  A latch whose captures spread over more than OT_HOP_LATCH_CAPTURE_SPREAD_UM (default
# 150) from the chosen sink, or that only reaches output ports, keeps the launch seat.  The moved cells are legalised and their
# nets re-buffered (detailed_placement + repair_design, OT_HOP_LATCH_CAPTURE_REPAIR=0 skips) after the last pass.
proc hll_um {name def} { expr {[info exists ::env($name)] && [string trim $::env($name)] ne "" ? double($::env($name)) : $def} }
proc hll_isbuf {inst} { regexp {^(BUF|INV|HB)} [[$inst getMaster] getName] }
proc hll_out {inst} {
  foreach it [$inst getITerms] { if {[$it isOutputSignal] && [$it getNet] ne "NULL"} { return [$it getNet] } }
  return "NULL"
}
# -> list of {x y kind clknet} for the real loads behind net (through buffers/inverters); kind flop|macro|port
proc hll_sinks {net {depth 0}} {
  set out {}
  if {$net eq "NULL" || $depth > 12} { return $out }
  foreach it [$net getITerms] {
    if {![$it isInputSignal]} continue
    set i [$it getInst]
    if {[hll_isbuf $i]} { set out [concat $out [hll_sinks [hll_out $i] [expr {$depth + 1}]]]; continue }
    if {[catch {$it getAvgXY} xy] || [llength $xy] != 3 || ![lindex $xy 0]} { lassign [$i getLocation] x y } else { lassign $xy - x y }
    if {[[$i getMaster] isBlock]} { lappend out [list $x $y macro ""]; continue }
    set c [hll_clk $i]
    if {$c ne "" && [$c getNet] ne "NULL"} { lappend out [list $x $y flop [$c getNet]] } else { lappend out [list $x $y other ""] }
  }
  foreach b [$net getBTerms] {
    set bb [$b getBBox]
    lappend out [list [expr {([$bb xMin] + [$bb xMax]) / 2}] [expr {([$bb yMin] + [$bb yMax]) / 2}] port ""]
  }
  return $out
}
# nearest-flop clock net for a macro capture: 50 um bins of every non-latch register clock pin
proc hll_grid_build {} {
  set ::hll_grid [dict create]
  set ::hll_bin [expr {50.0 * [[ord::get_db_tech] getDbUnitsPerMicron]}]
  foreach i [[ord::get_db_block] getInsts] {
    if {[regexp {(^|[./])(u_fl_|u_lk_nk_)} [$i getName]] || [[$i getMaster] isBlock]} continue
    set c [hll_clk $i]
    if {$c eq "" || [$c getNet] eq "NULL"} continue
    lassign [$i getLocation] x y
    dict lappend ::hll_grid "[expr {int($x / $::hll_bin)}],[expr {int($y / $::hll_bin)}]" [list $x $y [$c getNet]]
  }
}
proc hll_near_clk {x y} {
  if {![info exists ::hll_grid]} { hll_grid_build }
  set bx [expr {int($x / $::hll_bin)}]; set by [expr {int($y / $::hll_bin)}]
  for {set r 0} {$r <= 8} {incr r} {
    set best ""; set bd 1e30
    for {set i [expr {$bx - $r}]} {$i <= $bx + $r} {incr i} {
      for {set j [expr {$by - $r}]} {$j <= $by + $r} {incr j} {
        if {[dict exists $::hll_grid "$i,$j"]} {
          foreach e [dict get $::hll_grid "$i,$j"] {
            set d [expr {abs([lindex $e 0] - $x) + abs([lindex $e 1] - $y)}]
            if {$d < $bd} { set bd $d; set best [lindex $e 2] }
          }
        }
      }
    }
    if {$best ne ""} { return $best }
  }
  return ""
}
# -> {} (keep the launch seat) or {x y clknet}: the capture seat of latch li launched by fi
proc hll_capture {li fi lim spread} {
  if {$lim <= 0} { return {} }
  set q "NULL"
  foreach it [$li getITerms] { if {[[$it getMTerm] getName] eq "Q"} { set q [$it getNet] } }
  set sk [lsearch -all -inline -not -index 2 [hll_sinks $q] port]
  set sk [lsearch -all -inline -not -index 2 $sk other]
  if {![llength $sk]} { return {} }
  set cx 0.0; set cy 0.0
  foreach s $sk { set cx [expr {$cx + [lindex $s 0]}]; set cy [expr {$cy + [lindex $s 1]}] }
  set cx [expr {$cx / [llength $sk]}]; set cy [expr {$cy / [llength $sk]}]
  set best ""; set bd 1e30
  foreach s $sk { set d [expr {abs([lindex $s 0] - $cx) + abs([lindex $s 1] - $cy)}]; if {$d < $bd} { set bd $d; set best $s } }
  lassign $best x y kind net
  foreach s $sk { if {abs([lindex $s 0] - $x) + abs([lindex $s 1] - $y) > $spread} { return {} } }
  lassign [$fi getLocation] fx fy
  if {abs($fx - $x) + abs($fy - $y) <= $lim} { return {} }
  # a macro capture stays at the launch seat unless OT_HOP_LATCH_CAPTURE_MACRO=1: the nearest flop leaf is not the core's
  # clock (kv3_hg_v1p5 A5t6 4_cts, u_lk_nk_head* -> head-core pins: 2,659 hold ends, WHS -1,270 ps with the nearest-leaf clock)
  if {$kind ne "flop"} {
    if {[hll_um OT_HOP_LATCH_CAPTURE_MACRO 0] == 0} { return {} }
    set net [hll_near_clk $x $y]
  }
  if {$net eq ""} { return {} }
  return [list $x $y $net]
}
proc hop_latch_leaf {tag} {
  set f /work/hop_latch_leaf.tsv
  ot_latch_restore leaf_$tag
  if {![file exists $f]} { puts "OT_HOP_LATCH_LEAF $tag: no $f"; return }
  set blk [ord::get_db_block]
  set dbu [[ord::get_db_tech] getDbUnitsPerMicron]
  set lim [expr {([info exists ::env(OT_HOP_LATCH_LEAF_UM)] ? $::env(OT_HOP_LATCH_LEAF_UM) : 20.0) * $dbu}]
  set keep [expr {[info exists ::env(OT_HOP_LATCH_LEAF_SITE)] && $::env(OT_HOP_LATCH_LEAF_SITE) eq "keep"}]
  set clim [expr {[hll_um OT_HOP_LATCH_CAPTURE_UM 150.0] * $dbu}]
  set cspread [expr {[hll_um OT_HOP_LATCH_CAPTURE_SPREAD_UM 150.0] * $dbu}]
  catch {unset ::hll_grid}
  set n 0; set same 0; set miss 0; set moved 0; set cap 0; set capmoved 0
  set h [open $f]
  while {[gets $h l] >= 0} {
    lassign [split $l "\t"] ln fn
    set li [$blk findInst $ln]; set fi [$blk findInst $fn]
    if {$li eq "NULL" || $fi eq "NULL"} { incr miss; continue }
    set lc [hll_clk $li]; set fc [hll_clk $fi]
    if {$lc eq "" || $fc eq "" || [$fc getNet] eq "NULL"} { incr miss; continue }
    set net [$fc getNet]
    set cs [expr {$keep ? {} : [hll_capture $li $fi $clim $cspread]}]
    if {[llength $cs]} {
      lassign $cs cx cy net
      incr cap
      if {[$lc getNet] ne $net} { if {[$lc getNet] ne "NULL"} { $lc disconnect }; $lc connect $net; incr n } else { incr same }
      if {[$li getPlacementStatus] ni {FIRM LOCKED COVER}} {
        lassign [$li getLocation] lx ly
        if {abs($cx - $lx) + abs($cy - $ly) > $lim} {
          $li setLocation [expr {int($cx)}] [expr {int($cy)}]
          $li setPlacementStatus PLACED
          incr capmoved
        }
      }
      continue
    }
    if {[$lc getNet] ne "NULL" && [$lc getNet] eq $net} { incr same; continue }
    if {[$lc getNet] ne "NULL"} { $lc disconnect }
    $lc connect $net
    incr n
    if {!$keep && [$li getPlacementStatus] ni {FIRM LOCKED COVER}} {
      lassign [$fi getLocation] fx fy; lassign [$li getLocation] lx ly
      if {abs($fx - $lx) + abs($fy - $ly) > $lim} {
        $li setLocation [expr {$fx + [[$fi getMaster] getWidth]}] $fy
        $li setPlacementStatus PLACED
        incr moved
      }
    }
  }
  close $h
  puts "OT_HOP_LATCH_LEAF $tag: $n latch(es) re-hung, $same already there, $moved moved next to the launch flop, $cap at the capture end (launch -> capture > [expr {$clim / $dbu}] um; $capmoved moved), $miss not found"
  if {$capmoved || ($moved && [info exists ::env(OT_HOP_LATCH_LEAF_DPL)] && $::env(OT_HOP_LATCH_LEAF_DPL) eq "1")} {
    if {[catch {detailed_placement} e]} { puts "OT_HOP_LATCH_LEAF $tag: detailed_placement failed: $e" }
  }
  # HOPLATCH-CAPTURE-SIDE: capture seats (moved hop D nets) take the same repair.
  # C-LOCKUP-NET-UNREPAIRED (KV-SYSC 11-29): moving a latch next to its launch flop stretches its Q net to the capture pin (cl42
  # 4_cts: mean Q-net HPWL 194 -> 297 um, 2,917 of 7,450 over 300 um, 1,240 over 320 ps slew, DLLx1/x2 driver, 1 load), AFTER the
  # only signal repair_design of the flow (3_4_place_resized); CTS repairs clock nets only, so those nets keep a 0.5-2.4 ns slew.
  # Re-run the place-stage repair_design once, after the LAST latch pass (not the first: tap/leaf passes still move cells),
  # then legalise (the moved latches and the new buffers).  OT_HOP_LATCH_LEAF_REPAIR=0 restores the old kit.
  # every pass counts: the first pass (cts) moves the latches, the after_leaf_affinity pass usually finds them in place
  if {![info exists ::hll_moved_all]} { set ::hll_moved_all 0 }
  incr ::hll_moved_all [expr {$moved + $capmoved}]
  if {($::hll_moved_all || $cap) && $tag eq "after_leaf_affinity" && (![info exists ::env(OT_HOP_LATCH_LEAF_REPAIR)] || $::env(OT_HOP_LATCH_LEAF_REPAIR) ne "0")} {
    set ot_mt [expr {[info exists ::env(OT_PLACE_MAX_TRANSITION)] ? $::env(OT_PLACE_MAX_TRANSITION) : 320}]
    set_max_transition $ot_mt [current_design]
    estimate_parasitics -placement
    repair_design -verbose -cap_margin 20 -slew_margin 50
    detailed_placement
    estimate_parasitics -placement
    puts "OT_HOP_LATCH_LEAF $tag: repair_design after $::hll_moved_all latch move(s) over the passes ($cap at the capture end), max_transition $ot_mt, legalised"
  }
}
