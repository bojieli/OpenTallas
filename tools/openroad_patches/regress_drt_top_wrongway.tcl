# TOOL-DRT0255: two M8 pins, pin a off-track in y, in an x range without an M7 track.  Env SYN_LAYERS = signal layer range.
set P /OpenROAD-flow-scripts/flow/platforms/asap7/lef
read_lef $P/asap7_tech_1x_201209.lef
read_lef $P/asap7sc7p5t_28_R_1x_220121a.lef
read_def /in/drt_top_wrongway.def
set_routing_layers -signal $::env(SYN_LAYERS)
global_route
set_thread_count 1
if {[catch {detailed_route -droute_end_iter 8 -verbose 1} msg]} { puts "SYN abort $msg" } else { puts "SYN violations [drt::detailed_route_num_drvs]" }
exit
