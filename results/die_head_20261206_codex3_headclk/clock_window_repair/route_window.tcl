set dir /out/net$::env(WINDOW)
read_db $dir/window.odb
set_routing_layers -signal M2-M9 -clock M2-M9
detailed_route -droute_end_iter 0 -output_drc $dir/drc.rpt
if {![design_is_routed]} { error "target clock window is not routed" }
write_db $dir/routed.odb
puts OT_WINDOW_ROUTED
