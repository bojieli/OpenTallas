# GENERATED-COPY of tools/die_plan/tapbal_grt.tcl (FLOW-INFRA-2 2026-10-25): GRT-RC tap pre-pass, run by run_kit.sh
# between 'make cts' and the FF-only 'make grt' as  make run RUN_SCRIPT=/work/tapbal_grt.tcl CORNER=TC CORNERS=tc.
# Why here and not POST_GLOBAL_ROUTE: ORFS global_route.tcl runs repair_timing (the FF hold repair) BEFORE it sources
# POST_GLOBAL_ROUTE, so delay cells added there land after the hold buffers were sized against the unbalanced tree.
# The post-CTS pass (tap_balance.tcl, POST_CTS) balances on the placement estimate; the pre-route insertion gate
# (postcts_gate.tcl) reads the GRT estimate (the basis the RCX calibration was fitted on).  Canaries 10-25 showed the
# two estimates differ by -14..+8 ps per design on the calibrated RC (FLOW INSERTION 08:21).  This pass: global route
# the CTS database on the kit's own layer settings (persisted in the ODB since floorplan), estimate GRT parasitics,
# run tap_balance.tcl again with OT_TAP_EST=grt (its edits are wrapped in global_route -start/-end_incremental and
# legalised), and write 4_cts.odb back (the placement-balanced database is kept as 4_cts_plc.odb).  The full GRT step
# then routes and hold-repairs on the balanced tree; postcts_gate.tcl checks TT and FF after it.
# Env: OT_TAP_TARGET_PS (TT bound, kit config), OT_TAP_GRT_PRE_ITERS (GRT congestion iterations, default 30).
source $::env(SCRIPTS_DIR)/load.tcl
load_design 4_cts.odb 4_cts.sdc
set tg_dir [file dirname [file normalize [info script]]]
# TAPBAL-RERUN 12-05 (C-TAPBAL-GRT-NULL): this pass rewrites 4_cts.odb in place and is not re-entrant.  A restarted or
# resumed kit whose 'make cts' is up to date (attempt killed in GRT after the pass: pv5b02e93b, pv4bd36c74; private
# resume after an out-of-window pregrt hold repair: pv8c197f8e, pvc25aad1b) runs it again on its own output: new tap
# cells land on top of the hold repair and the first re-hung core pin collides by name.  A database that carries the
# pass (block property, or for older databases one of its tag-p chain nets / pin-register pad nets) is left unchanged.
# OT_TAP_GRT_PRE_RERUN=1 runs the pass anyway (chains whose names exist are skipped, OT_TAP_NAME_TAKEN).
proc tg_applied {blk} {
  if {[odb::dbBoolProperty_find $blk OT_TAP_GRT_PRE] ne "NULL"} { return "block property OT_TAP_GRT_PRE" }
  foreach n [$blk getNets] {
    set nm [$n getName]
    if {[regexp {(_tbp[0-9]+|_c[bce]p[0-9]+)_(tree|n[0-9]+)$|^ot_prp_n[0-9]+$} $nm]} { return "net $nm" }
  }
  return ""
}
set tg_prev [tg_applied [ord::get_db_block]]
if {$tg_prev ne ""} {
  if {![info exists ::env(OT_TAP_GRT_PRE_RERUN)] || $::env(OT_TAP_GRT_PRE_RERUN) ne "1"} {
    puts "OT_TAP_GRT_PRE SKIP: 4_cts.odb already carries the GRT pre-pass ($tg_prev); database left unchanged (OT_TAP_GRT_PRE_RERUN=1 forces a re-run)"
    exit 0   ;# not return: openroad runs this file where a top-level return is an error
  }
  puts "OT_TAP_GRT_PRE RERUN forced on a database that carries the pass ($tg_prev)"
}
set_propagated_clock [all_clocks]
set tg_it [expr {[info exists ::env(OT_TAP_GRT_PRE_ITERS)] ? $::env(OT_TAP_GRT_PRE_ITERS) : 30}]
set tg_args [list -congestion_iterations $tg_it -allow_congestion]
if {[info exists ::env(GLOBAL_ROUTE_ARGS)] && $::env(GLOBAL_ROUTE_ARGS) ne ""} {
  # the kit's GRT options, minus the two this pass sets itself (-congestion_iterations N, -allow_congestion)
  set tg_ga $::env(GLOBAL_ROUTE_ARGS)
  for {set i 0} {$i < [llength $tg_ga]} {incr i} {
    set a [lindex $tg_ga $i]
    if {$a eq "-congestion_iterations"} { incr i; continue }
    if {$a eq "-allow_congestion"} continue
    lappend tg_args $a
  }
}
# as ORFS global_route.tcl: -resistance_aware when the platform/kit enables it (the FF GRT step routes the clock nets
# that way; without it this pass read the pin-register clock ~14 ps later than the post-GRT gate, head + KV 10-25)
set ::ot_grt_res_aware ""
if {[llength [info commands append_env_var]]} { append_env_var ::ot_grt_res_aware ENABLE_RESISTANCE_AWARE -resistance_aware 0 }
set tg_args [concat $tg_args $::ot_grt_res_aware]
# TAPPRE-ALLOW-1 (FABLE-FIX-HEAD-LEP0N 11-22): this pass routes with -allow_congestion (it only needs GRT RC for the tap balance), but
# the -end_incremental of tap_balance / pinreg_pad / subtree_balance had no such flag, so any residual overflow of the first route
# killed the kit with GRT-0116 before the real GRT step could judge it (hd_lep0N_w r18g: 688 overflow of 84 M tracks after 30
# iterations, all in the 17-um W channel -> FAIL_POSTCTS).  The incremental ends of THIS pass take the same flag; the POST-GRT
# uses of those scripts (no ::ot_grt_inc_allow) are unchanged.
set ::ot_grt_inc_allow -allow_congestion
puts "OT_TAP_GRT_PRE global_route $tg_args"
global_route {*}$tg_args
estimate_parasitics -global_routing
set ::env(OT_TAP_EST) grt
set ::env(OT_TAP_TAG) p
set ::env(OT_TAP_REPORT_ONLY) 0
source [file join $tg_dir tap_balance.tcl]
puts "OT_TAP_GRT_PRE rebalance: $::tb_added delay cells on GRT RC (target $::tb_target ps TT)"
# PROTOTYPE (OT_PINREG_PAD=1): pad only the pin-register leaf groups to the bound pin-register insertion
if {[info exists ::env(OT_PINREG_PAD)] && $::env(OT_PINREG_PAD)} { source [file join $tg_dir pinreg_pad.tcl] }
# TYPE-SAFE-1 11-06: subtree latency balance of every tap tree on the same GRT RC (routed late tail; hard-core macro
# subtrees fixed: their internal latency is the tap pass's job).  OT_STB=0 in config.mk opts out.
if {![info exists ::env(OT_STB_BLOCK_SINKS)]} { set ::env(OT_STB_BLOCK_SINKS) fixed }
set ::env(OT_STB_EST) grt
source [file join $tg_dir subtree_balance.tcl]
# measure again on the GRT estimate of the edited tree (report only), so the log shows the residual the gate will see
if {$::tb_added > 0 || $::stb::added > 0} {
  estimate_parasitics -global_routing
  set ::env(OT_TAP_REPORT_ONLY) 1
  source [file join $tg_dir tap_balance.tcl]
}
check_placement
file copy -force $::env(RESULTS_DIR)/4_cts.odb $::env(RESULTS_DIR)/4_cts_plc.odb
if {[odb::dbBoolProperty_find [ord::get_db_block] OT_TAP_GRT_PRE] eq "NULL"} { odb::dbBoolProperty_create [ord::get_db_block] OT_TAP_GRT_PRE 1 }
write_db $::env(RESULTS_DIR)/4_cts.odb
puts "OT_TAP_GRT_PRE done: 4_cts.odb rewritten (placement-balanced copy 4_cts_plc.odb)"
