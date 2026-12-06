read_db /w/routed.odb
if {![design_is_routed]} {error "Fixture did not survive routed ODB readback"}
drt::check_drc -output_file /w/fresh_readback.rpt
puts "V2_ACCESS_FRESH_READBACK_DONE"
