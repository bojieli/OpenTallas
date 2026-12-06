proc qc_clock_witnesses {bits_path corner output} {
    set mode [expr {$corner eq "TT" ? "max" : "min"}]
    set f [open $bits_path]
    if {[gets $f] ne "group\tdst_pin\tsrc_pin\tcheck\tslack_ps\tleaf"} {
        error "Unexpected seam table header"
    }
    set picked {}
    while {[gets $f line] >= 0} {
        lassign [split $line "\t"] group dst src check slack leaf
        if {$check ne $mode} {continue}
        if {![dict exists $picked $group] || $slack < [lindex [dict get $picked $group] 0]} {
            dict set picked $group [list $slack $dst $src $leaf]
        }
    }
    close $f
    set f [open $output w]
    puts $f "group\tport_slack_ps\tpath_slack_ps\tlaunch\tcapture\tcppr_ps\tstatus"
    foreach group [lsort [dict keys $picked]] {
        lassign [dict get $picked $group] slack dst src leaf
        set q [sta::find_pin $leaf]
        if {$q eq "" || $q eq "NULL"} {error "Missing pin $leaf"}
        set paths [find_timing_paths -path_delay $mode -group_path_count 1 -endpoint_path_count 1 -through $q]
        set path [lindex $paths 0]
        if {$path eq ""} {error "Missing path through $leaf"}
        set value [get_property $path slack]
        set launch [get_full_name [get_property $path startpoint]]
        set capture [get_full_name [get_property $path endpoint]]
        if {![catch {$path check_crpr} crpr]} {
            set credit [expr {abs($crpr) * 1e12}]
        } else {
            sta::redirect_string_begin
            set report_status [catch {sta::report_path_end $path}]
            set report [sta::redirect_string_end]
            if {$report_status || $report eq ""} {error "Missing path report"}
            set credit 0.0
            if {[regexp {(-?[0-9.]+)\s+-?[0-9.]+\s+clock reconvergence pessimism} $report -> crpr]} {
                set credit [expr {abs($crpr)}]
            }
        }
        set status PASS
        if {abs($value - $slack) > 0.001} {set status SLACK_MISMATCH}
        if {[lindex [split $launch /] 0] ne [lindex [split $src /] 0] ||
            [lindex [split $capture /] 0] ne [lindex [split $dst /] 0]} {set status INSTANCE_MISMATCH}
        puts $f [join [list $group $slack $value $launch $capture $credit $status] "\t"]
        flush $f
    }
    close $f
    puts "QC_CPPR_DONE [dict size $picked]"
}
