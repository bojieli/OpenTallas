# KVG3-CORES (gen_core_kit_kv.py): re-time the routed core at one corner (RCX SPEF of 6_final) and write its ETM.
# env: OT_CORNER (tt|ff) OT_LIBS (liberty list of that corner) OT_LEFS (tech + std + macro LEFs) RES (results dir)
#      OT_MOD (module) OT_OUT (output dir)
# OT_ETM_ONLY child (see ORDER 12-23 below): run first, in its own process, so it shares no state with the sta json section.
# ETM-SPAWN-BEGIN
if {![info exists ::env(OT_ETM_ONLY)]} {
  # a stale library (or .tmp) must never pass for this run's model: remove them before the child starts
  set ot_final $::env(OT_OUT)/$::env(OT_MOD)_$::env(OT_CORNER).lib
  file delete -force $ot_final $ot_final.tmp $ot_final.m
  set ::env(OT_ETM_ONLY) 1
  set ot_bin [expr {[info exists ::env(OT_OPENROAD)] ? $::env(OT_OPENROAD) : [info nameofexecutable]}]
  exec $ot_bin -exit [info script] >@ stdout 2>@ stderr
  unset ::env(OT_ETM_ONLY)
  # the child writes <lib>.tmp and renames it after the margin line is in: the library must exist with the line at line 2
  set ot_fh [open $ot_final r]; gets $ot_fh; set ot_l2 [gets $ot_fh]; close $ot_fh
  if {![string match "*OT_ETM_HOLD_MARGIN_PS*" $ot_l2]} { error "corners.tcl: $ot_final has no margin line at line 2 (child run failed)" }
}
# ETM-SPAWN-END
foreach l $::env(OT_LEFS) { read_lef $l }
foreach l $::env(OT_LIBS) { read_liberty $l }
read_db $::env(RES)/6_final.odb
if {[info exists ::env(OT_SDC)]} { read_sdc $::env(OT_SDC) } else { read_sdc $::env(RES)/6_final.sdc }
if {[file exists $::env(RES)/6_final.spef]} { read_spef $::env(RES)/6_final.spef; set par spef } else { estimate_parasitics -placement; set par placement }
set_propagated_clock [get_clocks clk]
# TOOL-CLANDLIB: every REAL clock (one with a source pin: forwarded fclk / fclk_in_*, related or generated roots)
# is propagated, so its arcs carry the block's own insertion; virtual IO clocks (no source) are left alone. A block
# whose only real clock is clk runs no extra command.
set ot_fwd {}
foreach k [all_clocks] {
  if {[get_property $k name] ne "clk" && [llength [get_property $k sources]]} { set_propagated_clock $k; lappend ot_fwd $k }
}
# ORDER 12-23: ANY timing query before write_timing_model (find_timing_paths / worst_slack / report_checks, forwarded-clock arrival reads)
# moves every clock-to-output arc: +3.35 ps (FF) / +4.65 ps (TT) on QC sle_su_l0 against a separate single-corner run (0.00 ps when the write
# comes straight after the clock setup).  The sta json needs those queries under the SDC's own source latency, the model needs latency 0 and
# no queries, so the model is written by a child openroad run of this same script (OT_ETM_ONLY=1) that exits right after the write.
# ETM-CHILD-BEGIN
if {[info exists ::env(OT_ETM_ONLY)]} {
  set c $::env(OT_CORNER)
  # write_timing_model includes the source latency in the model (ORFS generate_abstract does the same)
  set_clock_latency -source 0 [all_clocks]
  write_timing_model -library_name $::env(OT_MOD)_$c $::env(OT_OUT)/$::env(OT_MOD)_$c.lib.tmp
  # ETM-MARGIN 12-23: on a multi-clock unit (QC sle_su_l0 cl086d85ba) this run's clock-to-output is +3.35 ps (median, FF; +4.65 TT)
  # above a separate single-corner write_timing_model run of the same database; setup/hold/insertion equal.  Cause found 12-23 (timing queries ahead of the
  # write, see ORDER 12-23) and removed: the child-run model equals the single-corner one (0.00 ps on 1,308,412 arcs).  The 5 ps line stays until DIE-HEAD decides.
  # (he_epc: 0.00 ps on 17304 arcs). That is optimistic for hold, so the library carries the line below and the die hold
  # check adds OT_ETM_HOLD_MARGIN_PS (5) on libs of this generator until the cause is found.
  # ETM-MARGIN-BEGIN
  set ot_lib $::env(OT_OUT)/$::env(OT_MOD)_$c.lib
  # ETM-MARGIN-STREAM 12-24: STREAMING (a whole-file `read` aborts on a library over 2 GiB: "max size for a Tcl value (2147483647 bytes) exceeded", SIGABRT on
  # slw_stm_v1__cle34a73c3 FF, 2.6 GB): first line, the margin line, then the rest copied in binary mode.  Output bytes are those of the old read-all version.
  set ot_in [open $ot_lib.tmp r]; fconfigure $ot_in -translation binary -encoding binary
  set ot_out [open $ot_lib.m w]; fconfigure $ot_out -translation binary -encoding binary
  set ot_first [gets $ot_in]
  if {[eof $ot_in]} { set ot_first "" } else { set ot_first "$ot_first\n" }    ;# no newline at all: the margin line goes first, the whole text after it (old nl = -1)
  puts -nonewline $ot_out "$ot_first  /* OT_ETM_HOLD_MARGIN_PS: 5 -- corners.tcl model equals the single-corner run since ORDER 12-23; margin kept until DIE-HEAD lowers it (older libs: +3.4 ps clock-to-output) */\n"
  if {$ot_first eq ""} { seek $ot_in 0 start }
  fcopy $ot_in $ot_out
  close $ot_in; close $ot_out
  file rename -force $ot_lib.m $ot_lib
  file delete -force $ot_lib.tmp
  # ETM-MARGIN-END
  puts "OT_ETM_DONE $c"
  exit
}
# ETM-CHILD-END
proc ot_ck {pin} { global per; if {[catch {set a [get_property $pin arrival_max_rise]}] || $a eq ""} { return "" }
  if {$a >= $per / 2.0 && $a < $per} { set a [expr {$a - $per / 2.0}] }; return $a }
