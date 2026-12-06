# This observer runs after native pair measurement, with the same routed SPEF and SDC.
if {$::ot_ps_method ne "tag"} {error "KVPC tap observation requires propagated clock tags"}
set kv_tap_file [open /out/clock_taps.tsv w]
puts $kv_tap_file "clock\tsource\tedge\tlate_ps\tearly_ps"
set kv_tap_rows 0
set kv_used_ports {}
foreach kv_clock [all_clocks] {
    set kv_name [get_full_name $kv_clock]
    foreach kv_source [get_property $kv_clock sources] {
        set kv_port [get_full_name $kv_source]
        if {![llength [get_ports -quiet $kv_port]]} continue
        foreach kv_edge {rise fall} {
            set kv_early [ot_ps_ckarr $kv_source $kv_clock min $kv_edge]
            set kv_late [ot_ps_ckarr $kv_source $kv_clock max $kv_edge]
            if {$kv_early eq "" || $kv_late eq ""} continue
            puts $kv_tap_file [join [list $kv_name $kv_port $kv_edge $kv_late $kv_early] \t]
            incr kv_tap_rows
            dict set kv_used_ports $kv_port 1
        }
    }
}
close $kv_tap_file

set kv_site_file [open /out/clock_tap_sites.tsv w]
puts $kv_site_file "source\tlayer\tx_min_dbu\ty_min_dbu\tx_max_dbu\ty_max_dbu"
set kv_block [ord::get_db_block]
foreach kv_port [lsort [dict keys $kv_used_ports]] {
    set kv_bterm [$kv_block findBTerm $kv_port]
    if {$kv_bterm eq "NULL" || $kv_bterm eq ""} {error "No routed BTerm for clock source $kv_port"}
    foreach kv_bpin [$kv_bterm getBPins] {
        foreach kv_box [$kv_bpin getBoxes] {
            puts $kv_site_file [join [list $kv_port [[$kv_box getTechLayer] getName] \
                [$kv_box xMin] [$kv_box yMin] [$kv_box xMax] [$kv_box yMax]] \t]
        }
    }
}
close $kv_site_file

set kv_path_file [open /out/path_taps.tsv w]
puts $kv_path_file "launch\tcapture_data_pin\tcheck\tsource\troot_edge\troot_arrival_ps\tlaunch_clock_pin\tlaunch_late_ps\tlaunch_early_ps"
dict for {kv_key kv_value} $::ot_ps_source_witnesses {
    lassign $kv_key kv_launch kv_endpoint kv_check
    lassign $kv_value kv_source kv_root_edge kv_root_arrival
    lassign [dict get $::ot_ps_R $kv_launch] kv_pin kv_clock kv_late kv_early
    puts $kv_path_file [join [list $kv_launch $kv_endpoint $kv_check $kv_source $kv_root_edge $kv_root_arrival $kv_pin $kv_late $kv_early] \t]
}
close $kv_path_file
if {!$kv_tap_rows || $::ot_ps_method ne "tag"} {error "KVPC tap observation did not retain source tags"}
puts "KVPC_ROUTED_TAPS $kv_tap_rows path_witnesses [dict size $::ot_ps_source_witnesses]"
