# CTS-REPAIR-PARTS 12-25: the clock step's repair_timing, with a buffer cap, an iteration cap and an end when it brings nothing more.  Sourced by pre_cts.tcl.
# It takes the place of physical/die_plan/hbm_arch_cores/hold_cap.tcl there: that file comes from the plan's source tree, not from the tool release, and the kits of
# 12-22..25 (S81 service types, leaves, KV) got a copy from before its limit existed (bb34eadbf2ba), so nothing ended their repairs.  This file travels with gen_phys.py.
# OT_MAX_BUFFER_PERCENT (default 100: ORFS stops with RSZ-0060 at 20 %), OT_MAX_ITERATIONS (default 4000).
set ::ot_mbp [expr {[info exists ::env(OT_MAX_BUFFER_PERCENT)] ? $::env(OT_MAX_BUFFER_PERCENT) : 100}]
set ::ot_mit [expr {[info exists ::env(OT_MAX_ITERATIONS)] ? $::env(OT_MAX_ITERATIONS) : 4000}]
# Why (SVC-LO-C, svc_lo rst19: 1,200+ iterations / 32 min at 83,877 failing ends, total slack 0.02 % better; svc_lo t6: 1,105 iterations and
# still going): the clock step's repair runs in parts of OT_CTS_REPAIR_STALL_ITERS iterations (default 200; 0 = one run, as before) and ends after the first part
# in which neither the total negative slack nor the number of failing ends got at least 1 % better.  A repair that ends by itself inside the first part is exactly
# the one run of before.  It reports and goes on: nothing here stops a kit, and constraints and margins are unchanged.
rename ::repair_timing_helper ::ot_repair_timing_helper_orig
proc ::ot_crs_state {sides} {
  set r {}
  foreach m $sides {
    if {[catch {list [expr {abs([sta::total_negative_slack -$m])}] [sta::endpoint_violation_count $m]} v]} { return "" }
    lappend r {*}$v
  }
  return $r
}
# 1 when at least one number of `new` is 1 % below the one of `old`
proc ::ot_crs_better {old new} {
  foreach a $old b $new { if {$a > 0 && $b <= 0.99 * $a} { return 1 } }
  return 0
}
# highest iteration number in the repair table: "  200* | ..."
proc ::ot_crs_last {txt} {
  set n 0
  foreach {- i} [regexp -all -inline -line {^\s*(\d+)[*^]?\s*\|} $txt] { if {$i > $n} { set n $i } }
  return $n
}
proc ::repair_timing_helper { args } {
  puts "OT_HOLD_CAP repair_timing -max_buffer_percent $::ot_mbp -max_iterations $::ot_mit"
  set part 200
  if {[info exists ::env(OT_CTS_REPAIR_STALL_ITERS)] && [string is integer -strict $::env(OT_CTS_REPAIR_STALL_ITERS)]} { set part $::env(OT_CTS_REPAIR_STALL_ITERS) }
  set sides [expr {"-setup" in $args ? "max" : "-hold" in $args ? "min" : "max min"}]
  if {$part <= 0 || $part >= $::ot_mit || [info commands tee] eq "" || [set st [ot_crs_state $sides]] eq ""} {
    return [::ot_repair_timing_helper_orig {*}$args -max_buffer_percent $::ot_mbp -max_iterations $::ot_mit]
  }
  set done 0; set t0 [clock seconds]
  while {1} {
    set n [expr {min($part, $::ot_mit - $done)}]
    set txt ""
    set r [tee -variable txt [list ::ot_repair_timing_helper_orig {*}$args -max_buffer_percent $::ot_mbp -max_iterations $n]]
    set last [ot_crs_last $txt]
    if {$last < $n - 20} { incr done $last; set why "ended by itself"; break }
    incr done $n
    set new [ot_crs_state $sides]
    if {$new eq ""} { set why "no slack to compare"; break }
    if {![ot_crs_better $st $new]} { set why "STALLED: less than 1 % better in the last $n iterations"; set st $new; break }
    set st $new
    if {$done >= $::ot_mit} { set why "limit of $::ot_mit iterations"; break }
  }
  puts "OT_CTS_REPAIR_PARTS $why; about $done iterations, [expr {[clock seconds] - $t0}] s; total negative slack and failing ends ($sides): $st"
  return $r
}
