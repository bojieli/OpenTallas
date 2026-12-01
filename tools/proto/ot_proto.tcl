# ot_proto.tcl (TOOL-PROTO 2026-11-29, FABLE-INFRA-GAPS G4): one prototype-stage session on a kit view (/work = a copy-on-write
# overlay of the kit, written by tools/proto/ot_proto.py; the kit itself is never written).
#   OT_PROTO_MODE = grt : TT libraries, ODB (4_cts.odb), kit SDC + TT vclk, propagated clocks, kit layer RC (+ OT_PROTO_RC table),
#                         kit GRT layer setup (grt_layers.tcl), global_route -allow_congestion, GRT RC estimate, then measure and
#                         write OT_PROTO_OUT.odb (the DB carries the guides) and OT_PROTO_OUT.json.
#                   tt  : TT measure of ODB (routes stored in the DB: estimate_parasitics -global_routing; no route if they load).
#                   ff  : FF measure (hold) of ODB, kit FF vclk + core_taps_ff overlay as postcts_gate.tcl / signoff do.
# Every number is written as JSON (OT_PROTO_OUT.json) for ot_proto.py, which owns the verdict.  Nothing here decides.
# env: ODB, OT_PROTO_MODE, OT_PROTO_OUT (path prefix), OT_PROTO_RC (optional extra set_layer_rc file, sourced after the kit's),
#      OT_PROTO_GRT_ITER (default 30), OT_PROTO_NEND (worst endpoints listed, default 40)
set ot_p_mode $::env(OT_PROTO_MODE)
set ot_p_out $::env(OT_PROTO_OUT)
if {$ot_p_mode ni {grt tt ff ffh}} { error "ot_proto: OT_PROTO_MODE must be grt, tt, ff or ffh" }
# ffh = ff after a bounded FF hold repair (repair_timing -hold on the GRT routes): the residual is the hold the route flow cannot fix
set ot_p_corner [expr {$ot_p_mode in {ff ffh} ? "FF" : "TT"}]
set ot_p_t0 [clock milliseconds]
proc ot_p_ms {} { return [expr {[clock milliseconds] - $::ot_p_t0}] }
# kit exports outside make (the postcts_gate.tcl / tt_setup_repair.tcl frame)
if {[file exists /work/config.mk]} {
  set fh [open /work/config.mk]
  foreach ln [split [read $fh] "\n"] {
    if {[regexp {^export\s+(OT_VCLK_TT|OT_VCLK_FF|LAYER_PARASITICS_FILE|OT_RC_SIGNAL|OT_RC_SIGNAL_SCALE|MIN_ROUTING_LAYER|MAX_ROUTING_LAYER|OT_GRT_LAYER_ADJ|FASTROUTE_TCL|OT_CELL_WAIVER)\s*\??=\s*(\S+)} $ln -> k v] && ![info exists ::env($k)]} { set ::env($k) $v }
  }
  close $fh
}
proc ot_p_libs {corner} {
  set field [dict get {TT TC_LIB_FILES FF BC_LIB_FILES} $corner]
  set output [exec bash -c {source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 || exit; exec make --no-print-directory -s -C /OpenROAD-flow-scripts/flow "DESIGN_CONFIG=/work/config.mk" "print-$1"} otlibs $field]
  set recs {}
  foreach line [split $output \n] { if {[regexp "^${field}\\s*\[:=\]\\s*(.*)$" $line -> v]} { lappend recs $v } }
  if {[llength $recs] != 1} { error "ot_proto: missing or ambiguous make $field" }
  return [regexp -all -inline {\S+} [lindex $recs 0]]
}
foreach f [ot_p_libs $ot_p_corner] {
  # KW-FIX-5 bus-fit copies (kwrs_busfit.py) when made from exactly this lib
  set g [file join [file dirname [file dirname $f]] .busfit [file tail $f]]
  if {[file exists $g]} { set c [open $g]; gets $c h; close $c; if {[string first [lindex [exec sha256sum -- $f] 0] $h] >= 0} { set f $g } }
  read_liberty $f
}
read_db $::env(ODB)
set ot_p_blk [ord::get_db_block]
read_sdc /work/constraint.sdc
if {$ot_p_corner eq "FF" && [file isfile /work/core_taps_ff.sdc]} {
  set fh [open /work/constraint.sdc]; set t [read $fh]; close $fh
  if {[regexp -line {^# OT_CORE_TAP_CORNER_FILE core_taps_ff.sdc} $t]} { read_sdc /work/core_taps_ff.sdc }
}
set ot_p_virt {}; set ot_p_real {}
foreach c [all_clocks] { if {![llength [get_property $c sources]]} { lappend ot_p_virt $c } else { lappend ot_p_real $c } }
set ot_p_bound ""
if {[llength $ot_p_virt] == 1} {
  set k [expr {$ot_p_corner eq "FF" ? "OT_VCLK_FF" : "OT_VCLK_TT"}]
  if {[info exists ::env($k)]} { set ot_p_bound $::env($k); set_clock_latency -source $ot_p_bound $ot_p_virt }
}
if {[llength $ot_p_real]} { set_propagated_clock $ot_p_real }
# sign-off standard boundary-hold overlay (die_plan/signoff.py session STD): min input delay OT_PROTO_HOLD_IN_MIN (ps, default
# -40 = -INSERTION_TOL) on the non-clock inputs, min output delay OT_PROTO_HOLD_OUT_MIN (default 0) on the outputs, vs the vclk
proc ot_p_std_overlay {} {
  if {[llength $::ot_p_virt] != 1} { return 0 }
  set hin -40.0; if {[info exists ::env(OT_PROTO_HOLD_IN_MIN)]} { set hin $::env(OT_PROTO_HOLD_IN_MIN) }
  set hout 0.0; if {[info exists ::env(OT_PROTO_HOLD_OUT_MIN)]} { set hout $::env(OT_PROTO_HOLD_OUT_MIN) }
  set ck {}
  foreach c $::ot_p_real { foreach s [get_property $c sources] { lappend ck [get_full_name $s] } }
  set din {}
  foreach p [all_inputs] { if {[get_full_name $p] ni $ck} { lappend din $p } }
  if {[llength $din]} { set_input_delay -min $hin -clock [lindex $::ot_p_virt 0] $din }
  if {[llength [all_outputs]]} { set_output_delay -min $hout -clock [lindex $::ot_p_virt 0] [all_outputs] }
  return 1
}
if {[info exists ::env(LAYER_PARASITICS_FILE)] && [file exists $::env(LAYER_PARASITICS_FILE)]} { source $::env(LAYER_PARASITICS_FILE) } else { source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl }
set ot_p_rc_extra ""
if {[info exists ::env(OT_PROTO_RC)] && $::env(OT_PROTO_RC) ne ""} {
  if {![file exists $::env(OT_PROTO_RC)]} { error "ot_proto: OT_PROTO_RC $::env(OT_PROTO_RC) missing" }
  source $::env(OT_PROTO_RC); set ot_p_rc_extra $::env(OT_PROTO_RC)
}
set ot_p_routed 0
set ot_p_grt_s 0
if {$ot_p_mode eq "grt"} {
  if {[file exists /work/grt_layers.tcl]} { source /work/grt_layers.tcl }
  # street-demand input (tools/proto/street_model.py): the AUTO-GEOM geometry dump of this DB, before the route
  if {[file exists /otap/geom_dump.tcl]} {
    set ::env(OT_GEOM_OUT) ${ot_p_out}.geom.tsv
    if {[catch {source /otap/geom_dump.tcl} e]} { puts "OT_PROTO geom dump failed (street model skipped): $e" }
  }
  set it 30; if {[info exists ::env(OT_PROTO_GRT_ITER)]} { set it $::env(OT_PROTO_GRT_ITER) }
  set t1 [clock milliseconds]
  global_route -allow_congestion -congestion_iterations $it -congestion_report_file ${ot_p_out}.congestion.rpt -verbose
  set ot_p_grt_s [expr {([clock milliseconds] - $t1) / 1000.0}]
  set ot_p_routed 1
  estimate_parasitics -global_routing
} else {
  if {![catch {estimate_parasitics -global_routing} e]} { set ot_p_routed 1 } else {
    puts "OT_PROTO no stored routes ($e): global_route again"
    if {[file exists /work/grt_layers.tcl]} { source /work/grt_layers.tcl }
    global_route -allow_congestion -congestion_iterations 30
    estimate_parasitics -global_routing; set ot_p_routed 2
  }
}
# r222 signal-net table, as the kit's own GRT gates (postcts_gate.tcl, tt_setup_repair.tcl) apply it
set ot_p_rcsig 0
set ot_p_rcsig_wanted [expr {[info exists ::env(OT_RC_SIGNAL)] && $::env(OT_RC_SIGNAL) eq "1" && [file exists /work/rc_signal_adjust.tcl]}]
if {$ot_p_rcsig_wanted} { source /work/rc_signal_adjust.tcl; ot_rc_signal_table; set ot_p_rcsig 1 }
proc ot_p_internal_reports {} {
  sta::redirect_file_begin ${::ot_p_out}.internal.rpt
  catch {report_checks -path_delay min -from [all_registers -clock_pins] -to [all_registers -data_pins] -group_path_count 100000 -endpoint_path_count 1 -slack_max 0 -format end}
  sta::redirect_file_end
  sta::redirect_file_begin ${::ot_p_out}.internal_worst.rpt
  catch {report_checks -path_delay min -from [all_registers -clock_pins] -to [all_registers -data_pins] -group_path_count 3 -endpoint_path_count 1 -format end}
  sta::redirect_file_end
}
# ---- ffh: bounded FF hold repair, then measure what is left (OT_PROTO_HOLD_MARGIN ps, default 0 = the sign-off gate)
set ot_p_hold_added null
set ot_p_hold_err ""
if {$ot_p_mode eq "ffh"} {
  # margin in ps (the ASAP7 library time unit, as final_ff_hold.tcl passes it); ot_proto.py passes the kit HOLD_SLACK_MARGIN
  set hm 0.0; if {[info exists ::env(OT_PROTO_HOLD_MARGIN)]} { set hm $::env(OT_PROTO_HOLD_MARGIN) }
  set bp 20; if {[info exists ::env(OT_PROTO_HOLD_BUF_PCT)]} { set bp $::env(OT_PROTO_HOLD_BUF_PCT) }
  set n0 [llength [get_cells *]]
  ot_p_std_overlay
  if {[catch {
    global_route -start_incremental
    repair_timing -hold -hold_margin $hm -max_buffer_percent $bp -skip_pin_swap -skip_gate_cloning
    detailed_placement
    global_route -end_incremental -allow_congestion
    estimate_parasitics -global_routing
    if {$ot_p_rcsig_wanted} { ot_rc_signal_table }
  } e]} { set ot_p_hold_err $e; puts "OT_PROTO hold repair stopped: $e" }
  set ot_p_hold_added [expr {[llength [get_cells *]] - $n0}]
}
# ---- measure
proc ot_p_num {x} { if {$x eq "" || ![string is double -strict $x] || $x > 1e29 || $x < -1e29} { return null }; return [format %.3f $x] }
proc ot_p_str {s} { return "\"[string map [list \\ \\\\ \" \\\" \n { } \t { }] $s]\"" }
set J [dict create]
dict set J schema [ot_p_str opentallas.proto_session.v1]
dict set J mode [ot_p_str $ot_p_mode]
dict set J corner [ot_p_str $ot_p_corner]
dict set J hold_repair_cells $ot_p_hold_added
dict set J hold_repair_error [ot_p_str $ot_p_hold_err]
dict set J odb [ot_p_str $::env(ODB)]
dict set J rc [ot_p_str [expr {[info exists ::env(LAYER_PARASITICS_FILE)] ? $::env(LAYER_PARASITICS_FILE) : "platform"}]]
dict set J rc_extra [ot_p_str $ot_p_rc_extra]
dict set J rc_signal_table $ot_p_rcsig
dict set J routed $ot_p_routed
dict set J grt_s $ot_p_grt_s
dict set J vclk_bound [ot_p_num $ot_p_bound]
set per ""; catch {set per [expr {[get_property [lindex $ot_p_real 0] period]}]}
dict set J period [ot_p_num $per]
set nstd 0; set nmac 0; set nbuf 0; set area 0.0
set dbu [$ot_p_blk getDbUnitsPerMicron]
foreach i [$ot_p_blk getInsts] {
  set m [$i getMaster]
  if {[$m isBlock]} { incr nmac; continue }
  if {[$m getType] in {CORE_SPACER CORE_WELLTAP ENDCAP ENDCAP_PRE ENDCAP_POST}} continue
  incr nstd
  if {[regexp {^(BUF|HB|INV)} [$m getName]]} { incr nbuf }
  set area [expr {$area + double([$m getWidth]) * [$m getHeight] / $dbu / $dbu}]
}
dict set J stdcells $nstd
dict set J macros $nmac
dict set J bufinv $nbuf
dict set J std_area_um2 [format %.1f $area]
set ca [$ot_p_blk getCoreArea]
dict set J core_area_um2 [format %.1f [expr {double([$ca dx]) * [$ca dy] / $dbu / $dbu}]]
# sta::worst_slack (not worst_slack_cmd, which clips at 0) as tt_setup_repair.tcl / signoff read it, in ps
if {$ot_p_corner eq "TT"} {
  dict set J setup_wns [ot_p_num [sta::worst_slack -max]]
  dict set J setup_tns [ot_p_num [sta::total_negative_slack -max]]
  dict set J setup_nviol [sta::endpoint_violation_count max]
}
dict set J hold_wns [ot_p_num [sta::worst_slack -min]]
dict set J hold_tns [ot_p_num [sta::total_negative_slack -min]]
dict set J hold_nviol [sta::endpoint_violation_count min]
# sta::max_fanout_violation_count segfaults in this build (CheckFanouts::check, 26Q3): slew / cap only, as signoff.py counts them
foreach {k f} {slew max_slew_violation_count cap max_capacitance_violation_count} {
  set v null; catch {set v [sta::$f]}; dict set J drv_$k $v
}
# clock nets: fanout (sign-off fanout check, limit 64) and the clock tap sink table the kit's CTS hooks wrote
set cmax 0; set cmaxn ""; set c64 0; set ncn 0
foreach n [$ot_p_blk getNets] {
  if {[$n getSigType] ne "CLOCK"} continue
  incr ncn
  set fo [expr {[llength [$n getITerms]] - 1}]
  if {$fo > $cmax} { set cmax $fo; set cmaxn [$n getName] }
  if {$fo > 64} { incr c64 }
}
dict set J clock_nets $ncn
dict set J clock_fanout_max $cmax
dict set J clock_fanout_max_net [ot_p_str $cmaxn]
dict set J clock_fanout_over64 $c64
# clock-sink insertion at the register CK pins of the primary clock (mean / min / max), as the insertion band reads it
set arr {}
if {[llength $ot_p_real]} {
  foreach p [all_registers -clock_pins] {
    set a ""; catch {set a [get_property $p arrival_max_rise]}
    if {$a ne "" && [string is double -strict $a] && $a < 1e29 && $a > -1e29} { lappend arr $a }
  }
}
if {[llength $arr]} {
  set arr [lsort -real $arr]
  dict set J ck_n [llength $arr]; dict set J ck_min [ot_p_num [lindex $arr 0]]; dict set J ck_max [ot_p_num [lindex $arr end]]
  dict set J ck_mean [ot_p_num [expr {[tcl::mathop::+ {*}$arr] / [llength $arr]}]]
} else { dict set J ck_n 0 }
# worst endpoints (setup at TT, hold at FF) with start point: the class split port / register start is done in ot_proto.py
set nend 40; if {[info exists ::env(OT_PROTO_NEND)]} { set nend $::env(OT_PROTO_NEND) }
set dly [expr {$ot_p_corner eq "TT" ? "max" : "min"}]
sta::redirect_file_begin ${ot_p_out}.paths.rpt
catch {report_checks -path_delay $dly -group_path_count $nend -endpoint_path_count 1 -format end}
sta::redirect_file_end
sta::redirect_file_begin ${ot_p_out}.short.rpt
catch {report_checks -path_delay $dly -group_path_count $nend -endpoint_path_count 1 -format full}
sta::redirect_file_end
# register-start census (sign-off internal_hold: start at a register, not a port); parsed per path group by ot_proto.py
if {$ot_p_corner eq "TT"} {
  sta::redirect_file_begin ${ot_p_out}.r2r.rpt
  catch {report_checks -path_delay max -from [all_registers -clock_pins] -to [all_registers -data_pins] -group_path_count 3 -endpoint_path_count 1 -format end}
  sta::redirect_file_end
}
if {$ot_p_corner eq "FF"} {
  ot_p_internal_reports
  # hold under the sign-off STD overlay (hold_ff gate basis: all paths, IO with the boundary-hold contract)
  if {$ot_p_mode eq "ff"} { dict set J std_overlay [ot_p_std_overlay] } else { dict set J std_overlay [expr {[llength $ot_p_virt] == 1}] }
  dict set J hold_std_wns [ot_p_num [sta::worst_slack -min]]
  dict set J hold_std_tns [ot_p_num [sta::total_negative_slack -min]]
  dict set J hold_std_nviol [sta::endpoint_violation_count min]
}
if {$ot_p_mode eq "grt"} { write_db ${ot_p_out}.odb }
dict set J wall_ms [ot_p_ms]
set parts {}
dict for {k v} $J { lappend parts "\"$k\": $v" }
set fh [open ${ot_p_out}.json w]; puts $fh "\{[join $parts {, }]\}"; close $fh
puts "OT_PROTO_SESSION_DONE $ot_p_mode [ot_p_ms] ms"
exit 0
