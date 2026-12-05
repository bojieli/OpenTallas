foreach lib $::env(OT_LIBS) {read_liberty $lib}
read_db /in/5_1_grt.odb
read_sdc /out/tt.1666.sdc
set_propagated_clock [all_clocks]
source /work/setRC_rcx.tcl
set_routing_layers -signal M2-M7 -clock M2-M7
set_global_routing_layer_adjustment M2-M7 0.25
global_route -start_incremental
set ::env(OT_PRD_HOLD_PLAN) /out/hold.tsv
set ::env(RESULTS_DIR) /out
source /out/insert.tcl
check_placement -verbose
global_route -end_incremental -guide_file /out/eco.guide -congestion_report_file /out/eco_cong.rpt
estimate_parasitics -global_routing
puts [format "ECO_TT_SETUP %.3f" [worst_slack -max]]
write_db /out/5_1_grt.odb
write_sdc /out/eco.sdc
