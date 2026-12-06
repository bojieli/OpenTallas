# Collect tap insertion from this session's bound routed ODB/SPEF.
set ::env(OT_TAP_REPORT_ONLY) 1
set ::env(OT_TAP_CLOCK) clk
source /work/clock_family.tcl
source /work/tap_balance.tcl
if {![info exists m] || [dict size $m] != 8} {
    error "expected eight loaded timing taps"
}
set out [open /work/$::env(PREFIX)-$::env(CORNER)-taps.tsv w]
puts $out "port\txmin_dbu\tymin_dbu\txmax_dbu\tymax_dbu\tmean_ps\tmin_ps\tmax_ps\tsinks"
dict for {port values} $m {
    lassign $values mean min max sinks term
    set rect [$term getBBox]
    puts $out [join [list $port [$rect xMin] [$rect yMin] [$rect xMax] [$rect yMax] $mean $min $max $sinks] "\t"]
}
close $out
