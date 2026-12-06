foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/cor.odb
read_sdc /work/constraint.sdc
set_clock_uncertainty 0 -setup [all_clocks]
foreach {a b} {clk vclk vclk clk} {set_clock_uncertainty -from [get_clocks $a] -to [get_clocks $b] -setup 0}
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
pin_access
set_global_routing_layer_adjustment M4-M7 0.0
global_route -resistance_aware -critical_nets_percentage 20 -congestion_iterations 50 -congestion_report_iter_step 10 -congestion_report_file /work/cor-congestion.rpt -verbose -allow_congestion
estimate_parasitics -global_routing
report_worst_slack -max
write_guides /work/cor.guide
write_db /work/cor-grt.odb
set f [open /work/cor-tt.tsv w]
foreach e [find_timing_paths -path_delay max -group_path_count 200000 -endpoint_path_count 1 -slack_max 100] { puts $f "[sta::time_sta_ui [$e slack]]\t[get_full_name [$e pin]]\t[get_full_name [get_property $e startpoint]]" }
close $f
report_checks -path_delay max -group_path_count 2 -format full_clock_expanded > /work/cor-tt.rpt
exit
