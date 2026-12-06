# This observer runs after native pair measurement, with the same routed SPEF and SDC.
if {$::ot_ps_method ne "tag"} {error "KVPC tap observation requires propagated clock tags"}
set kv_tap_file [open /out/clock_taps.tsv w]
puts $kv_tap_file "clock\tsource\tedge\tlate_ps\tearly_ps"
set kv_tap_rows 0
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
        }
    }
}
close $kv_tap_file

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

if {$kvpc_routed_corner eq "ff"} {
    set paths [find_timing_paths -path_delay min -from [all_registers -clock_pins] \
        -to [all_registers -data_pins] -group_path_count 1 -endpoint_path_count 1]
    if {![llength $paths]} {error "KVPC internal FF path set is empty"}
    set min_slack Inf
    foreach p $paths {
        set slack [get_property $p slack]
        if {$slack >= $min_slack} continue
        set min_slack $slack
        set launch [get_full_name [get_property $p startpoint]]
        set capture [get_full_name [get_property $p endpoint]]
    }
    puts [format "KVPC_FF_REGISTER_WNS_PS %.9f %s %s" $min_slack $launch $capture]
}
