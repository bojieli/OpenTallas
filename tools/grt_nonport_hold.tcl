# Opt-in GRT-only nonport hold repair. Source this file literally at the END of
# PRE_GLOBAL_ROUTE_TCL, after any existing repair_timing_helper/HB4 wrapper.
# No change unless OT_GRT_NONPORT_HOLD=1. Normal sign-off still sees every path.
if {![info exists ::env(OT_GRT_NONPORT_HOLD)] || $::env(OT_GRT_NONPORT_HOLD) in {"" 0 false}} { return }
if {$::env(OT_GRT_NONPORT_HOLD) ne "1"} { error "OT_GRT_NONPORT_HOLD requires 0 or 1" }
# STAGE1 (S81-DISPATCH 12-07; leaf t17, a HEAD arm): this adapter only steers the GRT HOLD repair.  When the run skips incremental repair
# (stage 1: SKIP_INCREMENTAL_REPAIR=1 / OT_S1) there is no repair to steer, so it must not demand the FF repair session (older kit runners do
# not pass OT_GRT_NONPORT_HOLD=0 with it and the kit died at 5_1_grt).
if {([info exists ::env(SKIP_INCREMENTAL_REPAIR)] && $::env(SKIP_INCREMENTAL_REPAIR) eq "1") || ([info exists ::env(OT_S1)] && $::env(OT_S1) ne "")} {
  puts "OT_GRT_NONPORT off: no incremental repair in this run (stage 1; timing is stage 2)"
  return
}
if {[info exists ::ot_grt_nonport_installed]} { return }
# S81-COL-GRT-PORT 11-17 (COORD, FABLE-PD-S81-1100 B3): opt-in OT_GRT_PORT_HOLD_INCLUDE=1 keeps the adapter installed but stops excluding the
# input-port DATA starts: the GRT hold repair then sees them (at the kit's OT_HOLD_FF_MARGIN, which gen_phys floors at
# OT_GRT_PORT_HOLD_MARGIN_PS), so a family stops relying on the pre-GRT port margin alone (port hold lost 18.6 ps placement RC -> route).
# Native session: no set_false_path -hold -from inputs.  Two-mode session: OT_HOLD_REPAIR_SCOPE is the explicit empty value (all paths).
# WAVE-PILOT-FIX 11-19 (col_h9_r1 pv36da905c a2, generated 11-18 11:40 BEFORE the 11-18 lever 3): such kits carry OT_GRT_PORT_HOLD_INCLUDE = 1 in config.mk (item_env margin alone used to set it) and the
# adapter then repaired every input-port end (1,491, hours).  Port inclusion now needs the explicit marker OT_GRT_PORT_HOLD_PORTS = 1 too, which gen writes only for the explicit opt-in.
set ::ot_grt_port_include [expr {[info exists ::env(OT_GRT_PORT_HOLD_INCLUDE)] && $::env(OT_GRT_PORT_HOLD_INCLUDE) eq "1" && [info exists ::env(OT_GRT_PORT_HOLD_PORTS)] && $::env(OT_GRT_PORT_HOLD_PORTS) eq "1"}]

