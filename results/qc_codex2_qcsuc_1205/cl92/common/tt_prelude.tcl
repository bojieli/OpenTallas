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
