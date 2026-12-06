# Native OpenROAD route entry adapted from the pinned serdes_arm/route.tcl.
source /runlane/eco_drt_guard.tcl
utl::set_metrics_stage "detailedroute__{}"
set base asap7/dp_ot_s81sl_leaf__t74/base
set r /work/run/results/$base
set reports /work/run/reports/$base
read_db $r/5_1_grt.odb
ot_eco_detailed_route -no_pin_access -output_drc $reports/5_route_drc.rpt -output_maze $r/maze.log -droute_end_iter 64 -verbose 1 -drc_report_iter_step 5
set count [drt::detailed_route_num_drvs]
set antenna [check_antennas -report_file $reports/drt_antennas.log]
utl::metric_int antenna__violating__nets $antenna
puts "FOCUSED_DRT router_drc=$count antenna_nets=$antenna"
write_db $r/5_2_route.odb