set ::ot_grt_native_sdc [file join [file dirname [file normalize [info script]]] constraint.sdc]
# NATIVE-PAD-HOLD 11-29 (C-PMA-PORT-HOLD): full names of the input ports the kit's golden SDC declares as native pad inputs
# ("# OT_NATIVE_PAD_INPUT <clock> <selector> <min> <max>", pad_clock.py).  No parent peer view launches them, so their FF hold
# is local: they are never excepted from a hold repair.  No file or no declaration: empty (unchanged behaviour).
proc ot_grt_native_pads {sdc} {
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

# Native FF scope follows ot_prd_hold_scope's full-precision SDC restoration.
# Only input DATA starts are excluded; no output/internal/macro exception.
proc ot_grt_nonport_native_scope {body} {
  set dir [expr {[info exists ::env(RESULTS_DIR)] ? $::env(RESULTS_DIR) : [pwd]}]
  set stem [file join $dir ot_grt_nonport_[pid]_[clock clicks]]
  set before ${stem}_before.sdc
  set after ${stem}_after.sdc
  write_sdc -digits 17 -no_timestamp $before
  set clock_sources [dict create]
  foreach clock [all_clocks] {
    foreach source [get_property $clock sources] { dict set clock_sources [get_full_name $source] 1 }
  }
  set inputs {}
  set native [ot_grt_native_pads $::ot_grt_native_sdc]
  foreach port [all_inputs] {
    set name [get_full_name $port]
    if {![dict exists $clock_sources $name] && ![dict exists $native $name]} { lappend inputs $port }
  }
  if {[dict size $native]} { puts "OT_GRT_NONPORT native pad inputs [dict size $native] stay in the hold repair (no parent peer view)" }
  puts "OT_GRT_NONPORT begin native_ff input_ports=[llength $inputs] excluded_output_ports=0"
  try {
    if {[llength $inputs] && !$::ot_grt_port_include} { set_false_path -hold -from $inputs }
    return [uplevel 1 $body]
  } finally {
    if {[llength $inputs] && !$::ot_grt_port_include} { unset_path_exceptions -hold -from $inputs }
    # Replay the complete original SDC: removing an overlapping temporary
    # exception may split an original one, and clock/IO precision must survive.
    read_sdc $before
    write_sdc -digits 17 -no_timestamp $after
    set fb [open $before r]; set tb [read $fb]; close $fb
    set fa [open $after r]; set ta [read $fa]; close $fa
    if {$tb ne $ta} { error "OT_GRT_NONPORT restore differs: retained $before $after" }
    puts "OT_GRT_NONPORT restored exact FF SDC (port hold remains visible)"
    if {![info exists ::env(OT_HOLD_SCOPE_KEEP_SDC)] || $::env(OT_HOLD_SCOPE_KEEP_SDC) ne "1"} {
      file delete $before $after
    }
  }
}
proc ot_grt_nonport_mm_call {args} {
  if {![info exists ::ot_mm_synced] || ![info exists ::ot_mm_stage] || $::ot_mm_stage ne "4_cts.sdc"} {
    error "OT_GRT_NONPORT requires a synced GRT 4_cts.sdc FF repair session"
  }
  set had [info exists ::env(OT_HOLD_REPAIR_SCOPE)]
  if {$had} { set previous $::env(OT_HOLD_REPAIR_SCOPE) }
  set ::env(OT_HOLD_REPAIR_SCOPE) [expr {$::ot_grt_port_include ? "" : "nonport"}]
  try {
    # Existing ot_repair_timing separates untouched TT setup from scoped FF
    # hold and uses ot_hold_repair_scope's exact FF SDC/mode restoration.
    return [uplevel 1 [list ::ot_grt_nonport_mm_original {*}$args]]
  } finally {
    if {$had} { set ::env(OT_HOLD_REPAIR_SCOPE) $previous } else { unset ::env(OT_HOLD_REPAIR_SCOPE) }
  }
}
if {[info exists ::ot_mm_active] && $::ot_mm_active} {
  if {![llength [info procs ::ot_repair_timing]] || ![llength [info procs ::ot_hold_repair_scope]] ||
      ![info exists ::ot_hold_scope_supported_modes] || "nonport" ni $::ot_hold_scope_supported_modes} {
    error "OT_GRT_NONPORT requires matching nonport-capable orfs_hold_mm.tcl"
  }
  rename ::ot_repair_timing ::ot_grt_nonport_mm_original
  proc ::ot_repair_timing {args} { return [uplevel 1 [list ot_grt_nonport_mm_call {*}$args]] }
  set ::ot_grt_nonport_installed mm
} else {
  if {![info exists ::env(OT_VCLK_CORNER)] || [string tolower $::env(OT_VCLK_CORNER)] ne "ff" ||
      ([info exists ::env(CORNER)] && [string toupper $::env(CORNER)] ni {BC FF})} {
    error "OT_GRT_NONPORT native session must explicitly select FF (OT_VCLK_CORNER=ff, CORNER=BC)"
  }
  if {![llength [info procs ::repair_timing_helper]]} {
    error "OT_GRT_NONPORT PRE_GLOBAL_ROUTE requires existing repair_timing_helper"
  }
  rename ::repair_timing_helper ::ot_grt_nonport_helper_original
  proc ::repair_timing_helper {args} {
    return [ot_grt_nonport_native_scope [list ::ot_grt_nonport_helper_original {*}$args]]
  }
  set ::ot_grt_nonport_installed native_ff
}
puts "OT_GRT_NONPORT installed $::ot_grt_nonport_installed; hold input starts only; reg-to-output/internal retained"
if {$::ot_grt_port_include} { puts "OT_GRT_PORT_HOLD input-port starts INCLUDED in the GRT hold repair (OT_GRT_PORT_HOLD_INCLUDE=1)" }

