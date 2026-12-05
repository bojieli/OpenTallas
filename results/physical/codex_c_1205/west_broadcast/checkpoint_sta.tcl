foreach lib $::env(LIBRARIES) {read_liberty $lib}
set base [lindex [glob /work/run/results/asap7/*/base] 0]
read_db "$base/$::env(ODB)"
read_sdc /work/constraint.sdc
if {$::env(CORNER_VIEW) eq "ff"} {source /work/vclk_ff.sdc}
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
estimate_parasitics -placement
set rr [all_registers -cells]
set groups [dict create internal [list -from $rr -to $rr] input [list -from [all_inputs -no_clocks] -to $rr] output [list -from $rr -to [all_outputs]] all {}]
dict for {group selection} $groups {
    foreach check {min max} {
        set paths [find_timing_paths {*}$selection -path_delay $check -group_path_count 100000 -endpoint_path_count 1 -slack_max 0]
        set nbad [llength $paths]
        # OpenSTA can return one result per path group, even at count=1.
        set worst [find_timing_paths {*}$selection -path_delay $check -group_path_count 1 -endpoint_path_count 1]
        set slack 1e30
        set endpoint ""
        foreach path $worst {
            set current [sta::time_sta_ui [$path slack]]
            if {$current < $slack} {
                set slack $current
                set endpoint [get_full_name [$path pin]]
            }
        }
        if {$endpoint ne ""} {
            if {$group eq "all" && abs($slack - [worst_slack -$check]) > 0.02} {error "path slack does not match global slack"}
            puts [format "WEST_STA %s %s %s %s negative_endpoints=%d worst_ps=%.3f endpoint=%s" $::env(ODB) $::env(CORNER_VIEW) $group $check $nbad $slack $endpoint]
        }
    }
}
