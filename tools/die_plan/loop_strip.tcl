# loop_strip.tcl (KVT-LOOPSTRIP 12-01): STRANDED REPEATER LOOPS.  repair_design never removes a buffer: when a later step moves the
# ends of a repaired net (stage balancer, dly_spread, hop-latch seats, DPL), the old chain stays behind and runs out to the old
# position and back (kv3_pve 4_cts: latch and flop 3 um apart, 800 um of buffers, -50.6 ps; kv3_hg 3_place: 397 um span, 1,074 um
# path).  This step looks only at setup paths that FAIL: a run of resizer repeaters between two non-repeater pins whose routed
# (pin-to-pin Manhattan) length is more than OT_LOOP_STRIP_EXCESS_UM longer than the direct distance of the two ends is removed
# (remove_buffers), and repair_design then buffers the straight net (only the nets of the stripped runs; every other net is
# dont_touch for that call).  The caller legalises (DPL follows both hooks).
# Never touched: clock nets, hold pads (hold* / u_hdly_ / u_hb names, HB masters), dont_touch instances / nets, FIRM / LOCKED /
# COVER cells, anything the resizer did not name (wire / place / split / rebuffer / max_length / max_cap / load_slew / fanout +
# number, BUF master): plan-seated and RTL cells are never candidates.  Optional macro guard (off by default): a run whose two L
# routes both cross more than OT_LOOP_STRIP_MACRO_UM of hard macro is kept.  The ECO verification below covers real detours; the
# 100 um guard kept 211 of 248 loops on kv3_hg 4_cts (final TT -261 against -188 ps) and 1,725 on kv3_pc_v1 (TNS -523k / -380k).
# Kits: installed for gen_phys LOOP_STRIP_DIES (qwen_kvsys, s81) or gen env OT_LOOP_STRIP=1.
# Env: OT_LOOP_STRIP (0 = off), OT_LOOP_STRIP_EXCESS_UM (200), OT_LOOP_STRIP_SLACK_PS (-42), OT_LOOP_STRIP_PATHS (20000),
# OT_LOOP_STRIP_MACRO_UM (0 = no macro guard), OT_LOOP_STRIP_REPAIR (1; 0 = remove only), OT_LOOP_STRIP_TOL_PS (1),
# OT_LOOP_STRIP_TRIALS (4).
# (gen env knobs, carried into config.mk: ::env(OT_LOOP_STRIP) ::env(OT_LOOP_STRIP_EXCESS_UM) ::env(OT_LOOP_STRIP_SLACK_PS)
# ::env(OT_LOOP_STRIP_PATHS) ::env(OT_LOOP_STRIP_MACRO_UM) ::env(OT_LOOP_STRIP_REPAIR) ::env(OT_LOOP_STRIP_TOL_PS) ::env(OT_LOOP_STRIP_TRIALS))
# Log: OT_LOOP_STRIP <tag>: failing_paths P loop_segments S buffers N removed R macro_detours_kept D ... wns A -> B
# Called by: face_flops_release.tcl hook end (PRE_DETAIL_PLACE, after every pass that moves cells) and tt_setup_repair.tcl (CTS
# stage, placement RC, before repair_design / repair_timing).
proc ls_env {n d} { if {[info exists ::env($n)] && [string trim $::env($n)] ne ""} { return [string trim $::env($n)] }; return $d }
proc ls_esc {n} { return [string map [list {[} {\[} {]} {\]} * {\*} ? {\?}] $n] }
# OpenSTA prints names without the escapes OpenDB keeps: try the raw name, then the bracket-escaped one
proc ls_find {obj method name} {
  set r [$obj $method $name]
  if {$r eq "NULL" || $r eq ""} { set r [$obj $method [string map [list {[} {\[} {]} {\]}] $name]] }
  return [expr {$r eq "" ? "NULL" : $r}]
}
proc ls_inst {blk name} { return [ls_find $blk findInst $name] }
# the resizer's own repeaters, by the last name component
proc ls_rsz_name {name} {
  set leaf [lindex [split $name /] end]
  if {[regexp {^hold|u_hdly_|u_hb} $leaf] || [regexp {u_hdly_} $name]} { return 0 }
  return [regexp {^(wire|place|split|rebuffer|max_length|max_cap|load_slew|fanout)[0-9]+$} $leaf]
}
# 1 = this instance may be removed
proc ls_strippable {inst} {
  if {![ls_rsz_name [$inst getName]]} { return 0 }
  if {![regexp {^BUF} [[$inst getMaster] getName]]} { return 0 }
  if {[$inst getPlacementStatus] in {FIRM LOCKED COVER}} { return 0 }
  if {[$inst isDoNotTouch]} { return 0 }
  foreach it [$inst getITerms] {
    set n [$it getNet]
    if {$n eq "NULL" || [$n getSigType] in {POWER GROUND}} continue
    if {[$n getSigType] ne "SIGNAL" || [$n isSpecial] || [$n isDoNotTouch]} { return 0 }
  }
  return 1
}
# length of segment (axis-parallel) inside the macro boxes
proc ls_cross {x1 y1 x2 y2 macros} {
  set l 0.0
  foreach m $macros {
    lassign $m a b c d
    if {$y1 == $y2} {
      if {$y1 > $b && $y1 < $d} { set l [expr {$l + max(0.0, min(max($x1,$x2), $c) - max(min($x1,$x2), $a))}] }
    } elseif {$x1 > $a && $x1 < $c} { set l [expr {$l + max(0.0, min(max($y1,$y2), $d) - max(min($y1,$y2), $b))}] }
  }
  return $l
}
# -> 1 when neither L route from a to b is clear of more than lim um of macro
proc ls_macro_detour {a b macros lim} {
  if {$lim <= 0} { return 0 }
  lassign $a ax ay; lassign $b bx by
  set hv [expr {[ls_cross $ax $ay $bx $ay $macros] + [ls_cross $bx $ay $bx $by $macros]}]
  set vh [expr {[ls_cross $ax $ay $ax $by $macros] + [ls_cross $ax $by $bx $by $macros]}]
  return [expr {min($hv, $vh) > $lim}]
}
# pts: path order, each {x y repeater(0/1) name}; -> list of {first_end second_end excess {repeater names}} for runs over the excess
proc ls_runs {pts excess} {
  set out {}; set a ""; set seg {}; set len 0.0; set prev ""
  foreach p $pts {
    lassign $p x y rep name
    if {$prev ne ""} { set len [expr {$len + abs($x - [lindex $prev 0]) + abs($y - [lindex $prev 1])}] }
    set prev $p
    if {$rep} { if {$name ni $seg} { lappend seg $name }; continue }
    if {$a ne "" && [llength $seg]} {
      set over [expr {$len - abs($x - [lindex $a 0]) - abs($y - [lindex $a 1])}]
      if {$over > $excess} { lappend out [list $a $p $over $seg] }
    }
    set a $p; set seg {}; set len 0.0
  }
  return $out
}
# one STA pin -> {x y repeater name term}; {} when it has no placed database terminal
proc ls_point {blk dbu pin} {
  set full [get_full_name $pin]
  set k [string last / $full]
  if {$k >= 0} {
    set inst [ls_inst $blk [string range $full 0 $k-1]]
    if {$inst ne "NULL"} {
      set b [$inst getBBox]
      set x [expr {([$b xMin] + [$b xMax]) / 2.0 / $dbu}]; set y [expr {([$b yMin] + [$b yMax]) / 2.0 / $dbu}]
      set term [ls_find $inst findITerm [string range $full $k+1 end]]
      if {[[$inst getMaster] isBlock] && $term ne "NULL"} {
        set tb [$term getBBox]
        set x [expr {([$tb xMin] + [$tb xMax]) / 2.0 / $dbu}]; set y [expr {([$tb yMin] + [$tb yMax]) / 2.0 / $dbu}]
      }
      return [list $x $y [ls_strippable $inst] [$inst getName] $term]
    }
  }
  set bt [ls_find $blk findBTerm $full]
  if {$bt eq "NULL"} { return {} }
  set b [$bt getBBox]
  return [list [expr {([$b xMin] + [$b xMax]) / 2.0 / $dbu}] [expr {([$b yMin] + [$b yMax]) / 2.0 / $dbu}] 0 $full $bt]
}
# failing setup endpoints now: dict endpoint pin name -> slack (ps)
proc ls_paths {} {
  return [find_timing_paths -path_delay max -group_path_count [ls_env OT_LOOP_STRIP_PATHS 20000] -unique_paths_to_endpoint \
            -slack_max [ls_env OT_LOOP_STRIP_SLACK_PS -42]]
}
proc ls_end_name {pe} { return [get_full_name [[$pe path] pin]] }
proc ls_end_slack {pe} { return [sta::time_sta_ui [$pe slack]] }
proc ls_slacks {} {
  set d [dict create]
  foreach pe [ls_paths] {
    set e [ls_end_name $pe]; set s [ls_end_slack $pe]
    if {![dict exists $d $e] || $s < [dict get $d $e]} { dict set d $e $s }
  }
  return $d
}
# -> {failing paths, loop runs, macro detours kept}; a run = {repeater names, end terminals, endpoints on its failing paths}
proc ls_select {blk} {
  set dbu [expr {double([$blk getDbUnitsPerMicron])}]
  set excess [ls_env OT_LOOP_STRIP_EXCESS_UM 200]
  set mlim [ls_env OT_LOOP_STRIP_MACRO_UM 0]
  set macros {}
  foreach i [$blk getInsts] {
    if {![[$i getMaster] isBlock]} continue
    set b [$i getBBox]
    lappend macros [list [expr {[$b xMin]/$dbu}] [expr {[$b yMin]/$dbu}] [expr {[$b xMax]/$dbu}] [expr {[$b yMax]/$dbu}]]
  }
  set runs [dict create]; set np 0; set nd 0
  foreach pe [ls_paths] {
    incr np
    set ep [ls_end_name $pe]
    set pts {}
    foreach pin [[$pe path] pins] { set p [ls_point $blk $dbu $pin]; if {[llength $p]} { lappend pts $p } }
    foreach run [ls_runs $pts $excess] {
      lassign $run a b over seg
      if {[ls_macro_detour [lrange $a 0 1] [lrange $b 0 1] $macros $mlim]} { incr nd; continue }
      set key [lsort $seg]
      if {![dict exists $runs $key]} {
        set ends {}
        foreach e [list $a $b] { if {[llength $e] > 4 && [lindex $e 4] ne "NULL"} { lappend ends [lindex $e 4] } }
        dict set runs $key [list $seg $ends [dict create]]
      }
      lassign [dict get $runs $key] s es eps
      dict set eps $ep [ls_end_slack $pe]
      dict set runs $key [list $s $es $eps]
    }
  }
  return [list $np [dict values $runs] $nd]
}
# remove exactly the named instances.  remove_buffers takes one name per argument and an EMPTY list removes EVERY buffer of the
# design (KV-CTSCRASH 11-30): every name is resolved first, nothing is called on an empty list, more gone than named is an error.
proc ls_remove {blk names} {
  set insts {}
  foreach n $names {
    set e [ls_esc $n]
    if {[llength [get_cells -quiet [list $e]]] == 1} { lappend insts $e }
  }
  if {![llength $insts]} { return 0 }
  set before [llength [$blk getInsts]]
  remove_buffers {*}$insts
  set gone [expr {$before - [llength [$blk getInsts]]}]
  if {$gone > [llength $insts]} { error "OT_LOOP_STRIP: $gone instances removed, only [llength $insts] named" }
  return $gone
}
# LOOPSTRIP-FIRM 12-25 (kv3_sys_c DPL-0033, 8 overlaps in 4 landing u_dsel): the preplace call runs AFTER the FIRM size lock and the overlap
# release of face_flops_release.tcl.  Its repair_design made seated INVx8 (0.54 um, seats 0.81 um apart) CKINVDCx20 in place; DPL cannot
# move a FIRM cell.  Every seated std cell the repair gave another master goes back to its own, inside the ECO, so the trial is judged
# with it; the nets stay bufferable (no dont_touch).  ot_loop_strip compares all seated cells once more at its end and stops on any
# difference in master, position or orientation (so no new overlap between two seated cells can come from this step).
# -> {inst name master x y orient} per seated std cell
proc ls_seated {blk} {
  set out {}
  foreach i [$blk getInsts] {
    if {[$i getPlacementStatus] ni {FIRM LOCKED}} continue
    set m [$i getMaster]
    if {![$m isBlock]} { lappend out [list $i [$i getName] $m {*}[$i getLocation] [$i getOrient]] }
  }
  return $out
}
# -> {inst name own_master wanted_master} per cell put back
proc ls_reseat {seated} {
  set back {}
  foreach e $seated {
    lassign $e i nm m
    set now [[$i getMaster] getName]
    if {$now eq [$m getName]} continue
    if {![$i swapMaster $m]} { error "OT_LOOP_STRIP: seated cell $nm cannot go back from $now to [$m getName]" }
    lappend back [list $i $nm [$m getName] $now]
  }
  return $back
}
proc ls_seat_check {tag seated} {
  set bad {}
  foreach e $seated {
    lassign $e i nm m x y o
    if {[[$i getMaster] getName] ne [$m getName] || [list {*}[$i getLocation]] ne [list $x $y] || [$i getOrient] ne $o} {
      lappend bad "$nm [$m getName] ($x $y $o) -> [[$i getMaster] getName] ([$i getLocation] [$i getOrient])"
    }
  }
  if {[llength $bad]} { error "OT_LOOP_STRIP $tag: [llength $bad] seated cells changed: [join [lrange $bad 0 7] {; }]" }
  puts "OT_LOOP_STRIP $tag: [llength $seated] seated cells unchanged (master, position, orientation)"
}
# the repair wanted another size for these cells and did not get it: names, sizes, and the slew / load violations left on their output nets
proc ls_reseat_report {tag back} {
  if {![llength $back]} return
  puts "OT_LOOP_STRIP $tag: [llength $back] seated cells keep their size against the repair's wish"
  set k 0
  foreach e $back {
    lassign $e i nm own want
    if {[incr k] > 40} { puts "OT_LOOP_STRIP_SEATED ... [expr {[llength $back] - 40}] more"; break }
    puts "OT_LOOP_STRIP_SEATED $nm $own (wanted $want)"
    foreach t [$i getITerms] {
      set n [$t getNet]
      if {![$t isOutputSignal] || $n eq "NULL"} continue
      if {[catch {report_check_types -violators -max_slew -max_capacitance -net [$n getName]} err]} { puts "OT_LOOP_STRIP_SEATED slew / load of [$n getName] not read: $err" }
    }
  }
}
# repair_design on the nets of the stripped runs' end pins only (every other net dont_touch for the call)
proc ls_repair {blk ends} {
  set keep [dict create]
  foreach t $ends {
    set n [$t getNet]
    if {$n eq "NULL" || [$n getSigType] ne "SIGNAL" || [$n isSpecial] || [$n isDoNotTouch]} continue
    dict set keep [$n getId] 1
  }
  if {![dict size $keep]} { return 0 }
  set mt [ls_env OT_PLACE_MAX_TRANSITION ""]
  if {[string is double -strict $mt] && $mt > 0} { set_max_transition $mt [current_design] }
  set args {}
  if {[ls_env CAP_MARGIN ""] ne ""} { lappend args -cap_margin [ls_env CAP_MARGIN ""] }
  if {[ls_env SLEW_MARGIN ""] ne ""} { lappend args -slew_margin [ls_env SLEW_MARGIN ""] }
  set masked {}
  foreach n [$blk getNets] { if {[dict exists $keep [$n getId]] || [$n isDoNotTouch]} continue; $n setDoNotTouch 1; lappend masked $n }
  set seated [ls_seated $blk]
  set rc [catch {estimate_parasitics -placement; repair_design {*}$args; set ::ls_back [ls_reseat $seated]; estimate_parasitics -placement} err opts]
  foreach n $masked { $n setDoNotTouch 0 }
  if {$rc} { return -options $opts $err }
  return [dict size $keep]
}
# runs whose failing endpoint reads worse than before the strip (now = ls_slacks; an endpoint no longer listed passes)
proc ls_offenders {runs now tol} {
  set bad {}; set k 0
  foreach r $runs {
    dict for {e s} [lindex $r 2] {
      if {[dict exists $now $e] && [dict get $now $e] < $s - $tol} { lappend bad $k; break }
    }
    incr k
  }
  return $bad
}
# -> 1 = the design as a whole is not worse: setup WNS and TNS, and (hold = 1) the min-delay slack is not pushed below
# min(its old value, 0).  a / b = {setup wns, setup tns, hold wns}
proc ls_not_worse {a b hold tol} {
  lassign $a w0 t0 h0; lassign $b w1 t1 h1
  if {$w1 < $w0 - $tol || $t1 < $t0 - $tol} { return 0 }
  if {$hold && $h1 < min($h0, 0.0) - $tol} { return 0 }
  return 1
}
proc ls_metrics {} { return [list [sta::worst_slack -max] [sta::total_negative_slack -max] [sta::worst_slack -min]] }
# strip + re-buffer the runs inside one database ECO -> {removed repaired_nets metrics offenders}; the ECO is left open
proc ls_trial {blk runs tol} {
  set names [dict create]; set ends {}
  foreach r $runs { foreach n [lindex $r 0] { dict set names $n 1 }; foreach e [lindex $r 1] { lappend ends $e } }
  set ::ls_back {}
  odb::dbDatabase_beginEco $blk
  set n [ls_remove $blk [dict keys $names]]
  set nets 0
  if {$n && [ls_env OT_LOOP_STRIP_REPAIR 1] ne "0"} { set nets [ls_repair $blk $ends] }
  estimate_parasitics -placement
  return [list $n $nets [ls_metrics] [ls_offenders $runs [ls_slacks] $tol]]
}
# VERIFY OR KEEP (KVT-PC-HSL: strip + repair_design alone moved kv3_pc_v1 from -412 to -3108 ps, nets left long): every trial is
# an ECO.  A run whose endpoint reads worse is given back its original repeaters (the ECO is undone, the trial repeated without
# it); a trial that leaves the design's setup WNS / TNS or hold worse is undone whole.  The database is changed
# only by a trial with no offender and nothing worse.  -> {removed repaired_nets runs_kept_original trials}
proc ls_apply {blk runs hold} {
  set tol [ls_env OT_LOOP_STRIP_TOL_PS 1.0]
  set max [ls_env OT_LOOP_STRIP_TRIALS 4]
  set base [ls_metrics]
  set back 0
  for {set k 1} {$k <= $max && [llength $runs]} {incr k} {
    if {[catch {ls_trial $blk $runs $tol} res]} {
      puts "OT_LOOP_STRIP WARNING trial $k failed, undone: $res"
      catch { odb::dbDatabase_undoEco $blk; estimate_parasitics -placement }
      return [list 0 0 [expr {$back + [llength $runs]}] $k]
    }
    lassign $res n nets now bad
    if {![llength $bad] && [ls_not_worse $base $now $hold $tol]} {
      odb::dbDatabase_endEco $blk
      return [list $n $nets $back $k]
    }
    odb::dbDatabase_undoEco $blk
    estimate_parasitics -placement
    puts [format "OT_LOOP_STRIP trial %d undone: %d of %d runs worse, wns %.2f tns %.2f hold %.2f (before %.2f %.2f %.2f)" \
            $k [llength $bad] [llength $runs] {*}$now {*}$base]
    if {![llength $bad]} { return [list 0 0 [expr {$back + [llength $runs]}] $k] }
    set keep {}; set i 0
    foreach r $runs { if {$i ni $bad} { lappend keep $r } else { incr back }; incr i }
    set runs $keep
  }
  return [list 0 0 [expr {$back + [llength $runs]}] [expr {$k - 1}]]
}
# -> number of repeaters removed
proc ot_loop_strip {tag} {
  if {[ls_env OT_LOOP_STRIP 1] eq "0"} { puts "OT_LOOP_STRIP $tag: off (OT_LOOP_STRIP=0)"; return 0 }
  set blk [ord::get_db_block]
  if {![llength [info commands odb::dbDatabase_undoEco]]} { puts "OT_LOOP_STRIP $tag WARNING no database ECO undo in this tool, DB unchanged"; return 0 }
  if {[catch {estimate_parasitics -placement; set m0 [ls_metrics]; set sel [ls_select $blk]} err]} {
    puts "OT_LOOP_STRIP $tag WARNING selection failed, DB unchanged: $err"
    return 0
  }
  lassign $sel np runs nd
  set seated [ls_seated $blk]
  lassign [ls_apply $blk $runs 1] n nets back trials
  set m1 [ls_metrics]
  puts [format "OT_LOOP_STRIP %s: failing_paths %d loop_segments %d removed %d runs_kept_original %d trials %d macro_detours_kept %d repaired_nets %d excess_um %s wns %.2f -> %.2f tns %.2f -> %.2f" \
          $tag $np [llength $runs] $n $back $trials $nd $nets [ls_env OT_LOOP_STRIP_EXCESS_UM 200] \
          [lindex $m0 0] [lindex $m1 0] [lindex $m0 1] [lindex $m1 1]]
  if {$n} { ls_reseat_report $tag $::ls_back }
  ls_seat_check $tag $seated
  return $n
}
