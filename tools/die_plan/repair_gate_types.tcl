# repair_gate.py helper: dump name<TAB>wire types (ot_clk_wire_types: 64 FIXED, 96 ROUTED) of every net with a wire.
# env: OT_IN, OT_TYPES, OT_CLK_FREEZE_TCL (default /dp/clk_freeze.tcl, the die_plan dir mounted at /dp).
source [expr {[info exists ::env(OT_CLK_FREEZE_TCL)] ? $::env(OT_CLK_FREEZE_TCL) : "/dp/clk_freeze.tcl"}]
read_db $::env(OT_IN)
set f [open $::env(OT_TYPES) w]
foreach n [[ord::get_db_block] getNets] {
  set t [ot_clk_wire_types $n]
  if {[llength $t]} { puts $f "[$n getName]\t$t" }
}
close $f
puts "OT_TYPES done"
