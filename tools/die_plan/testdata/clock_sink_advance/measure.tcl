read_db /work/4_cts_pre_tt.odb
read_sdc /sdc/golden.sdc
if {[file exists /sdc/core_taps_ff.sdc] && $::env(CORNER) eq "FF"} {read_sdc /sdc/core_taps_ff.sdc}
set_propagated_clock [all_clocks]
source /work/setRC_rcx.tcl
source /work/pair_skew.tcl
source /tool/clock_sink_advance.tcl
set launch {u_bound.u_u_e10_u_e/clk}
set capture {u_bound.u_y_xd_u_bn10_e_st_0_0.q[1]$_DFF_P_}
estimate_parasitics -placement
ot_ps_zero_unc
sta::worst_slack_cmd max
sta::worst_slack_cmd min
if {$::env(ARM) eq "advance-roles"} {
  ot_clock_sink_advance $capture/CLK
  set_propagated_clock [all_clocks]
  estimate_parasitics -placement
  sta::worst_slack_cmd max
  sta::worst_slack_cmd min
}
set ::ot_ps_method tag
set ::ot_ps_by_clock {}
set ::ot_ps_insertion {}
set ::ot_ps_R {}
set ::ot_ps_noarr 0
set dp [get_pins $capture/D]
set matches {}
foreach sp [get_fanin -to $dp -startpoints_only -flat] {
  set role [ot_ps_clock_role $sp clkq]
  if {[llength $role] == 2 && [get_full_name [lindex $role 0]] eq $launch} {
    lappend matches $role
  }
}
set matches [lsort -unique $matches]
if {[llength $matches] != 1} {error "expected one launch role, got $matches"}
set l [ot_ps_add_clock {*}[lindex $matches 0]]
set c [ot_ps_add_clock {*}[ot_ps_clock_role $dp hold]]
puts "LAUNCH [dict get $::ot_ps_R $l]"
puts "CAPTURE [dict get $::ot_ps_R $c]"
set v [ot_ps_path $l $capture/D min]
if {[llength $v] != 2} {error "no related hold path"}
puts "PAIR $::env(CORNER) $::env(ARM) $v"
set raw [expr {[lindex [dict get $::ot_ps_R $c] 2] - [lindex [dict get $::ot_ps_R $l] 3]}]
puts "VERIFY [expr {$raw - [lindex $v 1] - [lindex $v 0]}]"
report_checks -from [get_pins $launch] -to $dp -path_delay min -format full_clock_expanded -digits 3
if {abs($raw - [lindex $v 1] - [lindex $v 0]) > 0.001} {
  error "hold pair cross-check disagrees with the active-edge clock arrivals"
}
# The column fixture's two baselines and two treatments each have an
# independent expected value in ps. Catch dropped clock edits or constraints.
set expected [dict get {TT {before-roles 524.224 advance-roles 503.703}
                        FF {before-roles 428.037 advance-roles 412.775}} $::env(CORNER) $::env(ARM)]
if {abs([lindex $v 0] - $expected) > 0.1} {error "pair-skew regression: expected $expected ps, got $v"}
