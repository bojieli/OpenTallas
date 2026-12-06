set f [open /libs.txt]
foreach name [split [read $f] "\n"] {
  if {$name ne ""} {read_liberty $name}
}
close $f
read_db /seed.odb
source /tool/clk_freeze.tcl
source /tool/post_route_drv/eco_drt_guard.tcl
source /out/trim.tcl
source /out/seam.tcl
source /out/child_cuts.tcl
proc say {msg} {puts "SEAM $msg"}
ot_clk_freeze /out
set ::clk_names {}
foreach name $::ot_clk_frozen_nets {dict set ::clk_names $name 1}
ot_eco2_seam_trim
set blk [ord::get_db_block]
set initial_obs [expr {[llength [$blk getObstructions]] - [llength $::seam_obs]}]
set_routing_layers -signal M2-M8 -clock M2-M8
set_global_routing_layer_adjustment M2-M8 0.25
foreach name $::seam_nets {
  set net [$blk findNet $name]
  if {$net eq "NULL" || [dict exists $::clk_names $name] || [$net isSpecial]} {
    error "Cannot rip selected seam net $name"
  }
  set wire [$net getWire]
  if {$wire eq "NULL"} {error "Missing selected seam wire $name"}
  odb::dbWire_destroy $wire
  foreach guide [$net getGuides] {odb::dbGuide_destroy $guide}
  grt::add_net_to_route $net
}
if {[llength $::seam_nets]} {
  pin_access
  global_route -guide_file /out/route.guide -congestion_iterations 30 -verbose
}
write_db /out/5_1_grt.odb
utl::set_metrics_stage "detailedroute__{}"
ot_eco_detailed_route -output_drc /out/router.rpt -output_maze /out/maze.log -verbose 1 -drc_report_iter_step 1
set drc [drt::detailed_route_num_drvs]
utl::metric_int "route__drc_errors" $drc
ot_clk_freeze_assert etile_seam_drt
foreach obs $::seam_obs {odb::dbObstruction_destroy $obs}
if {[llength [$blk getObstructions]] != $initial_obs} {error "Temporary obstruction count mismatch"}
if {![design_is_routed]} {error "Incomplete detailed route"}
set antenna [check_antennas -report_file /out/antenna.rpt]
utl::metric_int "antenna__violating__nets" $antenna
write_db /out/5_2_route.odb
write_def /out/5_2_route.def
puts "ETILE_SEAM_ROUTED drc=$drc antenna=$antenna"
