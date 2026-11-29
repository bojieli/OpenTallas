# C-RST-RECOVERY-FP (KV-INT-R3 / KV-SPLIT 11-29, COORD option a): the floorplan-stage repair_timing must not chase reset
# recovery / removal arcs.  ORFS floorplan.tcl runs `repair_timing_helper -setup -skip_last_gasp -sequence
# unbuffer,sizeup,swap,vt_swap` on the synthesized netlist, before any reset tree exists: the reset net is one raw,
# unbuffered, non-ideal net, so its recovery check is several ns negative and no move in that sequence (no buffering) can
# repair it.  kv3_hub_Wi (KV-A5t9-r6-publish-1125, 406,784 instances): 1,200 iterations, WNS -3442.037 -> -3442.031 ps on
# ...u_hc.credits[2]$_DFFE_PN1N_/SETN, 4,933 endpoints, 1 instance resized, RSZ-0062, 1,881 s of a 1:05 h floorplan stage.
#
# Sourced from PRE_FLOORPLAN_TCL (pre_floorplan_type.tcl / pre_floorplan_core.tcl): wraps repair_timing_helper so that
# ONLY inside that call sta_recovery_removal_checks_enabled is 0; the previous value is restored right after (also on
# error).  Each ORFS stage is its own openroad process and floorplan.tcl calls repair_timing_helper once, so no other
# stage changes.  Post-place recovery handling (tt_setup_repair.tcl ot_postplace_recovery) is unchanged.
# Idempotent per process.  OPT-IN until the A/B proves it (owner 11-29 test-all-parallel: die default flips only on B
# DRC0 + beats A): active only with OT_FP_RECOVERY_OFF=1; unset or any other value = the call runs exactly as before.
if {!([info exists ::env(OT_FP_RECOVERY_OFF)] && $::env(OT_FP_RECOVERY_OFF) eq "1")} {
  puts "OT_FP_RECOVERY_OFF not enabled (set OT_FP_RECOVERY_OFF=1): floorplan repair_timing checks recovery/removal as before"
} elseif {[info procs ::ot_fprec_orig_rth] ne ""} {
  # already wrapped in this process
} elseif {[info procs ::repair_timing_helper] eq ""} {
  puts "OT_FP_RECOVERY_OFF SKIPPED: no repair_timing_helper proc in this process (not an ORFS stage)"
} else {
  rename ::repair_timing_helper ::ot_fprec_orig_rth
  proc ::repair_timing_helper {args} {
    if {[catch {set prev $::sta_recovery_removal_checks_enabled}]} { set prev 1 }
    set ::sta_recovery_removal_checks_enabled 0
    puts "OT_FP_RECOVERY_OFF floorplan repair_timing: recovery/removal checks off for this call (was $prev, restored after)"
    set rc [catch {uplevel 1 [list ::ot_fprec_orig_rth {*}$args]} res opts]
    set ::sta_recovery_removal_checks_enabled $prev
    return -options $opts $res
  }
}
