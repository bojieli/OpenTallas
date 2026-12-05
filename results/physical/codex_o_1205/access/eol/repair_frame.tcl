
# Size physical hold repair for both measured and specified launch/capture frames.
set codex_sampled 333.820744
set codex_ref $::env(OT_VCLK_FF)
set_clock_latency -source -early [expr {min($codex_sampled,$codex_ref)}] [lindex $vclks 0]
set_clock_latency -source -late [expr {max($codex_sampled,$codex_ref)}] [lindex $vclks 0]
puts "CODEX_REPAIR_FRAME measured $codex_sampled on 1495 pins; bound $codex_ref"
