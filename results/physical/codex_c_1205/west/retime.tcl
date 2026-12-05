set corner $::env(OT_CORNER)
foreach lib $::env(OT_LIBS) {read_liberty $lib}
set res [lindex [glob /work/run/results/asap7/*/base] 0]
read_db $res/6_final.odb
read_spef $res/6_final.spef
read_sdc /work/signoff/$corner/sdcdir/golden.sdc
set_propagated_clock [all_clocks]
set_clock_latency -source [expr {$corner eq "tt" ? 250.0 : 202.5}] [get_clocks vclk]
foreach unc {0.0 60.0} {
    set_clock_uncertainty -setup $unc [all_clocks]
    set_clock_uncertainty -setup [expr {$unc/2}] -from [get_clocks vclk] -to [get_clocks clk]
    set_clock_uncertainty -setup [expr {$unc/2}] -from [get_clocks clk] -to [get_clocks vclk]
    set_clock_uncertainty -hold 25 [all_clocks]
    set_clock_uncertainty -hold 12.5 -from [get_clocks vclk] -to [get_clocks clk]
    set_clock_uncertainty -hold 12.5 -from [get_clocks clk] -to [get_clocks vclk]
    puts [format "RETIME %s setup_unc %.1f setup_ws_ps %.3f raw_hold_ws_ps %.3f" $corner $unc [worst_slack -max] [worst_slack -min]]
    report_checks -path_delay max -group_path_count 4 -format full_clock_expanded > /out/${corner}_${unc}_max.rpt
    report_checks -path_delay min -group_path_count 4 -format full_clock_expanded > /out/${corner}_${unc}_min.rpt
}
