set f [open /work/tt.libs]
foreach name [read $f] {
  if {$name ne ""} {read_liberty $name}
}
close $f
read_db /in/with_pa.odb
read_sdc /work/constraint.sdc
set_propagated_clock [all_clocks]
set_routing_layers -signal M2-M8 -clock M2-M8
source /tool/clk_freeze.tcl
source /tool/post_route_drv/eco_drt_guard.tcl
source /out/trim.tcl
source /out/geometry.tcl
proc say {msg} {puts "COLUMN $msg"}
check_placement
if {![design_is_routed]} {error "Native PA checkpoint is unwired"}
ot_clk_freeze /out
set ::clk_names {}
foreach name $::ot_clk_frozen_nets {dict set ::clk_names $name 1}
ot_eco2_seam_trim
write_db /out/pre_drt.odb
utl::set_metrics_stage "detailedroute__{}"
ot_eco_detailed_route -no_pin_access -output_drc /out/router.rpt -output_maze /out/maze.log -verbose 1 -drc_report_iter_step 1
set drc [drt::detailed_route_num_drvs]
utl::metric_int "route__drc_errors" $drc
ot_clk_freeze_assert col_truth_trim_drt
if {![design_is_routed]} {error "Column is unwired after native detailed route"}
set antenna [check_antennas -report_file /out/antenna.rpt]
utl::metric_int "antenna__violating__nets" $antenna
write_db /out/5_2_route.odb
write_def /out/5_2_route.def
puts "COLREP_NATIVE_ROUTE_COMPLETE drc=$drc antenna=$antenna"
