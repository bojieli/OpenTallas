# Route the already placed, signed e0 netlist through M5 so the parent can
# use M6/M7 without competing with its internal signal routes. Preserve the
# original PG, instance placement, pin geometry and clock-tree connectivity.
read_db /work/input/kv3_head_eighth_e0__77bf22569002.odb
set block [ord::get_db_block]
set ripped 0
foreach net [$block getNets] {
  if {[$net isSpecial] || [$net getSigType] in {POWER GROUND}} continue
  foreach guide [$net getGuides] { odb::dbGuide_destroy $guide }
  set wire [$net getWire]
  if {$wire ne "NULL"} {
    odb::dbWire_destroy $wire
    incr ripped
  }
}
puts "PAIRABS reharden removed ordinary signal wires=$ripped; original PG preserved"
set_routing_layers -signal M2-M5 -clock M2-M5
set_global_routing_layer_adjustment M2 0.4
set_global_routing_layer_adjustment M3 0.4
set prefix /work/hg-reharden
global_route -congestion_iterations 10 -congestion_report_file $prefix/congestion.rpt -guide_file $prefix/route.guide -verbose
write_db $prefix/5_1_grt.odb
detailed_route -output_drc $prefix/5_2_route.rpt
write_db $prefix/5_2_route.odb
write_def $prefix/5_2_route.def
write_abstract_lef -bloat_factor 0 $prefix/e0.reharden.exact.lef
