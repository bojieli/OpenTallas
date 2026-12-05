read_db /seed.odb
set block [ord::get_db_block]
if {[$block getName] ne "dsfd_bf_front_roots"} {error "unexpected front master"}
set full {}
set n 0
foreach net [$block getNets] {
 if {[llength [$net getRSegs]]} {incr n}
}
puts "SOURCE_PARASITIC_NETS $n"
if {$n==0} {
 define_process_corner -ext_model_index 0 X
 extract_parasitics -ext_model_file /OpenROAD-flow-scripts/flow/platforms/asap7/rcx_patterns.rules
}
write_spef /out/6_final.spef
write_verilog /out/6_final.v
puts "FRONT_EXTRACT_COMPLETE"
