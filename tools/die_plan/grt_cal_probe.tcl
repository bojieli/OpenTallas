# grt_cal_probe.tcl (GRT-CAL 12-06, class GRT-OPTIMISTIC-VS-EXTRACTED): one OpenROAD session on a GRT-stage DB (5_1_grt.odb) timed twice on the SAME netlist:
#   G = estimate_parasitics -global_routing on the kit layer table (what the post-GRT gate sees), X = read_spef of the routed OpenRCX 6_final.spef.
# Dumps tt_path_dump (E / N / S rows) for the N worst setup endpoints of each basis: $OT_OUT.G.tsv / $OT_OUT.X.tsv.
# env: LIBS (liberty files), DB, SPEF, SDC (default /work/constraint.sdc), RC (default /work/setRC_rcx.tcl), OT_OUT, N (default 4000),
#      SETUP_PS (setup uncertainty, default 0), OT_PATH_DUMP (path of tt_path_dump.tcl), OT_GRT_LAYERS (default "-signal M2-M7 -clock M4-M7")
foreach lib $::env(LIBS) {read_liberty $lib}
read_db $::env(DB)
set sdc [expr {[info exists ::env(SDC)] ? $::env(SDC) : "/work/constraint.sdc"}]
read_sdc $sdc
set unc [expr {[info exists ::env(SETUP_PS)] ? $::env(SETUP_PS) : 0}]
if {$unc ne "" && $unc != 0 || [info exists ::env(SETUP_PS)]} {
  set_clock_uncertainty $unc -setup [all_clocks]
  foreach {launch capture} {clk vclk vclk clk} { catch {set_clock_uncertainty -from [get_clocks $launch] -to [get_clocks $capture] -setup $unc} }
}
catch {set_propagated_clock [get_clocks clk]}
set rc [expr {[info exists ::env(RC)] ? $::env(RC) : "/work/setRC_rcx.tcl"}]
source $rc
source $::env(OT_PATH_DUMP)
set n [expr {[info exists ::env(N)] ? $::env(N) : 4000}]
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
set_global_routing_layer_adjustment M4-M7 0
global_route -allow_congestion -start_incremental
global_route -allow_congestion -end_incremental
estimate_parasitics -global_routing
ot_tt_path_dump $::env(OT_OUT).G.tsv $n
read_spef $::env(SPEF)
set ::env(OT_TT_BASIS) "EXTRACTED (detail route + OpenRCX)"
ot_tt_path_dump $::env(OT_OUT).X.tsv $n
puts GRT_CAL_PROBE_DONE
exit
