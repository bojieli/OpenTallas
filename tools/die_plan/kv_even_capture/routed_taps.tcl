# Collect tap insertion from this session's bound routed ODB/SPEF.
set ::env(OT_TAP_REPORT_ONLY) 1
set ::env(OT_TAP_CLOCK) clk
source /work/clock_family.tcl
source /work/tap_balance.tcl
set block [ord::get_db_block]
foreach port {clk clk_t1 clk_t2 clk_t3 clk_c1 clk_c2 clk_c3 clk_c4} {
    set term [$block findBTerm $port]
    if {$term eq "NULL"} {error "missing ea clock tap $port"}
    set net [$term getNet]
    if {$net ne "NULL" && [llength [tb_sinks $net]] && ![dict exists $m $port]} {
        error "missing routed insertion measurement for loaded tap $port"
    }
}
set out [open /work/$::env(PREFIX)-$::env(CORNER)-taps.tsv w]
puts $out "port\txmin_dbu\tymin_dbu\txmax_dbu\tymax_dbu\tmean_ps\tmin_ps\tmax_ps\tsinks"
dict for {port values} $m {
    lassign $values mean min max sinks term
    set rect [$term getBBox]
    puts $out [join [list $port [$rect xMin] [$rect yMin] [$rect xMax] [$rect yMax] $mean $min $max $sinks] "\t"]
}
close $out
