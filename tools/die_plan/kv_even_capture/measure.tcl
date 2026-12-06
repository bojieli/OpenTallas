foreach lib $::env(LIBS) {read_liberty $lib}
read_db $::env(DB)
read_sdc /work/constraint.sdc
if {$::env(CORNER) eq "ff"} {source /work/vclk_ff.sdc}
set setup_uncertainty $::env(SETUP_PS)
set_clock_uncertainty $setup_uncertainty -setup [all_clocks]
foreach {launch capture} {clk vclk vclk clk} {
    set_clock_uncertainty -from [get_clocks $launch] -to [get_clocks $capture] -setup $setup_uncertainty
}
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
if {[info exists ::env(SPEF)]} {
    read_spef $::env(SPEF)
} elseif {[string match placement-* $::env(PREFIX)]} {
    estimate_parasitics -placement
} else {
    set_routing_layers -signal M2-M7 -clock M4-M7
    set_macro_extension 0
    set_global_routing_layer_adjustment M4-M7 0
    global_route -allow_congestion -start_incremental
    global_route -allow_congestion -end_incremental
    estimate_parasitics -global_routing
}
if {[string match hybrid-* $::env(PREFIX)]} {
    read_spef /work/retained.spef
    report_parasitic_annotation
}
if {[info exists ::env(SPEF)] && [file exists /work/routed_taps.tcl]} {source /work/routed_taps.tcl}
set mode [expr {$::env(CORNER) eq "tt" ? "max" : "min"}]
set cut [expr {$mode eq "max" ? -42 : 0}]
foreach {tag options} [list all {} internal [list -from [get_clocks clk] -to [get_clocks clk]]] {
    set paths [find_timing_paths -path_delay $mode {*}$options -group_path_count 100000 -endpoint_path_count 1 -slack_max 100]
    set worst Inf
    set fails 0
    set output [open /work/$::env(PREFIX)-$::env(CORNER)-$tag.tsv w]
    foreach p $paths {
        set slack [sta::time_sta_ui [$p slack]]
        set worst [expr {min($worst,$slack)}]
        if {$slack < $cut} {incr fails}
        puts $output "$slack\t[get_full_name [$p pin]]\t[get_full_name [get_property $p startpoint]]"
    }
    close $output
    if {![llength $paths]} {
        set path [lindex [find_timing_paths -path_delay $mode {*}$options] 0]
        if {$path eq ""} {error "No timed path for $tag"}
        set worst [sta::time_sta_ui [$path slack]]
    }
    puts "TIMING $tag $::env(CORNER) $mode worst_ps=$worst below_gate=$fails"
    report_checks -path_delay $mode {*}$options -group_path_count 8 -endpoint_path_count 1 -format full_clock_expanded -fields {slew cap fanout} > /work/$::env(PREFIX)-$::env(CORNER)-$tag.rpt
}
