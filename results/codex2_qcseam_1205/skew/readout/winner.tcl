# Requires an already-linked/timed design and the six-column fast bit readout.
# Produces a separate path record, keeping the canonical SEAM rows unchanged.
proc qc_prove_winners {bits_path proof_path} {
    set begin [clock milliseconds]
    set bits [open $bits_path r]
    if {[gets $bits] ne "group\tdst_pin\tsrc_pin\tcheck\tslack_ps\tleaf"} {
        error "Expected the six-column QC fast bit table at $bits_path"
    }
    set picked {}
    while {[gets $bits line]>=0} {
        lassign [split $line "\t"] group dst src mm value leaf
        set key [list $group $mm]
        if {![dict exists $picked $key] || $value<[lindex [dict get $picked $key] 0]} {
            dict set picked $key [list $value $dst $src $leaf]
        }
    }
    close $bits
    set f [open $proof_path w]
    puts $f [join {group check src_port dst_port leaf port_slack_ps path_slack_ps delta_ps actual_launch actual_capture status} "\t"]
    set unresolved 0
    foreach g $::OT_SEAMS {
        lassign $g group rows
        foreach mm {max min} {
            set src NA;set dst NA;set leaf NA;set value NA
            set w NA;set delta NA;set launch NA;set capture NA
            set status NO_PORT_PATH
            set key [list $group $mm]
            if {[dict exists $picked $key]} {
                lassign [dict get $picked $key] value dst src leaf
                set status NO_LEAF
                set q [sta::find_pin $leaf]
                if {$q eq "" || $q eq "NULL" || [sta::pin_property $q full_name] ne $leaf} {
                    set q ""
                    foreach obj [ot_leaf $dst input] {
                        if {[sta::pin_property $obj full_name] eq $leaf} {set q $obj;break}
                    }
                }
                if {$q ne ""} {
                    set status NO_THROUGH_PATH
                    set choices {}
                    if {[catch {
                        set choices [find_timing_paths -path_delay $mm -group_path_count 1 -endpoint_path_count 1 -through $q]
                    }]} {
                        if {[catch {set choices [find_timing_paths -path_delay $mm -group_count 1 -endpoint_count 1 -through $q]}]} {
                            set status PATH_QUERY_ERROR
                        }
                    }
                    foreach pe $choices {
                        set s [get_property $pe slack]
                        if {$s eq "" || [string match *INF* $s]} {continue}
                        if {$w eq "NA" || $s<$w} {
                            set w $s
                            set launch [get_full_name [get_property $pe startpoint]]
                            set capture [get_full_name [get_property $pe endpoint]]
                        }
                    }
                    if {$w ne "NA"} {
                        set delta [expr {$w-$value}]
                        set status PASS
                        if {abs($delta)>0.001} {set status SLACK_MISMATCH}
                        if {[lindex [split $launch /] 0] ne [lindex [split $src /] 0] ||
                            [lindex [split $capture /] 0] ne [lindex [split $dst /] 0]} {
                            set status INSTANCE_MISMATCH
                        }
                    }
                }
            }
            if {$status ne "PASS"} {incr unresolved}
            puts $f [join [list $group $mm $src $dst $leaf $value $w $delta $launch $capture $status] "\t"]
            flush $f
        }
    }
    close $f
    puts "QC_WINNER_READOUT_MS [expr {[clock milliseconds]-$begin}] UNRESOLVED $unresolved"
}
