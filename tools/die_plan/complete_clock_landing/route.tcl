# ROUTE-THREADS: openroad runs ONE thread (sta::thread_count 1) unless a count is set; detailed_route then needs ~2 h per iteration (nk_t5 12-24).
# Keep a count the caller already set (openroad -threads N, an earlier set_thread_count: sta::thread_count > 1), else OT_THREADS, else 16.
if {[sta::thread_count] <= 1} { set_thread_count [expr {[info exists ::env(OT_THREADS)] && $::env(OT_THREADS) ne "" ? $::env(OT_THREADS) : 16}] }
puts "ECO THREADS (sta::thread_count) [sta::thread_count]"
read_db /out/clock_leaf_fixture.odb
set_routing_layers -signal M2-M5 -clock M2-M5
set_global_routing_layer_adjustment M2-M5 0.3
global_route -guide_file /out/clock_component.guide -verbose
write_db /out/clock_component_grt.odb
detailed_route -output_drc /out/clock_component.drc -droute_end_iter 10 -verbose 1
write_db /out/clock_component_routed.odb
