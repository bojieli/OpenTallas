read_db /lane/fixed.odb
set_routing_layers -signal M2-M4 -clock M2-M4
global_route -verbose
write_db /lane/global.odb
