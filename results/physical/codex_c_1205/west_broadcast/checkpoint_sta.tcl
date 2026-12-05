foreach lib $::env(LIBRARIES) {read_liberty $lib}
set base [lindex [glob /work/run/results/asap7/*/base] 0]
read_db "$base/$::env(ODB)"
read_sdc /work/constraint.sdc
if {$::env(CORNER_VIEW) eq "ff"} {source /work/vclk_ff.sdc}
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
estimate_parasitics -placement
set rr [all_registers -cells]
foreach {group from to} [list internal $rr $rr input [all_inputs -no_clocks] $rr output $rr [all_outputs]] {
    foreach check {min max} {
        set paths [find_timing_paths -from $from -to $to -path_delay $check -group_path_count 100000 -endpoint_path_count 1 -slack_max 0]
        set worst [find_timing_paths -from $from -to $to -path_delay $check -group_path_count 1 -endpoint_path_count 1]
        if {[llength $worst]} {
            set p [lindex $worst 0]
            puts [format "WEST_STA %s %s %s %s negative_endpoints=%d worst_ps=%.3f endpoint=%s" $::env(ODB) $::env(CORNER_VIEW) $group $check [llength $paths] [sta::time_sta_ui [$p slack]] [get_full_name [$p pin]]]
        }
    }
}
foreach check {min max} {
    set ends [find_timing_paths -path_delay $check -group_path_count 100000 -endpoint_path_count 1 -slack_max 0]
    set pd [lindex [find_timing_paths -path_delay $check -group_path_count 1 -endpoint_path_count 1] 0]
    if {$pd ne ""} {
        puts [format "WEST_STA %s %s all %s negative_endpoints=%d worst_ps=%.3f endpoint=%s" $::env(ODB) $::env(CORNER_VIEW) $check [llength $ends] [worst_slack -$check] [get_full_name [$pd pin]]]
    }
}
