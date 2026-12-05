source /out/load.tcl
set b [ord::get_db_block]
set db [ord::get_db]
set u [$b getDbUnitsPerMicron]
set map {}
foreach i [$b getInsts] {dict set map [string map {\\ ""} [$i getName]] $i}
proc driver {net} {
    foreach p [$net getITerms] {if {[[$p getMTerm] getIoType] eq "OUTPUT"} {return $p}}
    return NULL
}
set f [open /out/cuts.tsv]
set cache {}; set added {}; set n 0
while {[gets $f line] >= 0} {
    lassign [split $line "\t"] launch gate term
    set ff [dict get $map $launch]
    set gi [dict get $map $gate]
    set pin [$gi findITerm $term]
    set nout [[$ff findITerm QN] getNet]
    set cur [$pin getNet]; set inv 0
    while {$cur ne $nout} {
        set d [driver $cur]
        if {$d eq "NULL"} break
        set prev [$d getInst]
        set master [[$prev getMaster] getName]
        if {![regexp {^(BUF|INV)x} $master -> kind]} break
        if {$kind eq "INV"} {set inv [expr {!$inv}]}
        set cur [[$prev findITerm A] getNet]
    }
    if {$cur ne $nout} {error "non-buffer logic ahead of cut: $launch $gate $term"}
    lassign [$gi getLocation] x y
    lassign [$ff getLocation] fx fy
    set key [list $launch [expr {int($x/(90.*$u))}] [expr {int($y/(90.*$u))}] $inv]
    if {![dict exists $cache $key]} {
        set inst [odb::dbInst_create $b [$ff getMaster] g3_rep_$n]
        foreach op [$ff getITerms] {
            if {[[$op getMTerm] getIoType] eq "INPUT"} {
                set net [$op getNet]
                if {$net ne "NULL"} {[$inst findITerm [[$op getMTerm] getName]] connect $net}
            }
        }
        # Put the new copy towards the receiving logic. The original remains for all other consumers.
        set sx [expr {int(.23*$fx+.77*$x)}]; set sy [expr {int(.23*$fy+.77*$y)}]
        $inst setLocation $sx $sy; $inst setPlacementStatus PLACED
        dict set added [$inst getId] 1
        set net [odb::dbNet_create $b g3_rep_q_$n]
        [$inst findITerm QN] connect $net
        if {$inv} {
            set ni [odb::dbInst_create $b [$db findMaster INVx5_ASAP7_75t_SL] g3_rep_inv_$n]
            $ni setLocation $sx $sy; $ni setPlacementStatus PLACED
            [$ni findITerm A] connect $net
            set net [odb::dbNet_create $b g3_rep_y_$n]
            [$ni findITerm Y] connect $net
            dict set added [$ni getId] 1
        }
        dict set cache $key $net
        incr n
    }
    $pin connect [dict get $cache $key]
}
close $f
puts "REPLICATED $n groups"
set frozen {}
foreach i [$b getInsts] {
    if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $added [$i getId]]} {
        $i setPlacementStatus FIRM
        lappend frozen $i
    }
}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach i $frozen {$i setPlacementStatus PLACED}
check_placement
estimate_parasitics -placement
puts "LEGAL WNS [sta::worst_slack -max]"
report_checks -path_delay max -group_path_count 12000 -unique_paths_to_endpoint -slack_max -38 -fields {slew cap fanout input_pins} -digits 3 > /out/fail.rpt
write_db /out/legal.odb
