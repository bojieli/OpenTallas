foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/$::env(DB).odb
read_sdc /work/constraint.sdc
set_clock_uncertainty 60 -setup [all_clocks]
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
pin_access
global_route -congestion_iterations 40 -congestion_report_iter_step 10 -congestion_report_file /work/$::env(DB)-congestion.rpt -verbose -allow_congestion
estimate_parasitics -global_routing
report_worst_slack -max
report_worst_slack -min
write_guides /work/$::env(DB).guide
write_db /work/$::env(DB)-grt.odb
