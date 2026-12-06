set f [open /libs.txt]
foreach name [split [read $f] "\n"] {
  if {$name ne ""} {read_liberty $name}
}
close $f
read_db /input.odb
read_sdc /work/constraint.sdc
set_propagated_clock [all_clocks]
set_routing_layers -signal M2-M8 -clock M2-M8
if {![design_is_routed]} {error "Expected a complete routed seed"}
source /tool/clk_freeze.tcl
source /tool/post_route_drv/eco_drt_guard.tcl
source /out/trim.tcl
source /out/geometry.tcl
proc say {msg} {puts "ETILE_TIP $msg"}
ot_clk_freeze /out
set ::clk_names {}
foreach nm $::ot_clk_frozen_nets {dict set ::clk_names $nm 1}
foreach row $::seam_trim {
  set nm [lindex $row 0]
  if {[dict exists $::clk_names $nm]} {error "Expected a signal cap, found a clock on $nm"}
}
ot_eco2_seam_trim
set fixed {}
foreach row $::seam_trim {
  set nm [lindex $row 0]
  set net [[ord::get_db_block] findNet $nm]
  if {[ot_clk_fix_wire $net] != 1} {error "Could not encode fixed route on $nm"}
  $net setDoNotTouch 1
  lappend fixed $nm
}
puts "ETILE_TIP_FIXED_SIGNAL [llength $fixed] $fixed"
check_placement
write_db /out/pre_drt.odb
utl::set_metrics_stage "detailedroute__{}"
ot_eco_detailed_route -no_pin_access -output_drc /out/router.rpt -output_maze /out/maze.log -verbose 1 -drc_report_iter_step 1
set drc [drt::detailed_route_num_drvs]
utl::metric_int "route__drc_errors" $drc
ot_clk_freeze_assert etile_tip_drt
if {![design_is_routed]} {error "Incomplete native route after fixing signal tips"}
set antenna [check_antennas -report_file /out/antenna.rpt]
utl::metric_int "antenna__violating__nets" $antenna
write_db /out/5_2_route.odb
write_def /out/5_2_route.def
puts "ETILE_TIP_ROUTE_COMPLETE drc=$drc antenna=$antenna"
