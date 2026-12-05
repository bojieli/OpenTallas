foreach file [lsort [glob /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/*RVT_TT*.lib*]] {read_liberty $file}
read_db input.odb
read_sdc constraint.sdc
set_routing_layers -signal M2-M8 -clock M4-M8
set_global_routing_layer_adjustment M2-M8 0.25
global_route -congestion_iterations 10 -allow_congestion -congestion_report_file congestion.rpt -verbose
report_wire_length -global_route -summary
