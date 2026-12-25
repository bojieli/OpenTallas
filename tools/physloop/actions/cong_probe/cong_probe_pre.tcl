# PHYSLOOP congestion probe PRE_GLOBAL_ROUTE hook (private kit copy only, never a sign-off): the kit's own hooks, then stop
# after the FIRST full global_route (the number the kit's overflow is read from) and report slack as information.
# OT_CONG_SCREEN=1 (file /work/cong_screen.on): placed DB without a clock tree; clock / fanout > 1000 nets are left unrouted
# and only the capacity hooks of grt_pre.tcl are applied.  Compare screen numbers only with a screen control.
if {[file exists /work/cong_screen.on]} {
  source /work/grt_layers.tcl; ot_grt_layers_sync; ot_grt_layer_adjust
  source /work/pg_track_truth.tcl; ot_pgtt_add
  source /work/obs_gcell_cap.tcl; ot_obsgc_add
  source /work/pg_pair_cap.tcl; ot_pgcap_add
  set n 0
  foreach net [[ord::get_db_block] getNets] {
    if {$net eq "NULL" || [$net isSpecial]} continue
    if {[$net getSigType] eq "CLOCK" || [llength [$net getITerms]] > 1000} {$net setSpecial; incr n}
  }
  puts "PHYSLOOP_SCREEN skipped $n clock / high-fanout nets"
} else {
  source /work/grt_pre_nonport.tcl
}
rename global_route ot_physloop_gr
proc global_route {args} {
  if {[lsearch -glob $args -*incremental] >= 0} { return [uplevel 1 [list ot_physloop_gr {*}$args]] }
  uplevel 1 [list ot_physloop_gr {*}$args]
  puts "PHYSLOOP_PROBE first global_route done"
  if {![catch {estimate_parasitics -global_routing}]} {
    if {![file exists /work/cong_screen.on]} { catch {set_propagated_clock [all_clocks]} }
    puts "PHYSLOOP_SETUP [expr {[file exists /work/cong_screen.on] ? {ideal-clock} : {propagated}}]"
    catch {report_worst_slack -max}; catch {report_tns -max}
  }
  exit 0
}
