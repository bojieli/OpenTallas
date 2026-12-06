# Resolve exact object names against the linked, post-ECO parent. A missing
# name falls back to the canonical resolver, including packed port aliases.
proc qc_inputs {d} {
    set pin [sta::find_pin $d]
    if {$pin eq "" || $pin eq "NULL"} {return [ot_leaf $d input]}
    if {![$pin is_hierarchical]} {return [list $pin]}
    set net [sta::find_net $d]
    if {$net eq "" || $net eq "NULL"} {return [ot_leaf $d input]}
    set it [$net pin_iterator]
    set result {}
    while {[$it has_next]} {
        set q [$it next]
        if {![$q is_pwr_gnd] && ![$q is_hierarchical] && [sta::pin_property $q direction] eq "input"} {
            lappend result $q
        }
    }
    $it finish
    return $result
}
set bitfile [open $qc_bits w]
puts $bitfile [join {group dst_pin src_pin check slack_ps leaf} "\t"]
set qc_begin [clock milliseconds]
set qc_checks 0
array set qc_cache {}
foreach g $OT_SEAMS {
    lassign $g gname bits
    foreach mm {max min} {
        set n($mm) 0
        set nneg($mm) 0
        set total($mm) 0
        set worst($mm) ""
        set win($mm) {}
    }
    foreach pair $bits {
        lassign $pair d s
        set leafs [qc_inputs $d]
        foreach mm {max min} {
            set best ""
            set selected ""
            foreach q $leafs {
                if {![info exists qc_cache($q,$mm)]} {
                    set qc_cache($q,$mm) [sta::pin_property $q slack_$mm]
                    incr qc_checks
                }
                set val $qc_cache($q,$mm)
                if {$val eq "" || [string match *INF* $val]} {continue}
                if {$best eq "" || $val<$best} {
                    set best $val
                    set selected $q
                }
            }
            if {$best eq ""} {continue}
            puts $bitfile [join [list $gname $d $s $mm $best [sta::pin_property $selected full_name]] "\t"]
            incr n($mm)
            if {$best<0} {
                incr nneg($mm)
                set total($mm) [expr {$total($mm)+$best}]
            }
            if {$worst($mm) eq "" || $best<$worst($mm)} {
                set worst($mm) $best
                set win($mm) [list $d $s $selected]
            }
        }
    }
    foreach mm {max min} {
        if {!$n($mm)} {
            puts $fh "SEAM $gname $mm NO_PATH bits [llength $bits]"
            continue
        }
        lassign $win($mm) ep sp selected
        # Resolve capture cone from the winning leaf, and launch cone from
        # that same seam bit. Native pairwise skew is a separate analysis.
        set ca NA
        set la NA
        set cap [ot_ffarr [list $selected] out]
        set lau [ot_ffarr [ot_leaf $sp output] in]
        if {[llength $cap]} {lassign [lindex $cap 0] ep ca}
        if {[llength $lau]} {lassign [lindex $lau 0] sp la}
        puts $fh [format "SEAM %s %s paths %d worst %.3f neg %d tns %.3f launch %s capture %s from %s to %s bits %d" $gname $mm $n($mm) $worst($mm) $nneg($mm) $total($mm) $la $ca $sp $ep [llength $bits]]
    }
    flush $bitfile
    flush $fh
}
close $bitfile
puts "QC_DATA_READOUT_MS [expr {[clock milliseconds]-$qc_begin}] SLACK_LOOKUPS $qc_checks"
