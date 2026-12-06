set qc_ref [open $ref_file w]
set bench [clock milliseconds]
foreach g $OT_SEAMS {
    lassign $g group bits
    foreach b $bits {
        lassign $b d s
        set lv [ot_leaf $d input]
        set lo [ot_leaf $s output]
        set unused_cap [ot_ffarr $lv out]
        set unused_lau [ot_ffarr $lo in]
        foreach mm {max min} {
            set best ""
            set leaf ""
            foreach q $lv {
                set x [get_property $q slack_$mm]
                if {$x eq "" || [string match *INF* $x]} {continue}
                if {$best eq "" || $x<$best} {set best $x;set leaf [get_full_name $q]}
            }
            if {$best ne ""} {puts $qc_ref [join [list $group $d $s $mm $best $leaf] "\t"]}
        }
    }
}
close $qc_ref
puts "QC_NATIVE_READOUT_MS [expr {[clock milliseconds]-$bench}]"
