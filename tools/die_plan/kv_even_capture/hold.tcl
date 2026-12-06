foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/cor-grt.odb
read_sdc /work/constraint.sdc
source /work/vclk_ff.sdc
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
set_global_routing_layer_adjustment M4-M7 0
global_route -allow_congestion -start_incremental
global_route -allow_congestion -end_incremental
estimate_parasitics -global_routing
set f [open /work/cor-ff.tsv w]
foreach e [find_timing_paths -path_delay min -group_path_count 200000 -endpoint_path_count 1 -slack_max 0] { puts $f "[sta::time_sta_ui [$e slack]]\t[get_full_name [$e pin]]\t[get_full_name [get_property $e startpoint]]" }
close $f
set paths [find_timing_paths -path_delay min -from [get_clocks clk] -to [get_clocks clk] -group_path_count 100000 -endpoint_path_count 1 -slack_max 0]
set fout [open /work/internal-ff.tsv w]
foreach p $paths {puts $fout "[sta::time_sta_ui [$p slack]]\t[get_full_name [$p pin]]\t[get_full_name [get_property $p startpoint]]"}
close $fout
set p [lindex [find_timing_paths -path_delay min -from [get_clocks clk] -to [get_clocks clk] -group_path_count 1 -sort_by_slack] 0]
puts "INTERNAL_FF worst_ps=[sta::time_sta_ui [$p slack]] negative=[llength $paths]"
exit
