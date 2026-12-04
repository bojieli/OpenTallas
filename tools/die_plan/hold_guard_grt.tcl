# HOLD-SAMELEAF-1 (S81 rc35, 11-23): a kit generated with OT_HOLD_SAME_LEAF = 1 carries hold_same_leaf.tcl; every GRT / route hold
# repair above the base margin then keeps same-clock-leaf capture registers at the base margin (see that file).  Otherwise inert.
if {[info exists ::env(OT_HOLD_SAME_LEAF)] && $::env(OT_HOLD_SAME_LEAF) eq "1" &&
    [file exists [file join [file dirname [file normalize [info script]]] hold_same_leaf.tcl]]} {
  source [file join [file dirname [file normalize [info script]]] hold_same_leaf.tcl]
  if {[pg_sl_install]} { puts "OT_HOLD_SAME_LEAF installed (GRT / route hold repairs above the base margin)" }
}
# HOLD-GUARD-GRT (FLOW-23 2026-11-02): progress/time bound for the single-mode GRT hold repair.
# CLASS [CHECKED 11-02 22:3x, docker scan of running kits on epyc2/intel1/intel2]: gen_phys type kits (dpkit-*) and the
# other single-mode kit runners call ORFS repair_timing_helper with NO hold progress limit (the hold-stall guard in
# tools/orfs_hold_mm.tcl, ot_repair_timing, is installed only in two-mode OT_HOLD_MM kits).  S81 slice_station kits sat
# 27-47 h in 5_1_grt hold repair with WNS frozen (t40/t24 since 11-01 07:39 UTC, t18/t8/t22 since 11-02); the s81_cl
# flow canary 26360778f hung 44 h at iteration 11050 (WNS -55.1 flat, TNS -183 -> -36 ns, 21k buffers, ~4 it/min).
# Rule (same intent as the two-mode guard, no margin/corner/constraint/acceptance change): a GRT repair_timing call that
# includes hold runs setup exactly as before, then hold in buffer-capped chunks (-max_buffer_percent, ~OT_HOLD_CHUNK_S
# = 900 s each, adaptive); it stops when hold reaches the requested margin, when hold is >= 0 and a chunk gains < 1 ps,
# when one OT_HOLD_STALL_WINDOW_S (3600 s) of repair gains < 1 ps WNS and < OT_HOLD_MIN_GAIN_PCT (2) % TNS, after
# OT_HOLD_MAX_HOURS (3) h, when a chunk adds no buffer, or when a chunk ends below its cap (the native repair finished:
# the guard never runs longer than the unchunked call would).  The residue goes to route / sign-off / post-route hold ECO
# (owner: late-stage iteration).  The call's own total budget (-max_buffer_percent, else 20 %) is kept.
# Inert when OT_HOLD_GUARD=0, when the orfs_hold_mm two-mode guard (ot_repair_timing) is present, or for setup-only calls.
if {[llength [info procs ::repair_timing_helper]] && ![llength [info procs ::ot_hg_rth_orig]] &&
    ![llength [info commands ot_repair_timing]] &&
    (![info exists ::env(OT_HOLD_MM)] || $::env(OT_HOLD_MM) ne "1") &&
    (![info exists ::env(OT_HOLD_GUARD)] || $::env(OT_HOLD_GUARD) ne "0")} {
  rename ::repair_timing_helper ::ot_hg_rth_orig
  # QC-HOLD-CHASE 11-25 (COORD re-ruling 11-25: OPT-IN, default OFF = the 11-18 early stops; the chase cost 1-1.5 h per kit for +1..+2 ps and the post-route hold ECO closes hold): OT_HOLD_CHASE_MARGIN=1 makes the guard keep repairing until hold ws >= the margin.  The early stops at 0 violators
  # (OT_HOLD_ZERO_VIOL_STOP), at ws >= 10 ps (OT_HOLD_DONE_STOP) and the gain<1 ps stall below the margin (OT_HOLD_STALL_MIN_WS = margin) were ending kits at ws +7..+14 ps vs margin 40
  # (cbf_q00_s2 and the intel1 QC kits), and routed zero-logic seams then lost 0.1-43 ps.  The window stall (OT_HOLD_STALL_WINDOW_S without gain), the setup guard and the
  # total buffer budget still end a chase.  The default (unset or 0) keeps the 11-18 early stops (each OT_HOLD_*_STOP / OT_HOLD_STALL_MIN_WS env still overrides).
  set ::ot_hg_stop_dflt 1; set ::ot_hg_stall_dflt 0.0
  if {[info exists ::env(OT_HOLD_CHASE_MARGIN)] && $::env(OT_HOLD_CHASE_MARGIN) eq "1"} { set ::ot_hg_stop_dflt 0; set ::ot_hg_stall_dflt "margin" }
  proc ::ot_hg_num {k d} { expr {[info exists ::env($k)] && [string is double -strict $::env($k)] ? $::env($k) : $d} }
  proc ::ot_hg_stats {} {
    set w [worst_slack -min]
    set t [total_negative_slack -min]
    set n -1; catch { set n [sta::endpoint_violation_count min] }
    return [list $w $t $n]
  }
  # FLOW-GRT-RESID 11-21 (COORD, FAM-KV-HUB hroot: the FF-only GRT step repaired setup in the FF overlay for hours, flat at -478 on a path that met TT at +176.84; FF setup is
  # not a gate).  The FF-only session (OT_VCLK_CORNER=ff, run after the TT GRT pass that already repaired setup) is the HOLD repair: its setup half is ADVISORY.
  # OT_FF_SETUP_MODE = skip (default: the setup repair of that session is not run, one OT_FF_SETUP_ADVISORY line) | cap (run it with -max_passes OT_FF_SETUP_MAX_PASSES,
  # default 100) | full (old behaviour).  Outside the ff session nothing changes.  The slack is still reported; sign-off reads TT setup.
  proc ::ot_ffs_mode {} {
    if {![info exists ::env(OT_VCLK_CORNER)] || $::env(OT_VCLK_CORNER) ne "ff"} { return full }
    if {[info exists ::env(OT_FF_SETUP_MODE)] && $::env(OT_FF_SETUP_MODE) in {skip cap full}} { return $::env(OT_FF_SETUP_MODE) }
    return skip
  }
  # -> {run extra-args}: run 0/1, extra args for the setup call
  proc ::ot_ffs_plan {} {
    set m [::ot_ffs_mode]
    if {$m eq "skip"} { puts "OT_FF_SETUP_ADVISORY: FF-only session, setup repair skipped (TT setup was repaired by the TT pass; FF setup is not a gate; OT_FF_SETUP_MODE=full restores it)"; return [list 0 {}] }
    if {$m eq "cap"} {
      set n 100; if {[info exists ::env(OT_FF_SETUP_MAX_PASSES)] && [string is integer -strict $::env(OT_FF_SETUP_MAX_PASSES)]} { set n $::env(OT_FF_SETUP_MAX_PASSES) }
      puts "OT_FF_SETUP_ADVISORY: FF-only session, setup repair capped at -max_passes $n"
      return [list 1 [list -max_passes $n]]
    }
    return [list 1 {}]
  }
  proc ::ot_hg_strip {args_in flag {val 0}} {
    set out {}
    for {set i 0} {$i < [llength $args_in]} {incr i} {
      if {[lindex $args_in $i] eq $flag} { if {$val} { incr i }; continue }
      lappend out [lindex $args_in $i]
    }
    return $out
  }
  proc ::repair_timing_helper {args} {
    set has_s [expr {[lsearch -exact $args -setup] >= 0}]
    set has_h [expr {[lsearch -exact $args -hold] >= 0}]
    if {$has_s && !$has_h} {
      lassign [::ot_ffs_plan] ffs_run ffs_x
      if {!$ffs_run} { return }
      return [::ot_hg_rth_orig {*}$args {*}$ffs_x]
    }
    set tot 20.0
    set j [lsearch -exact $args -max_buffer_percent]; if {$j >= 0} { set tot [lindex $args [expr {$j + 1}]] }
    set base [::ot_hg_strip [::ot_hg_strip [::ot_hg_strip $args -setup] -hold] -max_buffer_percent 1]
    if {!$has_h || $has_s} {
      lassign [::ot_ffs_plan] ffs_run ffs_x
      if {$ffs_run} { ::ot_hg_rth_orig {*}$base -setup -max_buffer_percent $tot {*}$ffs_x }
    }
    set hm [::ot_hg_num HOLD_SLACK_MARGIN 0.0]
    set j [lsearch -exact $args -hold_margin]; if {$j >= 0} { set hm [lindex $args [expr {$j + 1}]] }
    if {[catch {set prev [::ot_hg_stats]} msg]} {
      puts "OT_HOLD_GUARD_GRT: hold stats unavailable ($msg); unguarded hold repair"
      return [::ot_hg_rth_orig {*}$base -hold -max_buffer_percent $tot]
    }
    set block [ord::get_db_block]
    set inst0 [llength [$block getInsts]]
    set cs [::ot_hg_num OT_HOLD_CHUNK_S 900]
    set bmin [::ot_hg_num OT_HOLD_CHUNK_BUF_MIN 200]
    set bmax [expr {max(2000.0, [::ot_hg_num OT_HOLD_CHUNK_BUF_PCT 1.0] * $inst0 / 100.0)}]
    set win [::ot_hg_num OT_HOLD_STALL_WINDOW_S 3600]
    set mingain [::ot_hg_num OT_HOLD_MIN_GAIN_PCT 2.0]
    set maxs [expr {[::ot_hg_num OT_HOLD_MAX_HOURS 3.0] * 3600}]
    # HOLD-CHUNK-1 11-18 (FABLE-PD-QC-1240 R4): the first chunk is OT_HOLD_CHUNK_BUF_MIN (200) buffers, not 0.25 % of the instances (1,100-1,350):
    # at 3-5 buffers/min that chunk took 1 h on hc and 4 h+ on sc, and hold was already >= 0 after ~280 buffers, so the "ws >= 0 and gain < 1 ps"
    # stop could not act.  OT_HOLD_FIRST_CHUNK_PCT (default 0) restores a percent-of-instances first chunk.
    set nb [expr {max($bmin, [::ot_hg_num OT_HOLD_FIRST_CHUNK_PCT 0.0] * $inst0 / 100.0)}]
    set t0 [clock seconds]; set wt $t0; set wstat $prev; set capped 0
    # HOLD-MARGIN-FAMILY 11-17: setup guard of the raised reg-to-reg target.  OT_HOLD_SETUP_GUARD_PS (config.mk, family kits) = floor G: the repair
    # stops when the worst setup slack falls below min(setup before the repair, G).  Unset = no check (kits without a family value).
    set sg ""; if {[info exists ::env(OT_HOLD_SETUP_GUARD_PS)] && [string is double -strict $::env(OT_HOLD_SETUP_GUARD_PS)]} { set sg $::env(OT_HOLD_SETUP_GUARD_PS) }
    set sg0 ""; if {$sg ne ""} { if {[catch {set sg0 [worst_slack -max]}]} { set sg "" } }
    puts [format "OT_HOLD_GUARD_GRT start: hold ws %.2f tns %.1f viol %d, margin %g, %d instances, budget %g %%" \
      {*}$prev $hm $inst0 $tot]
    for {set k 1} {1} {incr k} {
      if {[lindex $prev 0] >= $hm} { break }
      # HOLD-DONE-1122 (COORD: QC HCST kits re-entered this guard once per outer repair chunk, each time at hold ws +32..+38 and 0 violators, and ran one more
      # 200-buffer chunk of 1300-2200 s toward the 40 ps margin; the gate is internal FF hold >= 0): once a chunk has run in this session, a call that finds
      # 0 violators and ws >= OT_HOLD_DONE_WS (10 ps) runs no chunk.  OT_HOLD_DONE_STOP=0 restores the chase; a negative count (unreadable) never stops.
      # HOLDFLOW-1203: the HOLD-ZERO-VIOL stop below ends a session at 0 violators; a later outer call must not restart the
      # same chase.  KV pv_v1: ws +3.5 (< DONE_WS), 0 violators, two more 200-buffer chunks of 2860 / 3309 s each for +0.00 ps.
      lassign $prev pw pt pv
      if {[::ot_hg_num OT_HOLD_DONE_STOP $::ot_hg_stop_dflt] != 0 && [info exists ::ot_hg_chunks_run] && $::ot_hg_chunks_run >= 1 && $pv == 0 &&
          ($pw >= [::ot_hg_num OT_HOLD_DONE_WS 10.0] || ($pw >= 0 && [::ot_hg_num OT_HOLD_ZERO_VIOL_STOP $::ot_hg_stop_dflt] != 0))} {
        puts [format "OT_HOLD_DONE: hold ws %.2f >= %g ps with 0 violators after %d earlier chunk(s); no further margin chunk" $pw [expr {$pw >= [::ot_hg_num OT_HOLD_DONE_WS 10.0] ? [::ot_hg_num OT_HOLD_DONE_WS 10.0] : 0}] $::ot_hg_chunks_run]
        break
      }
      set inst [llength [$block getInsts]]
      set left [expr {$tot * $inst0 / 100.0 - ($inst - $inst0)}]
      if {$left < 1} { puts "OT_HOLD_GUARD_GRT: total buffer budget $tot % used, stop"; break }
      set nb [expr {min($nb, $left)}]
      set pct [format %.6f [expr {100.0 * max($nb, 1.0) / $inst}]]
      set tc [clock seconds]
      set hit 0
      # QC-HOLD-STRUCT 11-25: the "[ERROR RSZ-0060] Max buffer count reached." that follows in the log is THIS chunk's own -max_buffer_percent cap (caught below, not a failure,
      # and not the reason a kit ends with residual hold: FABLE-RC-QC misread it; cbf_q00_s2 chunk 1 = +200 buffers in 3440 s at 0 violators).  Say so in the log.
      puts [format "OT_HOLD_GUARD_GRT chunk %d: cap %.0f buffers (%.6f %%); an RSZ-0060 line below is this cap, not a failure" $k $nb $pct]
      if {[catch {::ot_hg_rth_orig {*}$base -hold -max_buffer_percent $pct} err opts]} {
        if {![regexp {RSZ-0060|Max buffer count} $err]} { return -options $opts $err }
        set capped 1; set hit 1
      }
      set cur [::ot_hg_stats]
      incr ::ot_hg_chunks_run
      set added [expr {[llength [$block getInsts]] - $inst}]
      set dt [expr {max(1, [clock seconds] - $tc)}]
      set dw [expr {[lindex $cur 0] - [lindex $prev 0]}]
      lassign $cur cw ct cv
      puts [format "OT_HOLD_GUARD_GRT chunk %d: hold ws %.2f (%+.2f) tns %.1f viol %d, +%d buffers (cap %.0f), %d s" \
        $k $cw $dw $ct $cv $added $nb $dt]
      set prev $cur
      if {$sg ne ""} {
        if {![catch {set sgw [worst_slack -max]}] && $sgw < [expr {min($sg0, $sg) - 0.5}]} {
          puts [format "OT_HOLD_SETUP_GUARD stop: worst setup %.2f < min(before %.2f, floor %g); hold ws %.2f" $sgw $sg0 $sg [lindex $cur 0]]
          break
        }
      }
      if {[lindex $cur 0] >= $hm} { break }
      # HOLD-ZERO-VIOL 11-18 (FABLE-CLOSURE 1935 lever 3): at least 20 live kits kept adding chunks at 0 violators (+0.2 .. +2.7 ps each; slw_sc_v1 14.5 h).
      # No endpoint is below 0 any more: the repair has done its job, the margin chase stops.  OT_HOLD_ZERO_VIOL_STOP=0 restores the chase.  (n = -1: count unavailable, no stop.)
      if {$cv == 0 && [::ot_hg_num OT_HOLD_ZERO_VIOL_STOP $::ot_hg_stop_dflt] != 0} { puts "OT_HOLD_GUARD_GRT: 0 hold violators (ws $cw >= 0), margin chase stops"; break }
      # HOLD-STALL-30 11-18 (FABLE-CLOSURE-STRATEGY 1320, COORD): stall stop floor OT_HOLD_STALL_MIN_WS, default 0 (the old behaviour; the 30 ps default of 944c7e336d1 was withdrawn by FABLE-CLOSURE-STRATEGY 1530; live kits gain only 2-3 ps per chunk, the routed tail is clock-leaf arrival, and hold closes in the post-route ECO).  A 30 ps floor would have been needed for:
      # sle_hc0__cl38badc56 stopped at +6.56 vs the 40 ps target and route then cost 28 ps of hold (routed internal FF hold -21.57 on 152 ends).
      if {[lindex $cur 0] >= [expr {[info exists ::env(OT_HOLD_STALL_MIN_WS)] && [string is double -strict $::env(OT_HOLD_STALL_MIN_WS)] ? $::env(OT_HOLD_STALL_MIN_WS) : ($::ot_hg_stall_dflt eq "margin" ? $hm : $::ot_hg_stall_dflt)}] && $dw < 1.0} { puts "OT_HOLD_GUARD_GRT: hold met (ws >= stall floor), margin chase stalled, stop"; break }
      if {$added <= 0} { puts "OT_HOLD_GUARD_GRT: chunk added no buffer, stop"; break }
      # the chunk ended below its buffer cap = the native repair finished on its own: same end as an unchunked call
      if {!$hit} { puts "OT_HOLD_GUARD_GRT: native hold repair finished inside the chunk, stop"; break }
      set now [clock seconds]
      if {$now - $wt >= $win} {
        lassign $wstat w0 tn0; lassign $cur w1 tn1
        set gain [expr {$tn0 < 0 ? 100.0 * ($tn1 - $tn0) / abs($tn0) : 0.0}]
        if {$w1 - $w0 < 1.0 && $gain < $mingain} {
          puts [format "OT_HOLD_STALL NEEDS_RTL stage=grt reason=stalled: %d s gained %.2f ps WNS / %.1f %% TNS (ws %.2f tns %.1f viol %d)" \
            [expr {$now - $wt}] [expr {$w1 - $w0}] $gain {*}$cur]
          break
        }
        set wt $now; set wstat $cur
      }
      if {$now - $t0 >= $maxs && ![info exists ::ot_hg_timelogged]} {
        # WF-1 11-14 (OWNER: delete the conservative limits): the hold repair wall cap no longer ends the repair; the line is logged once
        set ::ot_hg_timelogged 1
        puts [format "OT_HOLD_TIMELOG stage=grt hold repair over %g h (ws %.2f tns %.1f viol %d): NO CAP, repair continues" [expr {$maxs / 3600.0}] {*}$cur]
      }
      set nb [expr {min($bmax, max($bmin, double($added) / $dt * $cs))}]
    }
    if {$capped} { puts "OT_HOLD_GUARD_GRT: chunk buffer caps reached (RSZ-0060 caught per chunk); continuing on the repaired design" }
  }
  # HOLD-SKIP-PORTS 11-19 (COORD, R-MINIMAL: input-port hold is advisory, only internal FF hold >= 0 blocks; col_h9_r1 proof kit: 1,491 input-port ends hit the 200-buffer cap per chunk and
  # added hours): the GRT hold repair of a kit that does NOT carry the grt_nonport_hold adapter (kits generated before it was default, or with it off) repairs internal FF-to-FF only.  The
  # input-port DATA starts get a temporary hold false path for the repair; the full original SDC is read back afterwards (the exact restore grt_nonport_hold.tcl does), so sign-off and every
  # report still see the port paths.  OT_HOLD_SKIP_PORTS=0 or OT_GRT_PORT_HOLD_INCLUDE=1 (an item that asks for port repair) turns it off.
  set ::ot_hg_native_sdc [file join [file dirname [file normalize [info script]]] constraint.sdc]
# NATIVE-PAD-HOLD (C-PMA-PORT-HOLD): input ports the golden SDC declares as native pad inputs ("# OT_NATIVE_PAD_INPUT <clock>
# <selector> <min> <max>"): no parent peer view launches them, so they are never excepted from a hold repair.
proc ot_hg_native_pads {sdc} {
  set out [dict create]
  if {$sdc eq "" || ![file exists $sdc]} { return $out }
  set fh [open $sdc r]; set text [read $fh]; close $fh
  foreach line [split $text "\n"] {
    if {![string match {# OT_NATIVE_PAD_INPUT *} $line]} continue
    set ports [get_ports -quiet [lindex $line 3]]
    if {![llength $ports]} { error "native pad hold: empty OT_NATIVE_PAD_INPUT selector: $line" }
    foreach port $ports { dict set out [get_full_name $port] 1 }
  }
  return $out
}
  rename ::repair_timing_helper ::ot_hg_helper_inner
  proc ::ot_hg_skip_ports_on {} {
    if {[info exists ::ot_grt_nonport_installed] || [info exists ::ot_hg_skip_active]} { return 0 }
    if {[info exists ::env(OT_HOLD_SKIP_PORTS)] && $::env(OT_HOLD_SKIP_PORTS) eq "0"} { return 0 }
    if {[info exists ::env(OT_GRT_PORT_HOLD_INCLUDE)] && $::env(OT_GRT_PORT_HOLD_INCLUDE) eq "1" && [info exists ::env(OT_GRT_PORT_HOLD_PORTS)] && $::env(OT_GRT_PORT_HOLD_PORTS) eq "1"} { return 0 }
    return 1
  }
  proc ::repair_timing_helper {args} {
    set has_s [expr {[lsearch -exact $args -setup] >= 0}]
    set has_h [expr {[lsearch -exact $args -hold] >= 0}]
    if {($has_s && !$has_h) || ![::ot_hg_skip_ports_on]} { return [::ot_hg_helper_inner {*}$args] } ;# a setup-only call has no hold repair; neither flag = both (the guard below)
    set dir [expr {[info exists ::env(RESULTS_DIR)] ? $::env(RESULTS_DIR) : [pwd]}]
    set stem [file join $dir ot_hg_ports_[pid]_[clock clicks]]
    write_sdc -digits 17 -no_timestamp ${stem}_before.sdc
    set clock_sources [dict create]
    foreach clock [all_clocks] {
      foreach source [get_property $clock sources] { dict set clock_sources [get_full_name $source] 1 }
    }
    set inputs {}
    set native [ot_hg_native_pads $::ot_hg_native_sdc]
    foreach port [all_inputs] {
      set name [get_full_name $port]
      if {![dict exists $clock_sources $name] && ![dict exists $native $name]} { lappend inputs $port }
    }
    puts "OT_HOLD_SKIP_PORTS begin input_ports=[llength $inputs]: the GRT hold repair covers internal FF-to-FF paths only (port hold stays reported)"
    set ::ot_hg_skip_active 1
    try {
      if {[llength $inputs]} { set_false_path -hold -from $inputs }
      return [::ot_hg_helper_inner {*}$args]
    } finally {
      unset -nocomplain ::ot_hg_skip_active
      if {[llength $inputs]} { unset_path_exceptions -hold -from $inputs }
      read_sdc ${stem}_before.sdc
      puts "OT_HOLD_SKIP_PORTS restored the full SDC (port hold visible again)"
      if {![info exists ::env(OT_HOLD_SCOPE_KEEP_SDC)] || $::env(OT_HOLD_SCOPE_KEEP_SDC) ne "1"} { file delete ${stem}_before.sdc }
    }
  }
  puts "OT_HOLD_GUARD_GRT installed (single-mode GRT hold repair progress/time bound)"
}
