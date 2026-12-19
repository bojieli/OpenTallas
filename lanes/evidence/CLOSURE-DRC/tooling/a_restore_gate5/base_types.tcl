# dump name<TAB>wire types (ot_clk_wire_types: 64 FIXED, 96 ROUTED) of every net with a wire
source /dp/clk_freeze.tcl
read_db $::env(OT_IN)
set f [open $::env(OT_TYPES) w]
foreach n [[ord::get_db_block] getNets] {
  set t [ot_clk_wire_types $n]
  if {[llength $t]} { puts $f "[$n getName]\t$t" }
}
close $f
puts "OT_TYPES done"
