set output /work/$::env(PAIR_OUT)
if {$::env(PAIR_STEP) eq "access"} {
  read_db /work/$::env(PAIR_SOURCE)/5_1_grt.odb
  set_routing_layers -signal M2-M5 -clock M2-M5
  pin_access
  write_db $output/5_1_pin_access.odb
  puts "PAIRABS durable M5 pin-access checkpoint written"
} elseif {$::env(PAIR_STEP) eq "route"} {
  read_db $output/5_1_pin_access.odb
  set_routing_layers -signal M2-M5 -clock M2-M5
  utl::set_metrics_stage "detailedroute__{}"
  detailed_route -no_pin_access -output_drc $output/5_2_route.rpt
  write_db $output/5_2_route.odb
  write_def $output/5_2_route.def
  write_abstract_lef -bloat_factor 0 $output/$::env(PAIR_ABSTRACT)
} else {
  error "PAIR_STEP must be access or route"
}