# additive json key, only when there are forwarded clocks: insertion (max CK arrival) over each one's register pins
set ot_fwd_json {}
foreach k $ot_fwd {
  set per [get_property $k period]; set a {}
  foreach p [all_registers -clock_pins -clock $k] { set v [ot_ck $p]; if {$v ne ""} { lappend a $v } }
  set a [lsort -real $a]
  if {[llength $a]} { lappend ot_fwd_json [format "\"%s\": {\"ck_sinks\": %d, \"ck_min_ps\": %.1f, \"ck_max_ps\": %.1f}" \
    [get_property $k name] [llength $a] [lindex $a 0] [lindex $a end]] }
}
set ot_fwd_json [expr {[llength $ot_fwd_json] ? ", \"fwd_clocks\": {[join $ot_fwd_json {, }]}" : ""}]
set c $::env(OT_CORNER)
set fh [open $::env(OT_OUT)/sta_$c.json w]
proc nviol {kind} {
  set n 0
  foreach p [find_timing_paths -path_delay $kind -group_path_count 100000 -endpoint_path_count 1 -slack_max 0] { incr n }
  return $n
}
# user units (ps: ASAP7 liberty time_unit) via the OpenSTA procs (the *_cmd variants return seconds)
set ws [worst_slack -max]
set wh [worst_slack -min]
set tns [total_negative_slack -max]
set thns [total_negative_slack -min]
set nv [nviol max]
set nh [nviol min]
puts $fh "{\"corner\": \"$c\", \"parasitics\": \"$par\", \"setup_wns_ps\": [expr {min(0,$ws)}], \"setup_ws_ps\": $ws, \"setup_tns_ps\": $tns, \"setup_viol_endpoints\": $nv, \"hold_wns_ps\": [expr {min(0,$wh)}], \"hold_ws_ps\": $wh, \"hold_tns_ps\": $thns, \"hold_viol_endpoints\": $nh$ot_fwd_json}"
close $fh
report_checks -path_delay max -group_path_count 5 -format full_clock_expanded > $::env(OT_OUT)/sta_${c}_max.rpt
report_checks -path_delay min -group_path_count 5 -format full_clock_expanded > $::env(OT_OUT)/sta_${c}_min.rpt
puts "OT_CORNER $c setup_ws $ws tns $tns nviol $nv hold_ws $wh nviol $nh ($par)"
puts "OT_ETM_DONE $c"
exit
