set f [open /sta/libs.txt]
foreach l [split [string trim [read $f]]] {read_liberty $l}
close $f
read_db /work/parent.odb
read_sdc /work/constraint.sdc
read_sdc /work/core_taps_ff.sdc
set_propagated_clock [all_clocks]
read_spef /work/final.spef
puts "FF_GOLDEN"
report_worst_slack -min -digits 3
report_checks -path_delay min -digits 3
set_clock_latency -source 364.5 [get_clocks vclk]
puts "FF_VCLK_364p5"
report_worst_slack -min -digits 3
report_checks -path_delay min -digits 3
