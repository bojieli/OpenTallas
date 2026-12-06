read_db /out/region_scoped.odb
set_routing_layers -signal M2-M9 -clock M2-M9
detailed_route -droute_end_iter 0 -output_drc /out/combo_drc.rpt -output_maze /out/combo_maze.log
if {![design_is_routed]} { error "regional clock fixture has unrouted nets" }
write_db /out/combo_drt.odb
puts OT_DETAIL_ROUTE_COMPLETE
