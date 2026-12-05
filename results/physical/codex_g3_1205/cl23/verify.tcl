source /out/load.tcl
set f [open /out/$::env(LABEL).tsv w]
foreach lane {i_kvpc_Q_N_o_next i_hsl_Q_N_fo} {
    set ports [get_ports -quiet cland_fstart_in_${lane}*]
    if {[llength $ports] != 1} {error "bad fstart $lane"}
    set paths [find_timing_paths -from $ports -path_delay max -group_path_count 20000 -endpoint_path_count 1 -unique_paths_to_endpoint]
    set n 0
    foreach p $paths {
        set end [get_full_name [get_property $p endpoint]]
        if {[string match *u_wen*/D $end]} {
            puts $f "$lane\t$end\t[get_property $p slack]"
            incr n
        }
    }
    puts "FSTART_COVERAGE $lane $n"
}
close $f
puts "POSTPLACE_TT [sta::worst_slack -max]"
check_placement
report_checks -path_delay max -group_path_count 1 -format end -digits 4 > /out/worst.rpt
report_worst_slack -max -digits 5
