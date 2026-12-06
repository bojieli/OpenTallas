read_db /base/6_final.odb
if {![design_is_routed]} {error "candidate is unrouted"}
set pl /OpenROAD-flow-scripts/flow/platforms/asap7
extract_parasitics -ext_model_file $pl/rcx_patterns.rules
write_spef /out/6_final.spef
puts "EXTRACT_DONE"
