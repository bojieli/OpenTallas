set c $::env(CORNER)
set mode [expr {$c eq "FF" ? "min" : "max"}]
source /tools/timing_libs.tcl
ot_lib_load $c /out/libs_$c.json /work/config.mk
read_db [lindex [glob /work/run/results/asap7/*/base/4_cts.odb] 0]
read_sdc /out/trial.sdc
set_propagated_clock [all_clocks]
source /work/setRC_rcx.tcl
estimate_parasitics -placement
if {$c eq "FF"} {
    read_sdc /work/core_taps_ff.sdc
    set_clock_latency -source 202.5 [get_clocks vclk]
    set clk_ports {}
    foreach k [all_clocks] {
        foreach s [get_property $k sources] {
            lappend clk_ports [get_full_name $s]
        }
    }
    set inputs {}
    foreach p [all_inputs] {
        if {[get_full_name $p] ni $clk_ports} {lappend inputs $p}
    }
    set_input_delay -min -40 -clock vclk $inputs
    set_output_delay -min 0 -clock vclk [all_outputs]
} else {
    set_clock_latency -source 250 [get_clocks vclk]
}
report_checks -path_delay $mode -group_path_count 1 -fields {slew cap input_pin} -digits 3
set paths [find_timing_paths -path_delay $mode -group_path_count 100000 -endpoint_path_count 1 -unique_paths_to_endpoint -slack_max 0 -sort_by_slack]
set f [open /out/negative_$c.tsv w]
foreach path $paths {
    puts $f "[get_full_name [get_property $path startpoint]]\t[get_full_name [get_property $path endpoint]]\t[get_property $path slack]"
}
close $f
report_worst_slack -$mode -digits 4
puts "NEGATIVE_PATHS [llength $paths]"
