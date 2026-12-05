set ac_blk [ord::get_db_block]
set ac_count 0
foreach ac_name {clk clk_c3 clk_c4 clk_t1 clk_t2} {
 set ac_net [$ac_blk findNet $ac_name]
 if {$ac_net eq "NULL" || [llength [$ac_net getBTerms]]!=1 || [llength [$ac_net getITerms]]!=1 || [llength [$ac_net getGuides]]==0} {error "missing verified clock topology: $ac_name"}
 set ac_wire [$ac_net getWire]
 if {$ac_wire ne "NULL"} {odb::dbWire_destroy $ac_wire; incr ac_count}
}
puts "AC_CLOCK_PORT_REROUTE selected=5 reopened=$ac_count"
