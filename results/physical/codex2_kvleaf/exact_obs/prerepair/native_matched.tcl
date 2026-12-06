read_db /trial/prerepair/full.odb
set block [ord::get_db_block]
puts "SAVED_LAYER_BOUNDS [$block getMinRoutingLayer] [$block getMaxRoutingLayer]"
global_route -start_incremental -allow_congestion
if {![grt::have_routes]} {error "cannot restore routes for congestion recount"}
global_route -end_incremental -allow_congestion -verbose -congestion_report_file /trial/prerepair/matched_congestion.rpt
write_global_route_segments /trial/prerepair/matched_echo.seg
puts RECOUNT_DONE
