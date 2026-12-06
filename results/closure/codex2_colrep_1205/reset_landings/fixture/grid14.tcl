set f /m/reset/fixture
set lf /OpenROAD-flow-scripts/flow/platforms/asap7/lef
puts [glob $lf/*]
read_lef /m/veg.lef
foreach p [glob -nocomplain $lf/asap7sc7p5t_28_*1x*.lef] {read_lef $p}
read_def $f/grid14.def
read_guides $f/input.guide
set_routing_layers -signal M2-M8 -clock M2-M8

if {$::env(MODE) eq "grid14"} {
 detailed_route -single_step_dr -output_drc $f/grid14.rpt -verbose 1
 drt::step_dr 14 0 3 8 0 8 0.95 3 1
 puts "GRID_PASS initial drvs=[drt::detailed_route_num_drvs]"
 for {set i 1} {$i<=22 && [drt::detailed_route_num_drvs]>0} {incr i} {
  set offset [expr {-1*(($i-1)%7)}]
  drt::step_dr 14 $offset 8 8 32 16 0.95 0 0
  puts "GRID_PASS $i drvs=[drt::detailed_route_num_drvs]"
 }
 drt::step_end
 set d [drt::detailed_route_num_drvs]
 utl::metric_int route__drc_errors $d
 puts "GRID_END drvs=$d routed=[design_is_routed]"
 write_db $f/grid14.odb
} else {
 detailed_route -verbose 1 -output_drc $f/grid7.rpt
}
