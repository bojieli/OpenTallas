set arm $::env(DB)
read_db /work/$arm.odb
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
set_global_routing_layer_adjustment M4-M7 0
set b [ord::get_db_block]
set n 0
foreach net [$b getNets] {if {[llength [$net getGuides]]} {incr n}}
global_route -allow_congestion -start_incremental
if {![grt::have_routes]} {error "whole guided routing map unavailable"}
puts "AC_HYDRATE whole_saved_guides=$n"
global_route -allow_congestion -end_incremental -verbose -congestion_report_file /work/$arm-hydrate-congestion.rpt
write_db /work/$arm-hydrate.odb
