source /out/exact_libs.tcl
set corner $::env(CORNER)
set label $::env(LABEL)
ot_lib_load $corner /out/$label.$corner.libs.json
read_db $::env(INPUT_ODB)
read_sdc $::env(INPUT_SDC)
set_propagated_clock [get_clocks clk]
source /work/vclk_corner.tcl
ot_vclk_bind [string tolower $corner]
source /work/setRC_rcx.tcl
estimate_parasitics -placement
proc metrics {label corner} {
    foreach sense {max min} {
        set paths [find_timing_paths -path_delay $sense -group_path_count 1 -sort_by_slack]
        if {![llength $paths]} {error "No $sense paths"}
        set path [lindex $paths 0]
        puts [list RS0_TIMING $label $corner $sense [sta::time_sta_ui [$path slack]] [get_full_name [get_property $path startpoint]] [get_full_name [$path pin]]]
        report_checks -path_delay $sense -group_path_count 5 -digits 3 > /out/$label.$corner.$sense.rpt
    }
}
metrics $label $corner
if {[info exists ::env(REPAIR)] && $::env(REPAIR) eq "hold"} {
    repair_timing -hold -allow_setup_violations -hold_margin 18 -max_buffer_percent 35
    detailed_placement -use_diamond_legalizer -max_displacement {856 1409}
    check_placement
    estimate_parasitics -placement
    write_db /out/$label.hold.odb
    metrics $label.hold $corner
}
if {[info exists ::env(REPAIR)] && $::env(REPAIR) eq "pad"} {
    source /out/hold_pad.tcl
    ot_hold_pad $label 4 0 /out
    detailed_placement -use_diamond_legalizer -max_displacement {856 1409}
    check_placement
    global_connect
    estimate_parasitics -placement
    write_db /out/$label.pad.odb
    metrics $label.pad $corner
}
