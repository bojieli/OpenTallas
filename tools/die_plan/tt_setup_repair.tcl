# tt_setup_repair.tcl (FABLE-PD-HEAD-1650 finding 1, COORD r190): setup repair in a TT scene.
# Class: every kit (S81, QC, KV, HEAD; 65 recent kits read) runs CTS with SKIP_CTS_REPAIR_TIMING=1 and the GRT-stage repair_timing in an
# FF-only session (read_liberty -corner bc): "RSZ-0098 No setup violations found" while the TT gate of the same DB reads -77.72 / -261.02.
# TT setup is measured, never optimised.  This step runs between CTS and GRT (run_kit.sh, only when the kit has tt_setup_repair.on, gen env
# OT_TT_SETUP_REPAIR=1): open 4_cts.odb with the TC libraries and the kit SDC with the vclk bound for TT (the postcts_gate.tcl frame),
# repair_timing -setup only (hold repair stays in the FF GRT session; SETUP_SLACK_MARGIN is NOT used: the hold call shares it), legalize,
# write the repaired 4_cts.odb.  env ODB (input), OUT (output, default = ODB), OT_TT_SETUP_MARGIN (ps, default 0), OT_TT_SETUP_ARGS (extra).
# env OT_TT_SETUP_RC = placement (default, the CTS stage) | grt (5_1_grt.odb: estimate_parasitics -global_routing, the RC basis the TT gate reads;
# measured on hd_host_e v1k2 by HEAD-HOST-CLOSE-1115: GRT RC -77.72 -> -30.40 ps, placement RC -23.70 -> -5.80 ps).
# FABLE-FIX-QC-HCFE 11-15 (r228 item 1; lanes/FABLE-PD-QC-S4q8.md section 2), all three keys opt-in, read from the env or the kit config.mk:
#   OT_TT_SETUP_CSCALE  (grt basis only) multiplies the per-layer C of OT_TT_SETUP_CLAYERS (default M2..M7) for THIS session.  The kit
#     layer table is the clock-arrival fit; routed signal nets carry more C: QC sle_hc2 S3R a3 reads +2.48 / 0 endpoints at x1.0,
#     -155 / 314 at x1.4, -194 / 537 at x1.5, routed sign-off -178.75 / 494; S81 bksel fits x1.40.  The repair then sees the routed load.
#   OT_TT_SETUP_DESIGN=1 runs repair_design (TT slew / cap) before repair_timing: the kit's GRT repair_design is an FF session
#     (sle_hc2: 6 slew violations there, 465 at TT sign-off).
#   OT_TT_SETUP_MARGIN  (ps) is now also read from config.mk.
# CTS-MULTISCENE (PILOT-TOOLPLACE F1, COORD 11-29 ACCEPT; FABLE-TOOLING-R2 F1): at the CTS stage (placement RC; not the GRT pass, not a
# measure, not post-place) the session opens TWO scenes, TC (mode tt: setup, hold false-pathed) and BC (mode ff: hold, setup false-pathed),
# and ONE repair_timing call repairs TT setup and FF hold together, the way a multi-scenario optimiser does.  FF hold is repaired
# register-to-register only (port paths are false-pathed for hold here; the pregrt / GRT hold steps keep their port policies).  Measured
# t12 4_cts.odb: one session TT -333.39 / FF hold -36.60 / 2417 s against two sessions -343.94 / -36.60 / 2729 s.  Default ON;
# gen env OT_CTS_MULTISCENE=0 (config.mk "export OT_CTS_MULTISCENE = 0") restores the TT-only call.  Hold margin: OT_CTS_MULTISCENE_HOLD_MARGIN
# (ps), else the kit HOLD_SLACK_MARGIN, else 0.
if {[file exists /work/config.mk]} {
  set fh [open /work/config.mk]
  foreach ln [split [read $fh] "\n"] {
    if {[regexp {^export\s+(OT_VCLK_TT|OT_VCLK_FF|OT_CTS_MULTISCENE|OT_CTS_MULTISCENE_HOLD_MARGIN|HOLD_SLACK_MARGIN|LAYER_PARASITICS_FILE|OT_TT_SETUP_MARGIN|OT_TT_SETUP_CSCALE|OT_TT_SETUP_CLAYERS|OT_TT_SETUP_DESIGN|OT_RC_SIGNAL|OT_RC_SIGNAL_SCALE|OT_RC_WIRE_CAL_TCL|OT_LOOP_STRIP_EXCESS_UM|OT_LOOP_STRIP_SLACK_PS|OT_LOOP_STRIP_PATHS|OT_LOOP_STRIP_MACRO_UM|OT_LOOP_STRIP_REPAIR|OT_LOOP_STRIP_TOL_PS|OT_LOOP_STRIP_TRIALS|OT_PLACE_MAX_TRANSITION|CAP_MARGIN|SLEW_MARGIN|OT_LOOP_STRIP|OT_MULTIVT|OT_MULTIVT_LEAKAGE_LIMIT|OT_HOLD2_SETUP_TOL_PS|OT_HOLD2_TNS_TOL_PS|OT_HOLD2_SETUP_MARGIN)\s*\??=\s*(\S+)} $ln -> k v] && ![info exists ::env($k)]} { set ::env($k) $v }
  }
  close $fh
}
proc ot_tt_libs {} {
  set output [exec bash -c {source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 || exit; exec make --no-print-directory -s -C /OpenROAD-flow-scripts/flow "DESIGN_CONFIG=/work/config.mk" "print-TC_LIB_FILES"}]
  set recs {}
  foreach line [split $output \n] { if {[regexp {^TC_LIB_FILES\s*[:=]\s*(.*)$} $line -> v]} { lappend recs $v } }
  if {[llength $recs] != 1} { error "tt_setup_repair: missing or ambiguous make TC_LIB_FILES" }
  return [regexp -all -inline {\S+} [lindex $recs 0]]
}
proc ot_bc_libs {} {
  set output [exec bash -c {source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 || exit; exec make --no-print-directory -s -C /OpenROAD-flow-scripts/flow "DESIGN_CONFIG=/work/config.mk" "print-BC_LIB_FILES"}]
  set recs {}
  foreach line [split $output \n] { if {[regexp {^BC_LIB_FILES\s*[:=]\s*(.*)$} $line -> v]} { lappend recs $v } }
  if {[llength $recs] != 1} { error "tt_setup_repair: missing or ambiguous make BC_LIB_FILES" }
  return [regexp -all -inline {\S+} [lindex $recs 0]]
}
# HOLD-TWOSCENE (TOOL-HOLD2, default OFF): OT_HOLD_TWOSCENE=1 with OT_TT_SETUP_RC=grt opens the same two scenes (TC mode tt = setup, BC mode ff = reg-to-reg
# hold) on the GRT parasitics and runs a HOLD-ONLY repair_timing whose -setup_margin is the TT setup slack the buffers must leave
# (OT_HOLD2_SETUP_MARGIN, default 0 ps): a hold buffer is never put on a path whose TT setup slack cannot absorb it, so an endpoint with
# negative TT setup is not buffered.  The FF-only hold session of hold_after_tt.sh cannot see TT setup (t74: -182.60 -> -280.53 ps).
# Keep guard inside the session: the DB is written only when TT setup wns did not fall by more than OT_HOLD2_SETUP_TOL_PS (0.5) and TT
# setup tns by more than OT_HOLD2_TNS_TOL_PS (1.0) against the value before the repair; otherwise exit 6 and no DB is written.
proc ot_hold2_on {env} {
  if {![dict exists $env OT_HOLD_TWOSCENE] || [dict get $env OT_HOLD_TWOSCENE] ne "1"} { return 0 }
  if {![dict exists $env OT_TT_SETUP_RC] || [dict get $env OT_TT_SETUP_RC] ne "grt"} { return 0 }
  if {[dict exists $env OT_TT_SETUP_MEASURE] && [dict get $env OT_TT_SETUP_MEASURE] eq "1"} { return 0 }
  return 1
}
proc ot_cts_multiscene_on {env} {
  # HOLD-TWOSCENE (OT_HOLD_TWOSCENE=1) lifts the GRT / measure exclusions below, see ot_hold2_on
  if {[dict exists $env OT_HOLD_TWOSCENE] && [dict get $env OT_HOLD_TWOSCENE] eq "1" && [dict exists $env OT_TT_SETUP_RC] && [dict get $env OT_TT_SETUP_RC] eq "grt" &&
      !([dict exists $env OT_TT_SETUP_MEASURE] && [dict get $env OT_TT_SETUP_MEASURE] eq "1")} { return 1 }
  # CTS-MULTISCENE gate: default on, only for the CTS-stage repair session
  if {[dict exists $env OT_CTS_MULTISCENE] && [dict get $env OT_CTS_MULTISCENE] eq "0"} { return 0 }
  foreach {k v} {OT_TT_SETUP_MEASURE 1 OT_POSTPLACE_WORST 1 OT_TT_SETUP_RC grt} { if {[dict exists $env $k] && [dict get $env $k] eq $v} { return 0 } }
  return 1
}
proc ot_cts_multiscene_hold_margin {env} {
  foreach k {OT_HOLD2_HOLD_MARGIN OT_CTS_MULTISCENE_HOLD_MARGIN HOLD_SLACK_MARGIN} { if {[dict exists $env $k] && [string is double -strict [dict get $env $k]]} { return [dict get $env $k] } }
  return 0
}
set ot_ms [ot_cts_multiscene_on [array get ::env]]
set ot_h2 [ot_hold2_on [array get ::env]]
set ::ot_h2 $ot_h2
set ot_tt_read {}
foreach f [ot_tt_libs] {
  set g [file join [file dirname [file dirname $f]] .busfit [file tail $f]]
  if {[file exists $g]} { set c [open $g]; gets $c h; close $c; if {[string first [lindex [exec sha256sum -- $f] 0] $h] >= 0} { set f $g } }
  read_liberty $f
  lappend ot_tt_read $f
}
if {$ot_ms} {
  set ot_bc_read [ot_bc_libs]
  foreach f $ot_bc_read { read_liberty $f }
  set_mode tt
  set_mode ff
  define_scene TC -mode tt -liberty $ot_tt_read
  define_scene BC -mode ff -liberty $ot_bc_read
  set ot_ms_hm [ot_cts_multiscene_hold_margin [array get ::env]]
  puts "OT_CTS_MULTISCENE on: scene TC (mode tt, setup) + scene BC (mode ff, reg-to-reg hold, margin $ot_ms_hm ps) in one repair_timing call (OT_CTS_MULTISCENE=0 = TT-only)"
} else {
  puts "OT_CTS_MULTISCENE off: TT-only session"
}
read_db $::env(ODB)
# TOOL-MULTIVT 11-29 (opt-in OT_MULTIVT kit, tools/die_plan/multivt.py): the LVT / SLVT libraries come in through TC_LIB_FILES;
# without a raised leakage ratio limit this OpenROAD never sizes to them (measured t12: 0 VT moves, bit-identical WNS).
if {[info exists ::env(OT_MULTIVT_LEAKAGE_LIMIT)] && $::env(OT_MULTIVT_LEAKAGE_LIMIT) ne ""} {
  set_opt_config -sizing_leakage_limit $::env(OT_MULTIVT_LEAKAGE_LIMIT)
  puts "OT_TT_SETUP_REPAIR multivt [expr {[info exists ::env(OT_MULTIVT)] ? $::env(OT_MULTIVT) : {?}}] sizing_leakage_limit $::env(OT_MULTIVT_LEAKAGE_LIMIT)"
}
set ot_postplace [expr {[info exists ::env(OT_POSTPLACE_WORST)] && $::env(OT_POSTPLACE_WORST) eq "1"}]
set ot_tt_sdc /work/constraint.sdc
if {$ot_postplace} {
  # Pre-CTS placement removes the ideal-clock tap window. Read the SDC written alongside this checkpoint.
  set ot_pp_sdc [file rootname $::env(ODB)].sdc
  if {[file isfile $ot_pp_sdc] && [file size $ot_pp_sdc] > 0} { set ot_tt_sdc $ot_pp_sdc }
}
if {$ot_ms} {
  read_sdc -mode tt $ot_tt_sdc
  read_sdc -mode ff $ot_tt_sdc
  # BC / mode ff: propagated clocks, hold only, register-to-register (ports keep the pregrt / GRT hold policies), FF vclk + core taps
  set_mode ff
  set_propagated_clock [all_clocks]
  set_false_path -setup -from [all_clocks]
  set_false_path -hold -from [all_inputs]
  set_false_path -hold -to [all_outputs]
  if {[file exists /work/vclk_corner.tcl] && [info exists ::env(OT_VCLK_FF)]} {
    source /work/vclk_corner.tcl
    if {[catch {ot_vclk_bind ff} ot_ms_err]} { puts "OT_CTS_MULTISCENE WARNING FF vclk bind failed ($ot_ms_err): port paths are hold-excepted here, reg-to-reg hold unaffected" }
  }
  # TC / mode tt: the frame below (vclk TT, propagated clocks) is the existing TT-only setup frame, hold false-pathed
  set_mode tt
  set_false_path -hold -from [all_clocks]
} else {
  read_sdc $ot_tt_sdc
}
set virt {}; set real {}
foreach c [all_clocks] { if {![llength [get_property $c sources]]} { lappend virt $c } else { lappend real $c } }
if {[llength $virt] != 1} { error "tt_setup_repair: expected exactly one source-less virtual IO clock" }
if {[info exists ::env(OT_VCLK_TT)]} { set_clock_latency -source $::env(OT_VCLK_TT) $virt }
# Pre-CTS data uses placement RC, but the unbuilt clock network must stay
# ideal, as in detailed place. CTS and GRT still use propagated clocks.
if {!$ot_postplace} { set_propagated_clock $real }
# FLOW-PLACEMEAS-1121 (FABLE-PD-QC-0840 item 1): a clock born on an input port whose net goes straight to hard-macro clock pins
# (QC fclk_in_* -> sta_cland_* fclk) has no tree for CTS to build.  On an IDEAL clock OpenSTA subtracts the macro's liberty
# min/max_clock_tree_path (162.40 ps on sta_cland_w1574_e_s26) from the capture edge, so half-cycle landing inputs read -112.90 at
# post-place against +39.12 propagated at post-hook CTS on the same bus (QC slw_st_a_v2__cl9f076a5c a3).  Such clocks are timed
# propagated here: the pin edge is then the real port -> pin wire, which is what CTS / GRT / sign-off see.  Every other clock stays ideal.
proc ot_postplace_port_macro_clocks {clocks} {
  set blk [ord::get_db_block]
  set out {}
  foreach c $clocks {
    set srcs [get_property $c sources]
    if {![llength $srcs]} continue
    set ok 1
    foreach s $srcs {
      set bt [$blk findBTerm [get_full_name $s]]
      if {$bt eq "NULL" || $bt eq ""} { set ok 0; break }
      set net [$bt getNet]
      if {$net eq "NULL" || $net eq ""} { set ok 0; break }
      set its [$net getITerms]
      if {![llength $its]} { set ok 0; break }
      foreach it $its { if {![[[$it getInst] getMaster] isBlock]} { set ok 0; break } }
      if {!$ok} break
    }
    if {$ok} { lappend out $c }
  }
  return $out
}
if {$ot_postplace} {
  if {[catch {
    set ot_pp_pm [ot_postplace_port_macro_clocks $real]
    if {[llength $ot_pp_pm]} { set_propagated_clock $ot_pp_pm }
    set ot_pp_nm {}; foreach c $ot_pp_pm { lappend ot_pp_nm [get_name $c] }
    puts "OT_POSTPLACE_CLOCKS propagated [llength $ot_pp_pm] port-direct macro clocks, ideal [expr {[llength $real] - [llength $ot_pp_pm]}]: [join $ot_pp_nm ,]"
  } ot_pp_err]} { puts "OT_POSTPLACE_CLOCKS all ideal (port-direct macro clock read failed: $ot_pp_err)" }
}
if {[info exists ::env(LAYER_PARASITICS_FILE)] && [file exists $::env(LAYER_PARASITICS_FILE)]} { source $::env(LAYER_PARASITICS_FILE) } else { source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl }
# BLK-CTSGRT 11-29: a kit generated before the calibration gets only the file (kit_flow_refresh.patch_rc_wire_cal, no config line)
if {![info exists ::env(OT_RC_WIRE_CAL_TCL)] && [file exists /work/rc_wire_cal.tcl] && !([info exists ::env(OT_RC_WIRE_CAL)] && $::env(OT_RC_WIRE_CAL) eq "0")} {
  set ::env(OT_RC_WIRE_CAL_TCL) /work/rc_wire_cal.tcl
}
# TOOL-RCCAL 11-29 (C-CTS-TT-OPTIMISTIC-VS-GRT): OT_RC_WIRE_CAL_TCL = a calibrated set_wire_rc overlay (rc_wire_cal.py emit) for the
# placement-RC basis; sourced after the kit table so it replaces only the set_wire_rc values (the GRT per-layer table is untouched).
if {[info exists ::env(OT_RC_WIRE_CAL_TCL)] && $::env(OT_RC_WIRE_CAL_TCL) ne ""} {
  if {![file exists $::env(OT_RC_WIRE_CAL_TCL)]} { error "tt_setup_repair: OT_RC_WIRE_CAL_TCL $::env(OT_RC_WIRE_CAL_TCL) missing" }
  source $::env(OT_RC_WIRE_CAL_TCL)
  puts "OT_RC_WIRE_CAL overlay $::env(OT_RC_WIRE_CAL_TCL)"
}
set ot_tt_rc placement; if {[info exists ::env(OT_TT_SETUP_RC)] && $::env(OT_TT_SETUP_RC) eq "grt"} { set ot_tt_rc grt }
set ot_tt_cs 1.0
if {[info exists ::env(OT_TT_SETUP_CSCALE)] && $::env(OT_TT_SETUP_CSCALE) ne ""} {
  if {![string is double -strict $::env(OT_TT_SETUP_CSCALE)] || $::env(OT_TT_SETUP_CSCALE) <= 0} { error "tt_setup_repair: bad OT_TT_SETUP_CSCALE $::env(OT_TT_SETUP_CSCALE)" }
  set ot_tt_cs $::env(OT_TT_SETUP_CSCALE)
}
if {$ot_tt_rc eq "grt" && $ot_tt_cs != 1.0} {
  # re-issue the layer table of the file just sourced with C x scale on the signal routing layers (R and vias unchanged)
  set ot_tt_rcf /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
  if {[info exists ::env(LAYER_PARASITICS_FILE)] && [file exists $::env(LAYER_PARASITICS_FILE)]} { set ot_tt_rcf $::env(LAYER_PARASITICS_FILE) }
  set ot_tt_cl {M2 M3 M4 M5 M6 M7}
  if {[info exists ::env(OT_TT_SETUP_CLAYERS)] && $::env(OT_TT_SETUP_CLAYERS) ne ""} { set ot_tt_cl [split $::env(OT_TT_SETUP_CLAYERS) ,] }
  set fh [open $ot_tt_rcf]; set ot_tt_rct [read $fh]; close $fh
  set ot_tt_cn 0
  foreach ln [split $ot_tt_rct "\n"] {
    if {![regexp {^\s*set_layer_rc\s} $ln] || ![regexp {\s-layer\s+(\S+)} $ln -> l] || $l ni $ot_tt_cl} continue
    if {![regexp {\s-resistance\s+(\S+)} $ln -> r] || ![regexp {\s-capacitance\s+(\S+)} $ln -> c]} continue
    set_layer_rc -layer $l -resistance $r -capacitance [expr {$c * $ot_tt_cs}]
    incr ot_tt_cn
  }
  if {$ot_tt_cn != [llength $ot_tt_cl]} { error "tt_setup_repair: OT_TT_SETUP_CSCALE found $ot_tt_cn of [llength $ot_tt_cl] layers in $ot_tt_rcf" }
  puts "OT_TT_SETUP_REPAIR signal C x$ot_tt_cs on $ot_tt_cn layers ($ot_tt_cl) for this session"
}
set ot_tt_design [expr {[info exists ::env(OT_TT_SETUP_DESIGN)] && $::env(OT_TT_SETUP_DESIGN) eq "1"}]
proc ot_tt_est {} {
  global ot_tt_rc
  if {$ot_tt_rc eq "grt"} { estimate_parasitics -global_routing } else { estimate_parasitics -placement }
}
# FABLE-FIX-S81-STRIP / OWNER r703 11-18 (RSZ-0074 on t15 / t16 / t26): after repair_timing + detailed_placement the incremental global route can leave a partial tree on a net it
# changed ('found route to N pins, expected M') and the estimate that follows dies, so the kit kept the UNREPAIRED DB.  The step now repairs the ROUTE and keeps the repaired DB:
# (1) route the dirty nets again (start / end incremental), (2) a full global_route, each followed by the estimate.  Only when both fail does the error propagate (the run_kit step then
# keeps the old DB with a logged WARNING).
proc ot_tt_est_after_repair {} {
  global ot_tt_rc
  if {$ot_tt_rc ne "grt"} { ot_tt_est; return }
  if {![catch {ot_tt_est} err]} { return }
  if {![string match "*RSZ-0074*" $err]} { error $err }
  puts "OT_TT_SETUP_REPAIR WARNING RSZ-0074 after the repair ($err): re-routing the repaired nets"
  if {![catch {global_route -allow_congestion -start_incremental; global_route -allow_congestion -end_incremental; ot_tt_est} err2]} {
    puts "OT_TT_SETUP_REPAIR RSZ-0074 cleared by an incremental re-route"
    return
  }
  puts "OT_TT_SETUP_REPAIR WARNING incremental re-route did not clear it ($err2): full global_route"
  if {![catch {global_route -allow_congestion; ot_tt_est} err3]} {
    puts "OT_TT_SETUP_REPAIR RSZ-0074 cleared by a full global_route"
    return
  }
  error "RSZ-0074 persists after incremental and full global_route: $err3"
}
ot_tt_est
# r222 (opt-in OT_RC_SIGNAL=1, GRT basis only): signal nets at the routed-RCX signal unit C (rc_signal_adjust.tcl)
if {$ot_tt_rc eq "grt" && [info exists ::env(OT_RC_SIGNAL)] && $::env(OT_RC_SIGNAL) eq "1" && [file exists /work/rc_signal_adjust.tcl]} { source /work/rc_signal_adjust.tcl; ot_rc_signal_table }
puts "OT_TT_SETUP_REPAIR rc basis $ot_tt_rc"
# TT-VCLK-MEASURED 12-25: with a built clock tree the ports are timed against its measured arrival, as sign-off does (vclk_measured_hold.tcl);
# a missing helper or measurement leaves the plan value and a loud OT_TT_VCLK MARK (only sign-off blocks).  Before CTS the clock is ideal and the plan value stays.
set ot_tt_vclk ""
if {!$ot_postplace} {
  set ot_tt_vf [file join [file dirname [file normalize [info script]]] vclk_measured_hold.tcl]
  if {![file isfile $ot_tt_vf]} { puts "OT_TT_VCLK MARK NOT MEASURED, plan value used: vclk_measured_hold.tcl is missing from the kit" } else {
    source $ot_tt_vf
    if {$ot_ms} { set ::ot_ioref_scene TC }
    set ot_tt_vclk [ot_vclk_tt_bind $virt]
  }
}
proc ot_tt_wns {tag} {
  set w [sta::worst_slack -max]; set t [sta::total_negative_slack -max]
  puts [format "OT_TT_SETUP_REPAIR %s TT setup wns %.2f tns %.2f" $tag $w $t]
  return [list $w $t]
}
# report_checks emits one path per group. Keep the whole minimum-slack path
# together so a different group's endpoints or coordinates cannot leak in.
proc ot_postplace_worst_report {report} {
  set path {}; set best {}; set best_slack {}
  foreach line [split $report "\n"] {
    if {[regexp {^\s*Startpoint:} $line]} { set path [list $line]; continue }
    if {$path eq ""} continue
    lappend path $line
    if {![regexp {^\s*([-+0-9.eE]+)\s+slack \((?:MET|VIOLATED)\)} $line -> slack]} continue
    if {[string is double -strict $slack] && ($best eq "" || $slack < $best_slack)} {
      set best $path
      set best_slack $slack
    }
    set path {}
  }
  return [list $best_slack $best]
}
# OpenSTA prints bus brackets without the Verilog escapes retained by OpenDB.
proc ot_postplace_db_terminal {blk method pin} {
  set term [$blk $method $pin]
  if {$term eq "NULL" || $term eq ""} {
    set term [$blk $method [string map {"\[" "\\\[" "\]" "\\\]"} $pin]]
  }
  return [expr {$term eq "" ? "NULL" : $term}]
}
# OpenDB may escape indices in the hierarchical instance name but retain the
# master pin's raw bus name. Resolve the two names independently after the
# complete-name lookup so existing flat names keep their normal precedence.
proc ot_postplace_db_iterm {blk pin} {
  set term [ot_postplace_db_terminal $blk findITerm $pin]
  if {$term ne "NULL"} { return $term }
  set split_at [string last / $pin]
  if {$split_at < 0} { return "NULL" }
  set inst [ot_postplace_db_terminal $blk findInst [string range $pin 0 [expr {$split_at - 1}]]]
  if {$inst eq "NULL"} { return "NULL" }
  return [ot_postplace_db_terminal $inst findITerm [string range $pin [expr {$split_at + 1}] end]]
}
# A full STA report prints instance/pin names (including hierarchical names and bus bits) and top-level ports.
# Measure the wires between those pins. Within one instance, the next wire starts at the output, not the input.
proc ot_postplace_path_geometry {blk path} {
  set dbu [expr {double([$blk getDbUnitsPerMicron])}]
  set previous {}; set first {}; set last {}
  set max_hop 0.0; set length 0.0; set stages 0
  foreach line $path {
    if {[string match "*data arrival time*" $line]} break
    if {![regexp {^\s*(?:[-+0-9.eE]+\s+)+[\^v]\s+(\S+)\s+\(([^)]+)\)} $line -> pin kind]} continue
    if {$kind in {in out}} {
      set term [ot_postplace_db_terminal $blk findBTerm $pin]
      if {$term eq "NULL" || ![llength [$term getBPins]]} { error "no placed port geometry for $pin" }
      set bounds [$term getBBox]
      set xy [list [$bounds xCenter] [$bounds yCenter]]
      set inst [list port $pin]
    } else {
      set term [ot_postplace_db_iterm $blk $pin]
      if {$term eq "NULL"} { error "no instance terminal for $pin" }
      lassign [$term getAvgXY] ok x y
      if {!$ok} { error "no placed pin geometry for $pin" }
      set xy [list $x $y]
      set inst [$term getInst]
      if {$previous ne $inst} { incr stages }
    }
    if {$previous ne {} && $previous ne $inst} {
      # The launch data pin follows the launch clock pin on the same instance.
      if {$first eq {}} { set first $last }
      lassign $last px py
      lassign $xy x y
      set hop [expr {(abs($x - $px) + abs($y - $py)) / $dbu}]
      set max_hop [expr {max($max_hop, $hop)}]
      set length [expr {$length + $hop}]
    }
    set previous $inst; set last $xy
  }
  set span 0.0
  if {$first ne {}} {
    lassign $first ax ay
    lassign $last bx by
    set span [expr {(abs($bx - $ax) + abs($by - $ay)) / $dbu}]
  }
  return [list $max_hop $length $span $stages]
}
# r268 (FABLE-FIX-HEAD-TYPES, hd_serdes sd2): OT_TT_SETUP_MEASURE=1 only reads the TT setup wns/tns of ODB in this same frame and exits;
# the run_kit step uses it on the WRITTEN repaired DB (a fresh session = what every later reader sees) before keeping it.
# FLOW-PLACEMEAS-1121 (FABLE-PD-QC-0840 item 4): at post-place the reset nets are not buffered yet, so reset recovery / removal
# (relay or local reset flop -> async pin) read -177 to -400k ps (QC x_fe_o: -176.66 placed, +551.17 post-hook CTS).  They are
# reported on their own OT_POSTPLACE_RECOVERY line and taken out of the setup number the stop reads (and of its worst path).
# CTS / GRT repair and sign-off still time them (the reset tree exists there).
proc ot_postplace_recovery {} {
  if {[catch {
    sta::redirect_string_begin
    set ot_rr_err [catch {report_checks -path_delay max -path_group asynchronous -group_path_count 1 -format full} ot_rr_msg]
    set ot_rr_rep [sta::redirect_string_end]
    if {$ot_rr_err} { error $ot_rr_msg }
    lassign [ot_postplace_worst_report $ot_rr_rep] ot_rr_s ot_rr_p
    if {$ot_rr_p eq ""} {
      puts "OT_POSTPLACE_RECOVERY wns none (no recovery path)"
    } else {
      set ot_rr_t [join $ot_rr_p "\n"]; set ot_rr_a "?"; set ot_rr_b "?"
      regexp {Startpoint:\s+(\S+)} $ot_rr_t -> ot_rr_a
      regexp {Endpoint:\s+(\S+)} $ot_rr_t -> ot_rr_b
      puts [format "OT_POSTPLACE_RECOVERY wns %.2f start=%s end=%s (reset recovery, reported only; not in the setup stop)" $ot_rr_s $ot_rr_a $ot_rr_b]
    }
  } err]} { puts "OT_POSTPLACE_RECOVERY wns ? (read failed: $err)" }
  set ::sta_recovery_removal_checks_enabled 0
}
if {[info exists ::env(OT_TT_SETUP_MEASURE)] && $::env(OT_TT_SETUP_MEASURE) eq "1"} {
  if {$ot_postplace} { ot_postplace_recovery }
  lassign [ot_tt_wns measure] ot_pw_wns
  # TOOL-RCCAL 11-29 (P-GRT-TT-NO-PATH-REPORT): OT_TT_PATH_DUMP = per-endpoint TT dump (tt_path_dump.tcl), OT_TT_PATH_REPORT = top-N
  # report_checks of this session; OT_TT_PATH_N (default 2000 dump / 50 report).  Diagnostics only: a failure here never changes the verdict.
  foreach {ot_pd_k ot_pd_p ot_pd_n} {OT_TT_PATH_DUMP ot_tt_path_dump 2000 OT_TT_PATH_REPORT ot_tt_path_report 50} {
    if {![info exists ::env($ot_pd_k)] || $::env($ot_pd_k) eq ""} continue
    if {$ot_pd_k eq "OT_TT_PATH_DUMP" && [info exists ::env(OT_TT_PATH_N)] && [string is integer -strict $::env(OT_TT_PATH_N)]} { set ot_pd_n $::env(OT_TT_PATH_N) }
    if {[catch {
      if {![llength [info procs ot_tt_path_dump]]} { source [file join [file dirname [file normalize [info script]]] tt_path_dump.tcl] }
      $ot_pd_p $::env($ot_pd_k) $ot_pd_n
    } ot_pd_err]} { puts "OT_TT_PATH_DUMP WARNING $ot_pd_k failed ($ot_pd_err)" }
  }
  # TOOL-RCCAL 11-29: OT_RC_WIRE_CAL_GRID = calibration grid (rc_wire_cal.py grid): lines "tag r_signal c_signal r_clock c_clock"
  # (kOhm/um, pF/um as set_wire_rc takes them); placement basis only.  Each line re-estimates this DB with that set_wire_rc and
  # writes <OT_TT_PATH_DUMP>.<tag> (rc_wire_cal.py fit picks the line that best matches the GRT-basis dump of the same DB).
  if {$ot_tt_rc eq "placement" && [info exists ::env(OT_RC_WIRE_CAL_GRID)] && [file exists $::env(OT_RC_WIRE_CAL_GRID)] && [info exists ::env(OT_TT_PATH_DUMP)]} {
    set fh [open $::env(OT_RC_WIRE_CAL_GRID)]; set ot_gl [split [read $fh] "\n"]; close $fh
    foreach ln $ot_gl {
      if {[llength $ln] != 5 || [string match "#*" $ln]} continue
      lassign $ln tg rs cs rk ck
      set_wire_rc -signal -resistance $rs -capacitance $cs
      set_wire_rc -clock -resistance $rk -capacitance $ck
      estimate_parasitics -placement
      ot_tt_wns "grid $tg"
      if {[catch {ot_tt_path_dump $::env(OT_TT_PATH_DUMP).$tg [expr {[info exists ::env(OT_TT_PATH_N)] ? $::env(OT_TT_PATH_N) : 2000}]} ot_ge]} { puts "OT_RC_WIRE_CAL_GRID WARNING $tg dump failed ($ot_ge)" }
    }
  }
  # FLOW-NOADV-R3 11-20 (PLACE-SETUP-STOP): OT_POSTPLACE_WORST=1 also names the worst path's start / end and its longest hop, total wire length and endpoint span in um. These diagnostics do not affect the timing result.
  if {$ot_postplace} {
    set ot_pw_s "?"; set ot_pw_e "?"
    if {[catch {
      sta::redirect_string_begin
      report_checks -path_delay max -group_path_count 1 -format full
      lassign [ot_postplace_worst_report [sta::redirect_string_end]] ot_pw_slack ot_pw_path
      if {$ot_pw_path eq "" || abs($ot_pw_slack - $ot_pw_wns) > 0.02} {
        error "reported path slack $ot_pw_slack does not identify measured WNS $ot_pw_wns"
      }
      set ot_pw_txt [join $ot_pw_path "\n"]
      regexp {Startpoint:\s+(\S+)} $ot_pw_txt -> ot_pw_s
      regexp {Endpoint:\s+(\S+)} $ot_pw_txt -> ot_pw_e
      lassign [ot_postplace_path_geometry [ord::get_db_block] $ot_pw_path] ot_pw_hop ot_pw_len ot_pw_span ot_pw_n
      puts [format "OT_POSTPLACE_WORST start=%s end=%s hop_um=%.1f path_um=%.1f span_um=%.1f stages=%d" $ot_pw_s $ot_pw_e $ot_pw_hop $ot_pw_len $ot_pw_span $ot_pw_n]
    } ot_pw_err]} { puts "OT_POSTPLACE_WORST start=$ot_pw_s end=$ot_pw_e hop_um=? (worst path read failed: $ot_pw_err)" }
  }
  exit 0
}
# FLOW-FIX-2045 (COORD lever 8, FABLE-CLOSURE: S81 lepe proof5 ran 9 h / 3,200 repair iterations flat at -270 and left no DB): the repair is run in chunks of OT_REPAIR_CHUNK iterations
# (default 200) and ends when neither measured slack improved by 1 ps over OT_REPAIR_STALL_CHUNKS chunks (default 3), when the wall time OT_REPAIR_MAX_S (default 7200 s, 0 = off) is used,
# or when the old total cap is reached.  The caller then writes its DB and reports as if the repair had converged; "OT_REPAIR_STALL" / "OT_REPAIR_WALLCAP" lines name why it stopped.
proc ::ot_bounded_repair {label run_chunk measure total} {
  set chunk 200; set stall_n 3; set max_s 7200
  if {[info exists ::env(OT_REPAIR_CHUNK)] && [string is integer -strict $::env(OT_REPAIR_CHUNK)] && $::env(OT_REPAIR_CHUNK) > 0} { set chunk $::env(OT_REPAIR_CHUNK) }
  if {[info exists ::env(OT_REPAIR_STALL_CHUNKS)] && [string is integer -strict $::env(OT_REPAIR_STALL_CHUNKS)] && $::env(OT_REPAIR_STALL_CHUNKS) > 0} { set stall_n $::env(OT_REPAIR_STALL_CHUNKS) }
  if {[info exists ::env(OT_REPAIR_MAX_S)] && [string is integer -strict $::env(OT_REPAIR_MAX_S)]} { set max_s $::env(OT_REPAIR_MAX_S) }
  set t0 [clock seconds]; set done 0; set stall 0; set ::ot_repair_abort 0
  lassign [{*}$measure] best_s best_h
  while {$done < $total} {
    set n [expr {min($chunk, $total - $done)}]
    {*}$run_chunk $n
    incr done $n
    lassign [{*}$measure] s h
    set better 0
    if {$s ne "" && $best_s ne "" && $s > $best_s + 1.0} { set better 1 }
    if {$h ne "" && $best_h ne "" && $h > $best_h + 1.0} { set better 1 }
    if {$s ne "" && ($best_s eq "" || $s > $best_s)} { set best_s $s }
    if {$h ne "" && ($best_h eq "" || $h > $best_h)} { set best_h $h }
    if {$better} { set stall 0 } else { incr stall }
    if {($s eq "" || $s >= 0) && ($h eq "" || $h >= 0)} { break }
    if {$::ot_repair_abort} {
      puts "OT_REPAIR_ABORT $label stop after $done iterations: the chunk could not be repaired (route / estimate); the DB reached so far is kept (setup $s hold $h)"
      break
    }
    if {$stall >= $stall_n} {
      puts "OT_REPAIR_STALL $label stop after $done iterations: slack improved < 1 ps in the last $stall chunks of $chunk (setup $s hold $h)"
      break
    }
    if {$max_s > 0 && [clock seconds] - $t0 >= $max_s} {
      puts "OT_REPAIR_WALLCAP $label stop after $done iterations, [expr {[clock seconds] - $t0}] s (cap $max_s s; setup $s hold $h)"
      break
    }
  }
  return $done
}
# FLOW-FIX-2045 (COORD, HEAD hd_tile tilecomb3s: RSZ-0074 inside repair_timing aborted the step and the flow kept the UNREPAIRED DB, WNS -78 -> -642): the error is caught PER CHUNK.  The DB reached so far (every
# chunk that improved) stays in this session; the route / estimate of the touched nets is repaired with the ladder of ot_tt_est_after_repair (incremental re-route, then full global_route); the repair then goes on with
# the next chunk, or stops (OT_REPAIR_ABORT, ::ot_repair_abort) when the route cannot be repaired.  The DB is written either way, so an improved chunk is never thrown away.  Any other error still propagates.
# HOLD-TWOSCENE: hold only; -setup_margin = TT setup slack every hold buffer must leave (a negative-setup path gets none)
proc ::ot_hold2_call {mg n} {
  repair_timing {*}$::ot_ms_hold_args -setup_margin $mg -max_buffer_percent 100 -verbose -max_iterations $n
}
proc ::ot_tt_chunk {mg extra n} {
  if {![catch {
  # CTS-MULTISCENE-R1 (COORD 11-29): the two-scene call uses the r1 options (last gasp on, buffer cap 100 %) so it does not give up TT setup
  # to repair FF hold; the TT-only call keeps its options
  set ot_opts [expr {[info exists ::ot_ms_hold_args] && [llength $::ot_ms_hold_args] ? {-max_buffer_percent 100} : {-skip_last_gasp}}]
  if {[info exists ::ot_h2] && $::ot_h2} {
    ::ot_hold2_call $mg $n
  } else {
  repair_timing -setup -setup_margin $mg -repair_tns 100 {*}$ot_opts -verbose {*}$extra {*}[expr {[info exists ::ot_ms_hold_args] ? $::ot_ms_hold_args : {}}] -max_iterations $n
  }
  } err]} { return }
  if {![string match "*RSZ-0074*" $err]} { error $err }
  puts "OT_TT_SETUP_REPAIR WARNING RSZ-0074 inside repair_timing ($err): keeping the DB reached so far, repairing the route / estimate"
  # FLEET-WATCH-1400 (FABLE-FIX-S81-LEPE BUG 11-20 14:03, proof6 lepe_mu_LP__t2: 'Failed to build tree from global routes for pin wire155183/Y and net net155182'): the net the message names
  # (a rebuffered net whose guide could not be restored) is set dont_touch BEFORE the re-route, so the next chunk does not rebuild the same net and die on it again.  More than
  # (OpenROAD quotes the net in the message: net 'net155182', the regexp strips the quotes) OT_TT_DONT_TOUCH_MAX (default 25) such nets = the route cannot be trusted: the repair stops and keeps its DB.
  if {![info exists ::ot_dont_touch]} { set ::ot_dont_touch {} }
  if {[regexp {and net '?([^' ]+)'? at grid} $err -> ot_nn]} {
    if {[catch {set_dont_touch [get_nets $ot_nn]} ot_e3]} {
      puts "OT_TT_SETUP_REPAIR WARNING dont_touch of net $ot_nn failed ($ot_e3)"
    } else {
      lappend ::ot_dont_touch $ot_nn
      puts "OT_TT_SETUP_REPAIR RSZ-0074 net $ot_nn set dont_touch ([llength $::ot_dont_touch] so far), repair resumes after the re-route"
    }
    set ot_dmax 25; if {[info exists ::env(OT_TT_DONT_TOUCH_MAX)] && [string is integer -strict $::env(OT_TT_DONT_TOUCH_MAX)]} { set ot_dmax $::env(OT_TT_DONT_TOUCH_MAX) }
    if {[llength $::ot_dont_touch] > $ot_dmax} {
      puts "OT_TT_SETUP_REPAIR WARNING more than $ot_dmax nets failed RSZ-0074: the repair stops, the DB reached so far is kept"
      set ::ot_repair_abort 1
    }
  }
  if {[catch {ot_tt_est_after_repair} err2]} {
    puts "OT_TT_SETUP_REPAIR WARNING route not repairable after the chunk ($err2): the repair stops, the DB reached so far is kept"
    set ::ot_repair_abort 1
  }
}
proc ::ot_tt_measure {} { if {[info exists ::ot_h2] && $::ot_h2} { return [list "" [sta::worst_slack -min]] }
  return [list [sta::worst_slack -max] [expr {[info exists ::ot_ms] && $::ot_ms ? [sta::worst_slack -min] : ""}]] }
