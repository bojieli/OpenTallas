read_db /lane/fixed.odb
set_routing_layers -signal M2-M4 -clock M2-M4
set_global_routing_layer_adjustment M2-M4 0.16
global_route -verbose
write_db /lane/relaxed-grt.odb
detailed_route -output_drc /lane/replacement-drt.rpt
write_db /lane/replacement-routed.odb
