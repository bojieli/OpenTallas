set d /work/run/results/asap7/codex_native1666/base
set stage $::env(KV_STAGE)
set c $::env(OT_VCLK_CORNER)
set f [open /tools/$c.sha256 r]
foreach line [split [string trim [read $f]] "\n"] {
    read_liberty [lindex $line 1]
}
close $f
read_db $d/$stage.odb
set chosen [expr {[info exists ::env(KV_SDC)] ? $::env(KV_SDC) : "/work/constraint.sdc"}]
read_sdc $chosen
source /work/vclk_corner.tcl
set_propagated_clock [all_clocks]
if {$stage eq "6_final"} {
    read_spef $d/6_final.spef
    set wire extracted
} else {
    source /work/setRC_rcx.tcl
    if {[string match 5_* $stage]} {
        estimate_parasitics -global_routing
        set wire global
    } else {
        estimate_parasitics -placement
        set wire placed
    }
}
puts [format "KV_RESULT stage=%s corner=%s rc=%s setup_ps=%.4f hold_ps=%.4f ports=%d clocks=%d" $stage $c $wire [worst_slack -max] [worst_slack -min] [llength [get_ports *]] [llength [all_clocks]]]
report_checks -path_delay max -group_path_count 2 -format full_clock_expanded > /out/${stage}_${c}_max.rpt
report_checks -path_delay min -group_path_count 2 -format full_clock_expanded > /out/${stage}_${c}_min.rpt
if {$stage eq "6_final"} {
    report_parasitic_annotation > /out/final_${c}_annotation.rpt
    # External tap delivery belongs to the die, not the exported type ETM.
    set_clock_latency -source 0 [all_clocks]
    write_timing_model -library_name kv3_hgi_part_${c} /out/kv3_hgi_part_${c}.lib
    if {$c eq "tt"} {
        write_abstract_lef -bloat_factor 0 /out/kv3_hgi_part_exact.lef
    }
}