# CTS-MULTISCENE: the FF hold half of the single repair call (empty = the TT-only call)
set ::ot_ms_hold_args [expr {$ot_ms ? [list -hold -hold_margin $ot_ms_hm] : {}}]
# FAM-KV-IOPC-R3 11-21 (KV-032 class, DPL-0033 at 5_3_fillcell): repair_timing resizes FIRM cells IN PLACE (SizeUpMove) and the
# detailed_placement below never moves a FIRM cell, so an upsized FIRM cell that grew into its FIRM neighbour stays overlapped through
# route; only the route-stage check_placement sees it.  kv3_io_cor_v1 (11-21): the GRT-RC pass upsized the FIRM ring flop
# u_cland_ft5_i/u_ring.dch[1].sd_c[81] DFFLQNx1 -> x2 (+1 site) onto sd_c[219] (wns -10.35 -> +8.24), 1 overlap, FAIL_route.
# The 3_5 CLAND_RELEASE_GROWN scan (gen_phys) does the same job before place DPL only.  Here: the FIRM std cells are recorded before
# the repair; a FIRM cell whose master got WIDER and now overlaps another fixed cell in its row goes to PLACED for this DPL only (DPL
# moves it to the nearest free site) and back to FIRM after it.  Every other cell is untouched; a legal kit is unchanged.
proc ::ot_firm_widths {blk} {
  set w [dict create]
  foreach i [$blk getInsts] {
    if {[$i getPlacementStatus] ne "FIRM"} continue
    set m [$i getMaster]
    if {[$m isBlock]} continue
    dict set w [$i getName] [$m getWidth]
  }
  return $w
}
proc ::ot_firm_grown_release {blk before} {
  set rows [dict create]
  foreach i [$blk getInsts] {
    if {[$i getPlacementStatus] ni {FIRM LOCKED FIXED COVER}} continue
    if {[[$i getMaster] isBlock]} continue
    set b [$i getBBox]
    dict lappend rows [$b yMin] [list [$b xMin] [$b xMax] $i]
  }
  set rel [dict create]
  dict for {y l} $rows {
    set px -1; set pi ""
    foreach e [lsort -integer -index 0 $l] {
      lassign $e x0 x1 i
      if {$pi ne "" && $x0 < $px} {
        foreach c [list $i $pi] {
          set n [$c getName]
          if {[$c getPlacementStatus] eq "FIRM" && [dict exists $before $n] && [[$c getMaster] getWidth] > [dict get $before $n]} { dict set rel $n $c }
        }
      }
      if {$x1 > $px} { set px $x1; set pi $i }
    }
  }
  dict for {n c} $rel { $c setPlacementStatus PLACED }
  puts "OT_FIRM_GROWN released [dict size $rel] FIRM cells the repair upsized in place onto a fixed neighbour, for DPL[expr {[dict size $rel] ? ": [lrange [dict keys $rel] 0 4]" : ""}]"
  return [dict values $rel]
}
proc ::ot_firm_grown_refirm {cells} {
  foreach c $cells { $c setPlacementStatus FIRM }
  if {[llength $cells]} { puts "OT_FIRM_GROWN re-FIRMed [llength $cells] cells after DPL" }
}
lassign [ot_tt_wns before] w0 t0
# CTS-MULTISCENE-R1: the two-scene session defaults to the r1 setup margin (20 ps) unless OT_TT_SETUP_MARGIN is set
set mg [expr {$ot_ms ? 20 : 0}]; if {[info exists ::env(OT_TT_SETUP_MARGIN)] && $::env(OT_TT_SETUP_MARGIN) ne ""} { set mg $::env(OT_TT_SETUP_MARGIN) }
if {$ot_h2} { set mg 0; set ot_tt_design 0; if {[info exists ::env(OT_HOLD2_SETUP_MARGIN)] && [string is double -strict $::env(OT_HOLD2_SETUP_MARGIN)]} { set mg $::env(OT_HOLD2_SETUP_MARGIN) } }
set extra {}; if {[info exists ::env(OT_TT_SETUP_ARGS)]} { set extra $::env(OT_TT_SETUP_ARGS) }
# KVT-LOOPSTRIP 12-01 (loop_strip.tcl): stranded repeater loops on failing paths (cells moved after their nets were buffered:
# CTS hop-latch seats, DPL) are removed and re-buffered BEFORE the repair.  CTS stage only (placement RC; the GRT basis has guides).
# Stripping runs after the "before" measure, so the keep step judges the strip and the repair together.  OT_LOOP_STRIP=0 = off.
set ot_ls 0
if {$ot_tt_rc eq "placement" && !$ot_postplace && [file exists [file join [file dirname [file normalize [info script]]] loop_strip.tcl]]} {
  source [file join [file dirname [file normalize [info script]]] loop_strip.tcl]
  set ot_ls [ot_loop_strip cts]
}
set n0 [llength [get_cells *]]
set ot_ms_h0 ""
if {$ot_ms} { set ot_ms_h0 [sta::worst_slack -min]; puts [format "OT_CTS_MULTISCENE before FF hold wns %.2f tns %.2f (reg-to-reg)" $ot_ms_h0 [sta::total_negative_slack -min]] }
if {$w0 < $mg || $ot_tt_design || $ot_ls || ($ot_ms && $ot_ms_h0 < $ot_ms_hm)} {
  # GRT-RC mode works on a routed-guide DB: route the changed nets incrementally (as ORFS wraps repair_timing in the GRT stage) so every
  # new buffer / resized net keeps a guide for detail route; -allow_congestion = the kit's own GRT policy (GRT-0232 class)
  if {$ot_tt_rc eq "grt"} {
    source /work/grt_pg_replay.tcl
    ot_grt_pg_replay_begin /work
    global_route -start_incremental -allow_congestion
  }
  # FIRM-GROWN-DESIGN (FRK-DPL 12-03, kv3_hgi_v5): the widths are recorded before repair_design too.  Recorded after it,
  # the FIRM landing inverter repair_design upsized (INVx1 -> x2) onto a tap cell was "not grown": released 0, DPL-0033 at GRT.
  set ot_fw [::ot_firm_widths [ord::get_db_block]]
  if {$ot_tt_design} {
    # CTS-MULTISCENE-R1: TT slew / cap margins of the r1 recipe in the two-scene session
    if {$ot_ms} { repair_design -slew_margin 50 -cap_margin 20 -verbose } else { repair_design -verbose }
    # TT-DESIGN-REEST-1123 (rc45, S81 serdes__t2): repair_design with 0 changes left the parasitics stale (WNS -305 -> -430 placement,
    # -284 -> -460 GRT) and the repair_timing after it died in sta::PathExpanded::expand (SIGSEGV, rc 139, both steps unrepaired).
    # A re-estimate restores the true timing (-305 exactly) and repair_timing then runs (-305 -> -232, rc 0).
    ot_tt_est
    ot_tt_wns after_design
  }
  # r268: the GRT-stage pass must not rebuild fanouts the place stage split (sd2: 26 buffers removed, 11 pins / 20 fF -> 42 pins / 103 fF = +412 ps);
  # -skip_buffer_removal unless the caller's OT_TT_SETUP_ARGS already says so
  if {$ot_tt_rc eq "grt" && [lsearch -exact $extra -skip_buffer_removal] < 0} { lappend extra -skip_buffer_removal }
  set ot_tt_total 4000; if {[info exists ::env(OT_MAX_ITERATIONS)] && [string is integer -strict $::env(OT_MAX_ITERATIONS)]} { set ot_tt_total $::env(OT_MAX_ITERATIONS) }
  ot_bounded_repair tt_setup_repair [list ::ot_tt_chunk $mg $extra] ::ot_tt_measure $ot_tt_total
  if {[catch {
    set ot_fg [::ot_firm_grown_release [ord::get_db_block] $ot_fw]
    detailed_placement
    ::ot_firm_grown_refirm $ot_fg
    # OVERLAP-FIX 12-24 (QC-PIPE-RTL / COORD, glue g2: 6 wire* repair buffers left overlapping 4 locked taps and each other, check_placement rc 1, the router never repairs it):
    # no db leaves this step with an overlap.  Moves only movable cells (PLACED, not tap / fill / macro / clock) to the nearest free site; the GRT incremental
    # route session is still open here, so the nets of the moved cells are routed by the -end_incremental below.  A pair with no movable cell, or anything left = stop (exit 6, db saved).
    # What run_kit.sh does with that exit 6: CTS stage = FAIL_POSTCTS CTS_REPAIR_TCL_ERROR (step rc 6), rc 4, the kit STOPS, 4_cts.odb stays unrepaired (a kit with known overlaps must
    # not go on); GRT stage = FALLBACK, 5_1_grt.odb stays the unrepaired db and the kit goes on, the log carries `OVERLAP LEFT <n>` and the check_placement before detailed route catches it.
    set ::ot_ov_stop ""
    if {[file exists /work/ot_overlap_fix.tcl]} {
      source /work/ot_overlap_fix.tcl
      if {[catch {::ot_overlap_fix tt_setup_repair -grt 0 -fail_db "$::env(ODB).overlap_fail.odb"} ::ot_ov_stop]} { puts "OT_TT_SETUP_REPAIR $::ot_ov_stop" } else { set ::ot_ov_stop "" }
    } else {
      puts "OT_OVERLAP_FIX SKIPPED: ot_overlap_fix.tcl is not staged in this kit (kit generated before the OVERLAP-FIX change): overlaps are NOT checked"
    }
    if {$ot_tt_rc eq "grt"} {
      global_route -end_incremental -allow_congestion
      ot_grt_pg_replay_end
    }
    ot_tt_est_after_repair
    # after any re-route, so the guide holds the final routes  (a comment may NOT trail an if body on the same line: Tcl reads it as extra if-arguments and the whole step dies)
    if {$ot_tt_rc eq "grt" && [info exists ::env(OT_TT_SETUP_GUIDE)] && $::env(OT_TT_SETUP_GUIDE) ne ""} { write_guides $::env(OT_TT_SETUP_GUIDE) }
  } perr]} {
    puts "OT_TT_SETUP_REPAIR WARNING a step after the repair failed ($perr): the repaired DB is written anyway; the keep step measures it in a fresh session and decides"
    # TOOL-RCCAL 11-29 (P-TTREPAIR-GRT-EST0005, QC glue 1129003023): on the GRT basis the failed step was the incremental re-route
    # (GRT-0228 'edge usage 65535' in global_route -end_incremental), so the written DB had no global routes: the fresh measure session
    # died 'EST-0005 Run global_route before estimating parasitics' and the gate judged the UNREPAIRED DB (-192.66; repaired -180.29).
    # The step now (1) re-routes the whole design (full global_route, the PG replay of this scene still active) and estimates again,
    # (2) always removes the temporary PG geometry before write_db, and (3) fails CLOSED when the route cannot be rebuilt: no DB is
    # written, exit 5, so the run_kit step keeps the unrepaired DB with its FAIL line instead of a DB that cannot be measured.
    if {$ot_tt_rc eq "grt"} {
      set ot_rr [catch {
        # a scene whose PG replay was already cleaned failed after its re-route: estimate again only (a re-route now would ignore the PG tracks)
        if {![info exists ::ot_grt_pg_replay_cleaned]} { global_route -allow_congestion }
        ot_tt_est
        if {[info exists ::env(OT_TT_SETUP_GUIDE)] && $::env(OT_TT_SETUP_GUIDE) ne ""} { write_guides $::env(OT_TT_SETUP_GUIDE) }
      } ot_rr_err]
      if {[catch {ot_grt_pg_replay_end} ot_pe_err]} { puts "OT_TT_SETUP_REPAIR WARNING PG replay cleanup failed ($ot_pe_err)"; set ot_rr 1; set ot_rr_err "PG replay cleanup: $ot_pe_err" }
      if {$ot_rr} {
        puts "OT_TT_SETUP_REPAIR FAIL_CLOSED grt: the post-repair route could not be rebuilt ($ot_rr_err); no DB written (the unrepaired DB stays)"
        exit 5
      }
      puts "OT_TT_SETUP_REPAIR RECOVERED grt: full global_route after the failed post-repair step; the written DB carries its global routes"
    }
  }
}
if {[catch {ot_tt_wns after} ot_tt_r]} {
  puts "OT_TT_SETUP_REPAIR WARNING final measure failed ($ot_tt_r): wns / tns of the written DB unknown here"
  set ot_tt_r [list $w0 $t0]
}
lassign $ot_tt_r w1 t1
if {$ot_ms && ![catch {set ot_ms_h1 [sta::worst_slack -min]}]} { puts [format "OT_CTS_MULTISCENE after FF hold wns %.2f tns %.2f; TT setup wns %.2f" $ot_ms_h1 [sta::total_negative_slack -min] $w1] }
if {$ot_h2} {
  set ot_h2_wt 0.5; if {[info exists ::env(OT_HOLD2_SETUP_TOL_PS)] && [string is double -strict $::env(OT_HOLD2_SETUP_TOL_PS)]} { set ot_h2_wt $::env(OT_HOLD2_SETUP_TOL_PS) }
  set ot_h2_tt 1.0; if {[info exists ::env(OT_HOLD2_TNS_TOL_PS)] && [string is double -strict $::env(OT_HOLD2_TNS_TOL_PS)]} { set ot_h2_tt $::env(OT_HOLD2_TNS_TOL_PS) }
  puts [format "OT_HOLD2 hold wns %.2f -> %.2f tns %.2f; TT setup wns %.2f -> %.2f tns %.2f -> %.2f; +%d cells; setup_margin %g" $ot_ms_h0 [sta::worst_slack -min] [sta::total_negative_slack -min] $w0 $w1 $t0 $t1 [expr {[llength [get_cells *]] - $n0}] $mg]
  if {$w1 < $w0 - $ot_h2_wt || $t1 < $t0 - $ot_h2_tt} {
    puts [format "OT_HOLD2 REJECT: TT setup fell (wns %.2f -> %.2f, guard %.2f; tns %.2f -> %.2f, guard %.2f): no DB written" $w0 $w1 $ot_h2_wt $t0 $t1 $ot_h2_tt]
    if {[info exists ::ot_grt_pg_replay_cleaned] == 0} { catch {ot_grt_pg_replay_end} }
    exit 6
  }
  puts "OT_HOLD2 KEEP"
}
if {[info exists ::ot_ov_stop] && $::ot_ov_stop ne ""} {
  puts "OT_OVERLAP_FIX STOP: the step ends without a kept db ($::ot_ov_stop); the db with the overlaps is saved as the .overlap_fail.odb named above"
  if {[info exists ::ot_grt_pg_replay_cleaned] == 0} { catch {ot_grt_pg_replay_end} }
  exit 6
}
puts "OT_TT_SETUP_REPAIR cells [expr {[llength [get_cells *]] - $n0}] added; wns [format %.2f $w0] -> [format %.2f $w1] tns [format %.2f $t0] -> [format %.2f $t1]"
set out $::env(ODB); if {[info exists ::env(OUT)] && $::env(OUT) ne ""} { set out $::env(OUT) }
if {$ot_tt_vclk ne "" && ![ot_vclk_tt_check $ot_tt_vclk]} {
  # run_kit.sh reloads OUT, tt_setup_keep.py sees no change and keeps the input database; the new guide would not belong to it
  if {[file normalize $out] ne [file normalize $::env(ODB)]} { file copy -force $::env(ODB) $out }
  if {[info exists ::env(OT_TT_SETUP_GUIDE)] && $::env(OT_TT_SETUP_GUIDE) ne ""} { file delete $::env(OT_TT_SETUP_GUIDE) }
  puts "OT_TT_SETUP_REPAIR repaired database dropped (clock arrival moved)"
  exit 0
}
write_db $out
puts "OT_TT_SETUP_REPAIR wrote $out"
