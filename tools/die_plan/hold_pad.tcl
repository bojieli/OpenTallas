# HOLD-PAD-FLOW 11-24 (OWNER/COORD: "hold repair keeps stalling").  PLANNED HOLD PAD: the FF hold debt of every endpoint is a
# measured number, so the pad is computed, not searched.  repair_timing -hold searches one buffer at a time per endpoint and
# re-times between moves; on a kit with tens of thousands of reg-to-reg violators at the family margin it stalls:
#   QC 11-24: 8 kits (slw_hc2/hc3, slw_st_b_v1/v2, sle_st_b_v2) sat 2.5 h at "iteration 0" of the 40 ps rr pass
#     (slw_hc3: 61,420 endpoints, no progress row in 2 h, NOPROG-TABLE 08:45);
#   HEAD hd_tile re-sign 11-24: repair_timing -hold added 1 buffer per pass with no gain (u_eB/fault -> flt_q[4]); the
#     planned pad (HEAD-TILE-RESIGN, 542 HB4xp67 at 329 capture registers, n = ceil((margin - slack) / 37 ps)) closed it in
#     one pass: FF hold -72.31 -> +1.11, TT setup +12.06 unchanged.
# Method, per endpoint (one pass; the caller may call it again on the residual):
#   1. every hold path end below `margin` in the CURRENT hold context (the caller's exceptions apply), worst first;
#      only standard-cell sequential data pins (no port, no macro pin, no async set/reset pin, no clock net);
#   2. n = ceil((margin - slack) / OT_HOLD_PAD_FF_PS) pad cells (default HB4xp67, 37 ps FF each), at most OT_HOLD_PAD_MAX_PER_END (4);
#   3. TT SETUP HEADROOM: the same endpoint's worst setup slack s_tt (the TT scene of a two-scene session; else the only scene)
#      must keep s_tt - n * OT_HOLD_PAD_TT_PS (60 ps, HB4xp67 TT at small load) >= OT_HOLD_PAD_SETUP_FLOOR (0 ps): n is cut to
#      the headroom, an endpoint with none is left to the in-flow repair (counted setup_blocked);
#   4. insert the n cells in front of that one load pin (insert_buffer -load_pins: no other sink of the net moves), at the
#      register's site; the caller legalizes (detailed_placement).
# At most `budget` cells per call (0 = OT_HOLD_PAD_MAX_CELLS, default max(2000, 5 % of the instances)), worst endpoints first.
# Writes <dir>/hold_pad_<tag>.tsv (endpoint, hold slack, TT setup slack, cells) and one summary line; returns the cell count.
# Standalone use (route-keeping ECOs): source hold_pad.tcl; ot_hold_pad eco 20 ; then legalize + incremental route.
# ABUT-NET (S81-COL-SEAMPAD): ends on nets connected by abutting macro pins (or dont_touch) are never padded
if {![llength [info procs ot_abut_net]] && [file isfile [file join [file dirname [info script]] abut_nets.tcl]]} {
  source [file join [file dirname [info script]] abut_nets.tcl]
}
proc ot_hp_untouchable {net} {
  if {$net eq "NULL"} { return 0 }
  if {![catch {$net isDoNotTouch} d] && [string is true -strict $d]} { return 1 }
  expr {[llength [info procs ot_abut_net]] && [ot_abut_on] && [ot_abut_net $net]}
}
proc ot_hp_env {k d} { expr {[info exists ::env($k)] && [string is double -strict $::env($k)] ? $::env($k) : $d} }
# KV-HOLD-STRUCT 11-25: OPT-IN scope of the family-margin pad (OT_HOLD_PAD_SCOPE=zlxt; default off = every end below the margin).
# Keeps an end only when its worst hold path is (a) ZERO-LOGIC: the D net is driven by a register through buffers / inverters only
# (<= 6 hops), or (b) CROSS-TAP: launch and capture register clock-pin early arrivals differ by more than OT_HOLD_PAD_XT_PS (15).
# A same-tap pair with real logic between the registers is dropped (counted scope_dropped): it keeps the base margin of the other
# passes.  Any lookup that fails keeps the end (counted scope_unk): the scope never pads less than it can prove.
proc ot_hp_zero_logic {it} {
  set net [$it getNet]
  for {set hop 0} {$hop < 6} {incr hop} {
    set drv ""
    foreach t [$net getITerms] { if {[$t isOutputSignal]} { set drv $t; break } }
    if {$drv eq ""} { return unk }
    set di [$drv getInst]; set m [$di getMaster]
    if {[$m isSequential]} { return zl }
    if {[$m isBlock]} { return unk }
    set nin 0; set inet ""
    foreach t [$di getITerms] { if {[$t isInputSignal]} { incr nin; set inet [$t getNet] } }
    if {$nin != 1 || $inet eq "" || $inet eq "NULL"} { return logic }
    set net $inet
  }
  return logic
}
proc ot_hp_clk_arr {pin} {
  set n [get_full_name $pin]
  set c [regsub {/[A-Za-z0-9_]+$} $n {/CLK}]
  set cp [get_pins -quiet $c]
  if {![llength $cp]} { return "" }
  if {[catch {set a [get_property $cp arrival_min_rise]}] || $a eq "" || [string match *INF* $a]} { return "" }
  return $a
}
proc ot_hp_scope_keep {it launch pin} {
  set z [ot_hp_zero_logic $it]
  if {$z eq "zl"} { return keep }
  if {$z eq "unk"} { return unk }
  if {[catch {
    set a [ot_hp_clk_arr $launch]; set b [ot_hp_clk_arr $pin]
  }]} { return unk }
  if {$a eq "" || $b eq ""} { return unk }
  return [expr {abs($a - $b) > [ot_hp_env OT_HOLD_PAD_XT_PS 15.0] ? "keep" : "drop"}]
}
# HOLD-OUT-GROUP: input pin of the single-input buffer that alone drives output port `name` ("" = no such buffer, clock or dont_touch net)
proc ot_hp_out_load {blk name} {
  set bt [$blk findBTerm $name]
  if {$bt eq "NULL" || [$bt getIoType] ne "OUTPUT"} { return "" }
  set net [$bt getNet]
  if {$net eq "NULL" || [$net getSigType] eq "CLOCK" || [llength [$net getBTerms]] != 1} { return "" }
  set drv {}
  foreach it [$net getITerms] { if {[$it isOutputSignal]} { lappend drv $it } else { return "" } }
  if {[llength $drv] != 1} { return "" }
  set inst [[lindex $drv 0] getInst]
  if {[[$inst getMaster] isBlock] || [[$inst getMaster] isSequential] || [$inst isDoNotTouch]} { return "" }
  set in {}
  foreach it [$inst getITerms] { if {[[$it getMTerm] getIoType] eq "INPUT" && [[$it getMTerm] getSigType] eq "SIGNAL"} { lappend in $it } }
  if {[llength $in] != 1} { return "" }
  set in [lindex $in 0]; set n [$in getNet]
  if {$n eq "NULL" || [$n getSigType] eq "CLOCK" || [ot_hp_untouchable $n]} { return "" }
  return $in
}
# HOLD-OUT-GROUP: step (um, OT_HOLD_PAD_OUT_STEP, default 6) from the die edge nearest to output port `name` towards the inside
proc ot_hp_inward {blk name} {
  set st [ot_hp_env OT_HOLD_PAD_OUT_STEP 6.0]; set d [$blk getDieArea]; set b [[$blk findBTerm $name] getBBox]
  set best {}
  foreach {gap dx dy} [list [expr {[$b xMin] - [$d xMin]}] $st 0 [expr {[$d xMax] - [$b xMax]}] -$st 0 [expr {[$b yMin] - [$d yMin]}] 0 $st [expr {[$d yMax] - [$b yMax]}] 0 -$st] {
    if {$best eq "" || $gap < [lindex $best 0]} { set best [list $gap $dx $dy] }
  }
  return [lrange $best 1 2]
}
# HOLD-OUT-GROUP margin word: a plain number is the FF slack; "T@vclk" / "T@fclk_port" asks for an arrival at the ports at least T ps after the
# virtual clock / after the early arrival of that forwarded clock at its own port, turned into a slack with this session's own output contract.
proc ot_hp_out_margin {word ports} {
  if {![regexp {^([^@]+)@(.+)$} $word -> t ref]} { return $word }
  if {$ref eq "vclk"} {
    if {![info exists ::env(OT_VCLK_FF)] || ![string is double -strict $::env(OT_VCLK_FF)]} { error "$word: OT_VCLK_FF missing" }
    set a $::env(OT_VCLK_FF)
  } else {
    set bt [[ord::get_db_block] findBTerm $ref]
    if {$bt eq "NULL"} { error "$word: no port $ref" }
    set drv {}
    foreach it [[$bt getNet] getITerms] { if {[$it isOutputSignal]} { lappend drv $it } }
    if {[llength $drv] != 1} { error "$word: [llength $drv] drivers" }
    set it [lindex $drv 0]
    set a [get_property [get_pins "[[$it getInst] getName]/[[$it getMTerm] getName]"] arrival_min_rise]
    if {![string is double -strict $a]} { error "$word: no clock arrival ($a)" }
  }
  # slack - data arrival = -(required time) of a port.  One margin serves the whole group only when all its ports share that number.
  set lo ""; set hi ""; set np 0
  foreach pe [find_timing_paths -path_delay min -to $ports -group_path_count 1000000 -endpoint_path_count 1] {
    set r [expr {[get_property $pe slack] - [$pe data_arrival_time] * 1e12}]; set n [get_full_name [get_property $pe endpoint]]; incr np
    if {$lo eq "" || $r < [lindex $lo 0]} { set lo [list $r $n] }
    if {$hi eq "" || $r > [lindex $hi 0]} { set hi [list $r $n] }
  }
  if {!$np} { error "$word: no constrained path" }
  if {[lindex $hi 0] - [lindex $lo 0] > 0.5} {
    error [format "%s: required times differ, %s %.1f ps and %s %.1f ps: name these ports in separate groups" $word [lindex $hi 1] [expr {-[lindex $hi 0]}] [lindex $lo 1] [expr {-[lindex $lo 0]}]]
  }
  set m [expr {$t + $a + [lindex $lo 0]}]
  puts [format "OT_PREGRT_FF_HOLD out margin %s: clock %.1f -> slack margin %.1f (%d paths, %d ports)" $word $a $m $np [llength $ports]]
  return [format %.2f $m]
}
proc ot_hold_pad {tag margin {budget 0} {dir ""}} {
  set cell [expr {[info exists ::env(OT_HOLD_PAD_CELL)] && $::env(OT_HOLD_PAD_CELL) ne "" ? $::env(OT_HOLD_PAD_CELL) : "HB4xp67_ASAP7_75t_R"}]
  set ff_ps [ot_hp_env OT_HOLD_PAD_FF_PS 37.0]
  set tt_ps [ot_hp_env OT_HOLD_PAD_TT_PS 60.0]
  set floor [ot_hp_env OT_HOLD_PAD_SETUP_FLOOR 0.0]
  set maxn [expr {int([ot_hp_env OT_HOLD_PAD_MAX_PER_END 4])}]
  set blk [ord::get_db_block]
  if {$budget <= 0} {
    set budget [expr {int([ot_hp_env OT_HOLD_PAD_MAX_CELLS [expr {max(2000, int(ceil(0.05 * [llength [$blk getInsts]])))}]])}]
  }
  if {$dir eq ""} { set dir [expr {[info exists ::env(RESULTS_DIR)] && [file isdirectory $::env(RESULTS_DIR)] ? $::env(RESULTS_DIR) : [file dirname [file normalize [info script]]]}] }
  set lc [get_lib_cells -quiet */$cell]
  if {![llength $lc]} { error "OT_HOLD_PAD no library cell $cell" }
  unset_dont_use $lc
  set t0 [clock seconds]
  set async [dict create]
  foreach p [all_registers -async_pins] { dict set async [get_full_name $p] 1 }
  # 1. hold ends below the margin, worst first
  set ends {}; set skip 0; set abut 0; set scope [expr {[info exists ::env(OT_HOLD_PAD_SCOPE)] && $::env(OT_HOLD_PAD_SCOPE) eq "zlxt"}]; set sdrop 0; set sunk 0
  # HOLD-PORT-GROUP: ::ot_hp_from (a port list set by the caller) limits the pass to paths launched at these inputs
  set hp_from [expr {[info exists ::ot_hp_from] && [llength $::ot_hp_from] ? [list -from $::ot_hp_from] : {}}]
  # HOLD-OUT-GROUP: ::ot_hp_to (an output port list) limits the pass to paths captured outside the block at these ports; the pad sits in front of
  # the port's own output buffer, so the port keeps its driver
  set hp_out [expr {[info exists ::ot_hp_to] && [llength $::ot_hp_to]}]; set hp_load [dict create]
  if {$hp_out} { set hp_from [list -to $::ot_hp_to] }
  foreach pe [find_timing_paths -path_delay min {*}$hp_from -group_path_count 3000000 -endpoint_path_count 1 -slack_max [expr {$margin - 1e-3}]] {
    set s [get_property $pe slack]
    set pin [get_property $pe endpoint]
    if {[dict exists $async [get_full_name $pin]]} { incr skip; continue }
    if {$hp_out} {
      set hp_n [get_full_name $pin]; set hp_ld [ot_hp_out_load $blk $hp_n]
      if {$hp_ld eq ""} { incr skip; continue }
      dict set hp_load $hp_n $hp_ld
      lappend ends [list $s $pin $hp_ld $hp_n]
      continue
    }
    set it [sta::sta_to_db_pin $pin]
    if {$it eq "NULL" || $it eq ""} { incr skip; continue }
    set inst [$it getInst]; set m [$inst getMaster]
    # S1-HOLD-BLOCK 12-01: a hold end on a hard-macro INPUT signal pin (e.g. col_h9_r1 u_view u_c -> u_ha cross-tap pairs, 381 ends
    # -18 ps that the reg-only filter skipped as nonreg) is padded like a flop D pin; OT_HOLD_PAD_BLOCK=0 restores the old skip.
    set blkend 0
    if {[$m isBlock] && [ot_hp_env OT_HOLD_PAD_BLOCK 1] != 0 && [[$it getMTerm] getIoType] eq "INPUT" && [[$it getMTerm] getSigType] eq "SIGNAL"} { set blkend 1 }
    if {(!$blkend && ([$m isBlock] || ![$m isSequential])) || [$it getNet] eq "NULL" || [[$it getNet] getSigType] eq "CLOCK"} { incr skip; continue }
    if {[ot_hp_untouchable [$it getNet]]} { incr abut; continue }
    set mt [$it getMTerm]
    if {[$mt getSigType] in {RESET SCAN CLOCK} || [regexp {^(SETN|RESETN|SN|RN|SET|RESET|CLR|PRE)$} [$mt getName]]} { incr skip; continue }
    set end [list $s $pin $it [get_full_name $pin]]
    if {$scope} {
      set launch ""
      catch {set launch [get_property $pe startpoint]}
      lappend end $launch
    }
    lappend ends $end
  }
  if {$scope} {
    # Pin arrival queries can invalidate the timing search's PathEnd objects.
    # Finish copying slack and pins before doing any of the scope queries.
    set scoped {}
    foreach end $ends {
      lassign $end s pin it name launch
      set sk [expr {[catch {ot_hp_scope_keep $it $launch $pin} sv] ? "unk" : $sv}]
      if {$sk eq "drop"} { incr sdrop; continue }
      if {$sk eq "unk"} { incr sunk }
      lappend scoped $end
    }
    set ends $scoped
  }
  set ends [lsort -real -index 0 $ends]
  # 3. TT setup slack of the same endpoints (one query; unconstrained setup = unlimited headroom)
  set tts [dict create]
  if {[llength $ends]} {
    if {[catch {
      set pins {}; foreach e $ends { lappend pins [lindex $e 1] }
      for {set i 0} {$i < [llength $pins]} {incr i 20000} {
        foreach pe [find_timing_paths -path_delay max -to [lrange $pins $i [expr {$i + 19999}]] -group_path_count 3000000 -endpoint_path_count 1] {
          dict set tts [get_full_name [get_property $pe endpoint]] [get_property $pe slack]
        }
      }
    } err]} {
      # no per-endpoint setup: every endpoint gets the design's worst setup slack as its headroom (conservative)
      set w [sta::time_sta_ui [sta::worst_slack_cmd max]]
      puts "OT_HOLD_PAD $tag per-endpoint setup unavailable ([lindex [split $err \n] 0]): headroom = design setup wns $w"
      foreach e $ends { dict set tts [lindex $e 3] $w }
    }
  }
  # 2 + 4. plan and insert
  set tot 0; set k 0; set blocked 0; set cut 0; set clamped 0; set over 0
  set fp [open [file join $dir hold_pad_${tag}.tsv] w]
  puts $fp "endpoint\thold_slack_ps\ttt_setup_slack_ps\tcells\tnote"
  foreach e $ends {
    lassign $e s pin it en
    set n [expr {int(ceil(($margin - $s) / $ff_ps))}]
    set note ""
    if {$n > $maxn} { set n $maxn; incr clamped; set note "clamped $maxn" }
    set st [expr {[dict exists $tts $en] ? [dict get $tts $en] : "inf"}]
    if {![string is double -strict $st] || $st > 1e6} { set st inf }
    if {$st ne "inf"} {
      set nh [expr {int(floor(($st - $floor) / $tt_ps))}]
      if {$nh < $n} { set n [expr {max(0, $nh)}]; if {$n == 0} { incr blocked; set note "setup_blocked" } else { incr cut; set note "setup_cut" } }
    }
    if {$n > 0 && $tot + $n > $budget} { incr over; set n 0; set note "budget" }
    puts $fp "$en\t[format %.2f $s]\t$st\t$n\t$note"
    if {$n <= 0} continue
    set loc [[$it getInst] getLocation]
    # a macro pin pads next to the PIN, not at the macro origin (S1-HOLD-BLOCK)
    if {[[[$it getInst] getMaster] isBlock]} { catch { set bb [$it getBBox]; set loc [list [expr {([$bb xMin] + [$bb xMax]) / 2}] [expr {([$bb yMin] + [$bb yMax]) / 2}]] } }
    set xy [list [ord::dbu_to_microns [lindex $loc 0]] [ord::dbu_to_microns [lindex $loc 1]]]
    if {$hp_out} { set pin [get_pins "[[$it getInst] getName]/[[$it getMTerm] getName]"]; set hp_dir [ot_hp_inward $blk $en]; set hp_xy $xy }
    for {set j 0} {$j < $n} {incr j} {
      # HOLD-OUT-GROUP: cell j sits (n-1-j) steps further into the block than the output buffer, so a wide bus does not pile up in the edge row
      if {$hp_out} { set xy [list [expr {[lindex $hp_xy 0] + [lindex $hp_dir 0] * ($n - 1 - $j)}] [expr {[lindex $hp_xy 1] + [lindex $hp_dir 1] * ($n - 1 - $j)}]] }
      insert_buffer -buffer_cell $cell -load_pins [list $pin] -location $xy -buffer_name hold_pad_${tag}_${k}_$j
      incr tot
    }
    incr k
  }
  close $fp
  puts [format "OT_HOLD_PAD %s margin %.1f ends %d padded %d cells %d (%s %.0f ps FF / %.0f ps TT, floor %.1f) setup_blocked %d setup_cut %d clamped %d over_budget %d (budget %d) skipped_nonreg %d secs %d" \
    $tag $margin [llength $ends] $k $tot $cell $ff_ps $tt_ps $floor $blocked $cut $clamped $over $budget $skip [expr {[clock seconds] - $t0}]]
  puts "OT_HOLD_PAD $tag skipped_abut $abut (abutted / dont_touch nets: no pad)"
  if {$scope} { puts "OT_HOLD_PAD $tag scope zlxt: scope_dropped $sdrop scope_unk $sunk kept [llength $ends]" } else { puts "OT_HOLD_PAD $tag scope none: every end below the margin kept [llength $ends]" }
  return $tot
}
