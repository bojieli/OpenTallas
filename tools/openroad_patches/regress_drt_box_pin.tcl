# ROUTER-DRT1231: pin p (M5) sticks 10 dbu below the y=7560 border (gcell 540, box 7) of the first 7x7 work box; every access point is above it and
# the pre-drawn wire of net n ends on the part below.  Env SYN_DEF = fixture, SYN_ITERS = droute_end_iter.
set P /OpenROAD-flow-scripts/flow/platforms/asap7/lef
read_lef $P/asap7_tech_1x_201209.lef
read_lef $P/asap7sc7p5t_28_R_1x_220121a.lef
read_def /in/$::env(SYN_DEF).def
set_routing_layers -signal M2-M7
global_route
set_thread_count 1
if {[catch {detailed_route -droute_end_iter $::env(SYN_ITERS) -output_drc /tmp/syn.drc -verbose 1} msg]} {
  puts "SYN abort $msg"
  exit
}
puts "SYN done violations [drt::detailed_route_num_drvs]"
write_db /tmp/syn.odb
exit
