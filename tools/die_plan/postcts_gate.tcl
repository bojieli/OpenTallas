# postcts_gate.tcl -- FLOW 2026-10-25 post-CTS gate before route (GEOM-REVIEW / GEOM-REVIEW-2 [FLOW] 05:00).
# One corner per run (env OT_CORNER = TT | FF): 4_cts.odb, kit SDC with the vclk bound for THAT corner
# (OT_VCLK_TT / OT_VCLK_FF), placement parasitics on the kit's RC basis (LAYER_PARASITICS_FILE, the RCX-calibrated
# setRC_rcx.tcl by default), propagated clocks.  Pin-register set = the registers the sign-off clock check uses
# (fanout of the data inputs, fanin of the outputs).  Writes /work/postcts_gate_<corner>.json:
#   pin-reg CK arrival mean / min / max / n, bound I, |mean - bound|, setup / hold WNS (estimate), verdict.
# Band |mean - bound| > OT_POSTCTS_TOL (default 20 ps): ADVISORY since OWNER 11-03 (only sign-off blocks); FAIL only with
# OT_POSTCTS_BAND_GATE=1 or when no pin register was measured.
set C $::env(OT_CORNER)
# outside make (runner calls openroad directly): take the kit exports from /work/config.mk
if {[file exists /work/config.mk]} {
  set fh [open /work/config.mk]
  foreach ln [split [read $fh] "\n"] {
    if {[regexp {^export\s+(OT_VCLK_TT|OT_VCLK_FF|LAYER_PARASITICS_FILE|OT_RC_SIGNAL|OT_RC_SIGNAL_SCALE)\s*\??=\s*(\S+)} $ln -> k v] && ![info exists ::env($k)]} {
      set ::env($k) $v
    }
  }
  close $fh
}
set c [string tolower $C]
# Private gate state (PATH-QC 2026-10-25): every external file sourced below (LAYER_PARASITICS_FILE, clock_family.tcl,
# pinreg_measure.tcl, SDC) runs at global scope.  A kit RC wrapper's `foreach {l r c}` layer loop left c = 1.62979E-01,
# so TT and FF both wrote /work/postcts_gate_1.62979E-01.json and FF overwrote the TT evidence (VMR vmr_readiness 10-25).
# The corner, its file tag, bound and tol are captured here once and only these ot_pg_* copies are used afterwards.
if {$C ni {TT FF SS}} {error "postcts: OT_CORNER must be TT, FF or SS, got $C"}
set ot_pg_C $C
set ot_pg_c $c
# The exact staged plan may declare the mean insertion band a design target
# (12.3a); missing/malformed measurements remain fatal in either policy.
set ot_pg_band_policy [exec python3 -c {
import sys
sys.path.insert(0, "/work")
import core_clock_band
print(core_clock_band.band_policy("/work"))
}]
# BEGIN embedded exact library selector
# Resolve the exact libraries selected by this kit's ORFS make configuration.
# No directory glob or installed-version fallback is permitted.
proc ot_lib_json_string {value} {
  return "\"[string map [list \\ \\\\ \" \\\" \n \\n \r \\r \t \\t] $value]\""
}
proc ot_lib_validate {corner files} {
  if {$corner ni {TT FF SS}} {error "OT_TIMING_LIBS: unsupported corner $corner"}
  if {![llength $files]} {error "OT_TIMING_LIBS: empty exact library list"}
  set seen {}; set groups {}; set present {}
  foreach f $files {
    if {[file pathtype $f] ne "absolute"} {error "OT_TIMING_LIBS: relative library $f"}
    if {[regexp {[*?\[\]$]} $f] || ![file isfile $f]} {error "OT_TIMING_LIBS: missing or unresolved library $f"}
    set path [file normalize $f]
    if {[dict exists $seen $path]} {error "OT_TIMING_LIBS: duplicate library $f"}
    dict set seen $path 1
    if {[regexp {^asap7sc7p5t_([^_]+)_(RVT|LVT|SLVT)_(TT|FF|SS)_nldm_} [file tail $f] -> group vt actual]} {
      if {$actual ne $corner} {error "OT_TIMING_LIBS: wrong corner $f"}
      set key $group/$vt
      if {[dict exists $groups $key]} {error "OT_TIMING_LIBS: ambiguous installed versions for $key"}
      dict set groups $key $path
      dict set present $group 1
    } elseif {[regexp -nocase {_(tt|ff|ss|typ)\.lib(?:\.gz)?$} [file tail $f] -> actual]} {
      set actual [string toupper $actual]
      if {$actual eq "TYP"} {set actual TT}
      if {$actual ne $corner} {error "OT_TIMING_LIBS: wrong macro corner $f"}
    }
  }
  foreach group {AO INVBUF OA SEQ SIMPLE} {
    if {![dict exists $present $group]} {error "OT_TIMING_LIBS: missing standard-cell group $group"}
  }
  return $files
}
# NOMCAP-1118 (OWNER r708): nominal input-pin load on clock buffer/inverter cells and sequential CLK pins.  A container
# that mounts the repo copies (tools/die_plan/nomcap_libs, MANIFEST.json) names them in OT_NOMCAP_DIR; the stock ORFS
# INVBUF/SEQ RVT libraries a kit config selects are then replaced by the copy of the same base name (SEQ gains .gz).
# OT_NOMCAP=0 keeps the stock libraries.  Kits generated with the switch on already name /work/nomcap in config.mk.
proc ot_lib_nomcap {files} {
  if {![info exists ::env(OT_NOMCAP_DIR)] || $::env(OT_NOMCAP_DIR) eq ""} {return $files}
  if {[info exists ::env(OT_NOMCAP)] && [string tolower $::env(OT_NOMCAP)] in {0 off no false}} {return $files}
  set out {}; set n 0
  foreach f $files {
    set t [file tail $f]
    if {[string match /OpenROAD-flow-scripts/* $f] && [regexp {^asap7sc7p5t_(INVBUF|SEQ)_RVT_(TT|FF|SS)_nldm_[0-9]+\.lib(\.gz)?$} $t]} {
      set c [file join $::env(OT_NOMCAP_DIR) [expr {[string match *.gz $t] ? $t : "$t.gz"}]]
      if {![file isfile $c]} {error "OT_NOMCAP: $c missing (OT_NOMCAP_DIR mounted without the r708 copies)"}
      lappend out $c; incr n
    } else {lappend out $f}
  }
  puts "OT_NOMCAP r708 replaced $n stock INVBUF/SEQ libraries from $::env(OT_NOMCAP_DIR)"
  return $out
}
proc ot_lib_resolve {corner {config /work/config.mk}} {
  if {![file isfile $config]} {error "OT_TIMING_LIBS: missing exact ORFS config $config"}
  set field [dict get {TT TC_LIB_FILES FF BC_LIB_FILES SS WC_LIB_FILES} $corner]
  set output [exec bash -c {source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 || exit; exec make --no-print-directory -s -C /OpenROAD-flow-scripts/flow "DESIGN_CONFIG=$1" "print-$2"} otlibs $config $field]
  set records {}
  foreach line [split $output \n] {
    if {[regexp "^${field}\\s*\[:=\]\\s*(.*)$" $line -> value]} {lappend records $value}
  }
  if {[llength $records] != 1} {error "OT_TIMING_LIBS: missing or ambiguous make $field result"}
  set files [ot_lib_nomcap [regexp -all -inline {\S+} [lindex $records 0]]]
  return [ot_lib_validate $corner $files]
}
proc ot_lib_load {corner receipt {config /work/config.mk}} {
  if {[file exists $receipt]} {file rename $receipt ${receipt}.previous.[clock clicks]}
  set files [ot_lib_resolve $corner $config]
  set rows {}
  foreach f $files {
    set digest [lindex [exec sha256sum -- $f] 0]
    lappend rows "{\"path\":[ot_lib_json_string $f],\"sha256\":[ot_lib_json_string $digest]}"
  }
  set digest [lindex [exec sha256sum -- $config] 0]
  # KW-FIX-5 11-04: K/.busfit/<lib> = this lib plus the LEF pins the module does not have (no arcs); all_registers segfaults
  # without them.  The receipt above and every view hash stay on the kit lib.
  foreach f $files {
    set g [file join [file dirname [file dirname $f]] .busfit [file tail $f]]
    set use $f
    if {[file exists $g]} {
      # only a fit made from exactly this kit lib; a stale one would read old timing arcs under this lib's receipt
      set c [open $g]; gets $c h; close $c
      if {[string first [lindex [exec sha256sum -- $f] 0] $h] >= 0} {set use $g}
    }
    read_liberty $use
  }
  set fp [open $receipt w]
  puts $fp "{\"status\":\"LOADED\",\"corner\":[ot_lib_json_string $corner],\"source\":\"ORFS make print corner LIB_FILES\",\"config\":[ot_lib_json_string $config],\"config_sha256\":[ot_lib_json_string $digest],\"libraries\":\[[join $rows ,]\]}"
  close $fp
  puts "OT_TIMING_LIBS $corner exact_count [llength $files] receipt $receipt"
  return $files
}
# END embedded exact library selector
ot_lib_load $ot_pg_C /work/postcts_gate_${ot_pg_c}.libraries.json
read_db $::env(ODB)
read_sdc /work/constraint.sdc
set ot_core_tap_fd [open /work/constraint.sdc]
set ot_core_tap_sdc [read $ot_core_tap_fd]; close $ot_core_tap_fd
set ot_core_tap_markers [regexp -all -inline -line {^# OT_CORE_TAP_CORNER_FILE[^\n]*$} $ot_core_tap_sdc]
if {[llength $ot_core_tap_markers]} {
  if {[llength $ot_core_tap_markers] != 1 || [string trim [lindex $ot_core_tap_markers 0]] ne "# OT_CORE_TAP_CORNER_FILE core_taps_ff.sdc"} {error "postcts: malformed core-tap FF overlay marker"}
  if {$ot_pg_C eq "FF"} {
    if {![file isfile /work/core_taps_ff.sdc]} {error "postcts: missing marked core_taps_ff.sdc"}
    read_sdc /work/core_taps_ff.sdc
  }
}

set ot_pg_bound [expr {$ot_pg_C eq "FF" ? $::env(OT_VCLK_FF) : $::env(OT_VCLK_TT)}]
set ot_pg_tol [expr {[info exists ::env(OT_POSTCTS_TOL)] ? $::env(OT_POSTCTS_TOL) : 20.0}]
# SOURCE-ONLY opt-in proposal: preserve legacy behavior unless a caller pins an
# exact ordinary-partition freeze. This resolves tolerance, never band authority.
if {[info exists ::env(OT_POSTCTS_BINDING_TOL)] && $::env(OT_POSTCTS_BINDING_TOL) ni {0 1}} {error "postcts: invalid binding-tolerance opt-in"}
if {[info exists ::env(OT_POSTCTS_BINDING_TOL)] && $::env(OT_POSTCTS_BINDING_TOL) eq "1"} {
  foreach key {OT_POSTCTS_PARTITION_TYPE OT_POSTCTS_PARTITION_FREEZE_SHA256 OT_POSTCTS_PARTITION_BUDGET_SHA256 OT_POSTCTS_PARTITION_BINDING_SHA256} {
    if {![info exists ::env($key)] || $::env($key) eq ""} {error "postcts: missing exact partition context $key"}
  }
  set ot_pg_binding_cmd [list python3 /work/partition_clock_binding.py --kit /work --corner $ot_pg_C --expected-type $::env(OT_POSTCTS_PARTITION_TYPE) --expected-freeze-sha256 $::env(OT_POSTCTS_PARTITION_FREEZE_SHA256) --expected-budget-sha256 $::env(OT_POSTCTS_PARTITION_BUDGET_SHA256) --expected-binding-sha256 $::env(OT_POSTCTS_PARTITION_BINDING_SHA256) --bound $ot_pg_bound --record /work/postcts_partition_binding_${ot_pg_c}.json]
  if {[info exists ::env(OT_POSTCTS_TOL)]} {lappend ot_pg_binding_cmd --tolerance-env $::env(OT_POSTCTS_TOL)}
  set ot_pg_tol [exec {*}$ot_pg_binding_cmd]
  puts "OT_POSTCTS_PARTITION_BINDING exact source tolerance $ot_pg_tol; band policy $ot_pg_band_policy unchanged"
}
set bound $ot_pg_bound
set tol $ot_pg_tol
# Forwarded/landing clock roots are real clocks too. Select the IO reference by
# its absent source rather than by excluding a single real clock named clk.
set ot_pg_virtual {}
set ot_pg_real {}
foreach ot_pg_clock [all_clocks] {
  if {![llength [get_property $ot_pg_clock sources]]} {
    lappend ot_pg_virtual $ot_pg_clock
  } else {
    lappend ot_pg_real $ot_pg_clock
  }
}
if {[llength $ot_pg_virtual] != 1} {error "postcts: expected exactly one source-less virtual IO clock"}
if {![llength $ot_pg_real]} {error "postcts: no declared real clock sources"}
set_clock_latency -source $ot_pg_bound $ot_pg_virtual
if {[info exists ::env(LAYER_PARASITICS_FILE)] && [file exists $::env(LAYER_PARASITICS_FILE)]} {
  source $::env(LAYER_PARASITICS_FILE)
} else {
  source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
}
# 5_1_grt.odb carries the global routes: use them (the basis the RCX calibration was fitted on, est - RCX <= 5 ps);
# a CTS / placement odb falls back to the placement estimate (set_wire_rc) -> informational only.
# Propagated clocks BEFORE estimate_parasitics: rsz -placement skips nets driven from an ideal clock, so estimating
# first left the clock tree with no wire RC and read the pin-register CK ~55-62 ps early (KITS-SPARE ve_m 193 vs 316,
# FLOW 09:41 10-25; the earlier "placement reads ~75 ps early" rr_h0 note was this).  FLOW-INFRA-2 A/B 10-25 on the
# head + KV canary 5_1_grt.odb: -global_routing is order-independent (bit-identical); fixed placement reads +10..+13 ps.
# Clock frame (FLOW-30 11-04, COORD 06:35 (1), DIE-KV-67 FT-CAUSE-1): every declared real clock is propagated, as
# signoff.py and hold_gate.tcl do (set_propagated_clock [all_clocks]); the sign-off frame is the truth.  Primary-only left
# the fclk_in_* forwarded clocks ideal, with no tree at capture: S81 station t17 FF hold read -90 for -1 on the same DB.
# A kit with clk alone reads the same in both.  OT_POSTCTS_REAL_CLOCK_PROFILE=0 restores primary-only (A/B only).
if {[info exists ::env(OT_POSTCTS_REAL_CLOCK_PROFILE)] && $::env(OT_POSTCTS_REAL_CLOCK_PROFILE) ni {0 1}} {error "postcts: invalid real-clock profile opt-in"}
set ot_pg_profile declared_all_real
set ot_pg_propagate $ot_pg_real
if {[info exists ::env(OT_POSTCTS_REAL_CLOCK_PROFILE)] && $::env(OT_POSTCTS_REAL_CLOCK_PROFILE) eq "0"} {
  set ot_pg_profile legacy_primary_only
  set ot_pg_propagate [get_clocks clk]
}
set_propagated_clock $ot_pg_propagate
set ot_pg_real_names {}
foreach ot_pg_clock $ot_pg_propagate {lappend ot_pg_real_names [get_full_name $ot_pg_clock]}
puts "OT_POSTCTS_CLOCK_PROFILE profile=$ot_pg_profile propagated=$ot_pg_real_names ideal_io=[get_full_name $ot_pg_virtual]"
# A saved ODB retains wires/guides, not STA parasitic annotations. Explicit
# frozen-clock consumers must restore the qualified clock-only RC in THIS process.
set ot_pg_frozen_rc [expr {[info exists ::env(OT_POSTCTS_FROZEN_CLOCK_SPEFS)] && $::env(OT_POSTCTS_FROZEN_CLOCK_SPEFS) ne ""}]
if {$ot_pg_frozen_rc} {
  set ot_pg_clock_maps $::env(OT_POSTCTS_FROZEN_CLOCK_SPEFS)
  if {[catch {dict size $ot_pg_clock_maps} ot_pg_size] || $ot_pg_size != 1} {error "postcts: exactly one explicit native parasitic dataset is required"}
  foreach key {OT_POSTCTS_FROZEN_CLOCK_IDENTITY OT_POSTCTS_FROZEN_CLOCK_HELPER OT_POSTCTS_FROZEN_CLOCK_CHECKER OT_POSTCTS_FROZEN_CLOCK_GUARD} {
    if {![info exists ::env($key)] || ![file readable $::env($key)]} {error "postcts: missing frozen-clock input $key"}
  }
  if {![info exists ::env(OT_POSTCTS_GRT)] || !$::env(OT_POSTCTS_GRT)} {error "postcts: frozen clock RC requires native global-route estimation"}
  source $::env(OT_POSTCTS_FROZEN_CLOCK_HELPER)
  source $::env(OT_POSTCTS_FROZEN_CLOCK_GUARD)
  # Current graph is frozen only to protect its existing routed wires in memory;
  # the immutable qualified ORIGINAL dump remains the identity authority below.
  ot_clk_freeze
  estimate_parasitics -global_routing
  ::ot_clock_rc_restore_checked $ot_pg_clock_maps $::env(OT_POSTCTS_FROZEN_CLOCK_IDENTITY) $::env(OT_POSTCTS_FROZEN_CLOCK_CHECKER) /work/postcts_frozen_clock_$ot_pg_c postcts_$ot_pg_c
  set ot_pg_mode global_routing_frozen_clock
} else {
set ot_pg_mode placement
if {[info exists ::env(OT_POSTCTS_GRT)] && $::env(OT_POSTCTS_GRT) && ![catch {estimate_parasitics -global_routing}]} {
  set ot_pg_mode global_routing
  # r222 (opt-in OT_RC_SIGNAL=1): signal nets priced at the routed-RCX signal unit C (rc_signal_adjust.tcl); clock nets untouched
  if {[info exists ::env(OT_RC_SIGNAL)] && $::env(OT_RC_SIGNAL) eq "1" && [file exists /work/rc_signal_adjust.tcl]} { source /work/rc_signal_adjust.tcl; ot_rc_signal_table }
} else {
  estimate_parasitics -placement
}
}

set per [get_property [get_clocks clk] period]
foreach cf [list /work/clock_family.tcl [file join [file dirname [info script]] clock_family.tcl]] {
  if {[file exists $cf]} { source $cf; break }
}
if {[llength [info commands ot_cf_refresh]]} { catch {ot_cf_refresh} }
# pin-register set + measure: pinreg_measure.tcl (the same procs pinreg_pad.tcl, the GRT pre-pass pad, uses)
foreach pm [list /work/pinreg_measure.tcl [file join [file dirname [info script]] pinreg_measure.tcl]] {
  if {[file exists $pm]} { source $pm; break }
}
set arr {}
dict for {i p} [ot_pinreg_set] {
  set a [ot_pinreg_arr $p [get_clocks clk]]
  if {$a ne ""} { lappend arr $a }
}
set n [llength $arr]
set mean [expr {$n ? [tcl::mathop::+ {*}$arr] / $n : -1}]
set arr [lsort -real $arr]
# TT-VCLK-MEASURED 12-25: the TT setup estimate times the ports against the measured arrival, as sign-off does; the band below still
# compares the measurement with the plan value.  A kit from before that change (no ot_vclk_tt_bind in its helper) keeps the plan value.
set ot_pg_port_vclk plan
set ot_pg_ws_plan [expr {[sta::worst_slack_cmd max] * 1e12}]
set ot_pg_vf [file join [file dirname [file normalize [info script]]] vclk_measured_hold.tcl]
if {$ot_pg_C eq "TT" && [file isfile $ot_pg_vf]} {
  source $ot_pg_vf
  if {[llength [info procs ot_vclk_tt_bind]] && [ot_vclk_tt_bind $ot_pg_virtual] ne ""} { set ot_pg_port_vclk measured }
}
set ws [expr {[sta::worst_slack_cmd max] * 1e12}]
set hs [expr {[sta::worst_slack_cmd min] * 1e12}]
# HOLD-AFTER-TT-INTERNAL (HEAD-TILE-R4 11-29): FF hold over register -> register paths only (the sign-off internal_hold set).
# hold_wns_est_ps is the whole-design min slack, which input-port paths dominate (hd_tile W12f: -84.24 while internal was +30),
# so hold_after_tt.sh could never see a reg -> reg re-repair; it now keeps or restores on this number.  Empty set: = hold_wns_est_ps.
set hsi $hs
if {[catch {
  set ot_pg_ri {}
  foreach pe [find_timing_paths -path_delay min -from [all_registers -clock_pins] -to [all_registers -data_pins] -group_path_count 1] {
    lappend ot_pg_ri [expr {[$pe slack] * 1e12}]
  }
  if {[llength $ot_pg_ri]} { set hsi [tcl::mathfunc::min {*}$ot_pg_ri] }
} ot_pg_rie]} { puts "OT_POSTCTS_GATE internal hold read failed ($ot_pg_rie): hold_wns_internal_est_ps = hold_wns_est_ps" }
if {$::env(OT_CORNER) ne $ot_pg_C} {error "postcts: OT_CORNER changed during the gate ($ot_pg_C -> $::env(OT_CORNER))"}
set dev [expr {$n ? abs($mean - $ot_pg_bound) : 1e9}]
# KW-FIX-4 / OWNER 11-03 (only sign-off blocks; COORD 12:01 ruling (2)): a MEASURED band miss (dev > tol) under the
# "gate" policy is ADVISORY -- reported here and in the json, the flow routes on and sign-off TT/FF decides.
# OT_POSTCTS_BAND_GATE=1 restores the blocking band (A/B only).  An empty or missing measurement still FAILs.
set ot_pg_band_gate [expr {[info exists ::env(OT_POSTCTS_BAND_GATE)] && $::env(OT_POSTCTS_BAND_GATE) eq "1"}]
set ot_pg_band_verdict [expr {$dev <= $ot_pg_tol ? "PASS" : ($ot_pg_band_policy eq "info" ? "INFO" : ($ot_pg_band_gate ? "FAIL" : "ADVISORY"))}]
set v [expr {$n && $ot_pg_band_verdict ne "FAIL" ? "PASS" : "FAIL"}]
# KIT-OPS-5 11-14 (FABLE-METHOD lever 4, COORD): fail closed.  A post-CTS TT setup estimate below OT_POSTCTS_SETUP_STOP_PS
# (default -150 ps; 0 or "off" disables) cannot be closed by routing (a route adds no register and moves no tap): the verdict is FAIL
# with the SETUP_TRIAGE marker, which the kit runner treats as a stop whatever the band policy (the row becomes PLAN-TRIAGE).
# TT-VCLK-MEASURED 12-25: the estimate now uses the measured arrival; the stop needs the plan value below the limit too, so no type is
# newly stopped by the change of reference (only sign-off blocks, OWNER 11-03).
set ot_pg_stop -150.0
if {[info exists ::env(OT_POSTCTS_SETUP_STOP_PS)]} { set ot_pg_stop $::env(OT_POSTCTS_SETUP_STOP_PS) }
set ot_pg_triage 0
if {$ot_pg_C eq "TT" && $n && [string is double -strict $ot_pg_stop] && $ot_pg_stop < 0 && $ws < $ot_pg_stop && $ot_pg_ws_plan < $ot_pg_stop} {
  set ot_pg_triage 1
  set v FAIL
}
set fh [open /work/postcts_gate_${ot_pg_c}.json w]
puts $fh [format "{\"port_vclk\": \"$ot_pg_port_vclk\", \"corner\": \"%s\", \"pinreg_n\": %d, \"pinreg_mean_ps\": %.2f, \"pinreg_min_ps\": %.2f, \"pinreg_max_ps\": %.2f, \"bound_ps\": %.4f, \"dev_ps\": %.2f, \"tol_ps\": %.1f, \"setup_wns_est_ps\": %.2f, \"hold_wns_est_ps\": %.2f, \"hold_wns_internal_est_ps\": %.2f, \"rc\": \"%s\", \"parasitics\": \"%s\", \"verdict\": \"%s\", \"band_policy\": \"%s\", \"band_verdict\": \"%s\"}" \
  $ot_pg_C $n $mean [expr {$n ? [lindex $arr 0] : -1}] [expr {$n ? [lindex $arr end] : -1}] $ot_pg_bound $dev $ot_pg_tol $ws $hs $hsi \
  [expr {[info exists ::env(LAYER_PARASITICS_FILE)] ? $::env(LAYER_PARASITICS_FILE) : "platform setRC.tcl"}] $ot_pg_mode $v $ot_pg_band_policy $ot_pg_band_verdict]
close $fh
# the last word stays the verdict (flow_canary baseline GATE_RE); an advisory band miss is named before it
puts [format "OT_POSTCTS_GATE %s (%s) pinreg n %d mean %.2f bound %.2f dev %.2f tol %.1f setup_est %.2f hold_est %.2f %s%s" \
  $ot_pg_C $ot_pg_mode $n $mean $ot_pg_bound $dev $ot_pg_tol $ws $hs \
  [expr {$ot_pg_band_verdict eq "ADVISORY" ? "ADVISORY band dev > tol (not a gate, OWNER 11-03) " : ""}][expr {$ot_pg_triage ? [format "SETUP_TRIAGE setup_est %.2f < %.0f ps (PLAN-TRIAGE) " $ws $ot_pg_stop] : ""}] $v]
# TOOL-RCCAL 11-29 (P-GRT-TT-NO-PATH-REPORT: the GRT TT step wrote WNS / TNS only, 0 Startpoint lines on tt_ctlm / coll_core / glue):
# the TT gate writes its worst paths (report_checks, top 50 per path group) to postcts_paths_TT.rpt and a per-endpoint dump
# (tt_path_dump.tcl; tt_corr.py correlates it with the CTS estimate) to postcts_paths_TT.tsv.  Diagnostics only: the verdict above
# is final; a failure here is one line.  OT_POSTCTS_PATHS=0 skips it, OT_POSTCTS_PATHS_N = endpoints per group in the dump (500).
if {$ot_pg_C eq "TT" && !([info exists ::env(OT_POSTCTS_PATHS)] && $::env(OT_POSTCTS_PATHS) eq "0")} {
  foreach pd [list /work/tt_path_dump.tcl [file join [file dirname [info script]] tt_path_dump.tcl]] {
    if {[file exists $pd]} { source $pd; break }
  }
  if {[llength [info procs ot_tt_path_report]]} {
    set ot_pg_pn 500; if {[info exists ::env(OT_POSTCTS_PATHS_N)] && [string is integer -strict $::env(OT_POSTCTS_PATHS_N)]} { set ot_pg_pn $::env(OT_POSTCTS_PATHS_N) }
    if {[catch {ot_tt_path_report /work/postcts_paths_TT.rpt 50} ot_pg_pe]} { puts "OT_TT_PATH_REPORT failed (not a gate): $ot_pg_pe" }
    if {[catch {ot_tt_path_dump /work/postcts_paths_TT.tsv $ot_pg_pn} ot_pg_pe]} { puts "OT_TT_PATH_DUMP failed (not a gate): $ot_pg_pe" }
  } else { puts "OT_TT_PATH_REPORT none (tt_path_dump.tcl not in the kit)" }
}
# PLAN-READERS-1 11-14: plan min_early_ps rows (rck_early.txt) -- measured lead of each macro clock pin, REPORT ONLY
if {[file exists /work/rck_early.txt] && [file exists /work/rck_early_report.tcl]} {
  if {[catch {source /work/rck_early_report.tcl; ot_rck_early_report /work/rck_early.txt $ot_pg_C} ot_pg_re]} { puts "OT_RCK_EARLY report failed (not a gate): $ot_pg_re" }
}
