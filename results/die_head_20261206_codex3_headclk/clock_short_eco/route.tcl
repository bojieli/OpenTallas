read_db /out/source_clock.odb
source /out/clk_freeze.tcl
set_routing_layers -signal M2-M9 -clock M2-M9
set targets {ck_n8559 ck_pn8371_t_lep0N__clk_t9_6 ck_n8593}
set block [ord::get_db_block]
set frozen {}
foreach net [$block getNets] {
  set name [$net getName]
  set wire [$net getWire]
  if {$name in $targets} {
    if {$wire eq "NULL" || ![llength [$net getGuides]]} {
      error "Expected a wired and guided repair target: $name"
    }
    odb::dbWire_destroy $wire
    continue
  }
  if {$wire ne "NULL"} {
    ot_clk_fix_wire $net
    lappend frozen $name
  }
}
foreach name $targets {
  if {[$block findNet $name] eq "NULL"} { error "Missing clock short net $name" }
}
puts "CLOCK_SHORT_ECO_TARGETS $targets"
puts "CLOCK_SHORT_ECO_FROZEN [llength $frozen]"
detailed_route -droute_end_iter 0 -output_drc /out/combo_drc.rpt -output_maze /out/combo_maze.log
foreach name $frozen {
  set net [$block findNet $name]
  if {[ot_clk_wire_types $net] ne {64} || [ot_clk_wire_tokens $net] ne $::ot_clk_tok($name)} {
    error "Non-target clock wire changed: $name"
  }
}
foreach name $targets {
  set net [$block findNet $name]
  if {[$net getWire] eq "NULL"} { error "Clock wire was not rerouted: $name" }
}
if {![design_is_routed]} { error "regional clock fixture has unrouted nets" }
write_db /out/combo_drt.odb
puts OT_DETAIL_ROUTE_COMPLETE
