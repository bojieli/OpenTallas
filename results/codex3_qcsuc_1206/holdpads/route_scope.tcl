source /out/layout.tcl
create_clock -name clock_root -period 833.0 [get_ports root]
set clk_block [ord::get_db_block]
foreach net [$clk_block getNets] {
  if {[$net getSigType] eq "SIGNAL"} {$net setSigType CLOCK}
}
check_placement -verbose
set_routing_layers -signal M2-M9 -clock M6-M9
global_route -congestion_iterations 50
write_guides /out/clock.guide
write_db /out/clock_grt.odb
detailed_route -output_drc /out/drc.rpt -verbose 1
if {![design_is_routed]} {error "Scoped regional clock still has unrouted nets"}
write_db /out/clock_routed.odb
write_def /out/clock_routed.def
set plat /OpenROAD-flow-scripts/flow/platforms/asap7
set rules [glob -nocomplain $plat/rcx_patterns.rules $plat/rcx/rcx_patterns.rules]
if {[llength $rules] != 1} {error "Cannot identify stock ASAP7 RCX rules: $rules"}
extract_parasitics -ext_model_file [lindex $rules 0]
write_spef /out/clock_rcx.spef
