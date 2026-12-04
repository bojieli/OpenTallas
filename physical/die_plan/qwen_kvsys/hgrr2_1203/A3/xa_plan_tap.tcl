# V2: each ex tap port as its own PROPAGATED clock of the same waveform (so no ideal-clock macro tree subtraction), source latency = the
# plan's tap (constraint.sdc, -early = the capture side of setup).  Launch flops stay on clk, ideal 250 at the flop pin.
foreach {i p early} {0 clk_c20 -23.0 1 clk_c21 -3.4 2 clk_c22 -0.8 3 clk_c23 -9.7} {
  create_clock -name mck$i -period 833.0 [get_ports $p]
  set_propagated_clock [get_clocks mck$i]
  set_clock_latency -source -early $early [get_clocks mck$i]
  set_clock_latency -source -late $early [get_clocks mck$i]
}
rep PLAN_TAP_OWN_CLOCK
