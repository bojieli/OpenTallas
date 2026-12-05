source /out/load.tcl
set b [ord::get_db_block]
set f [open /out/cells]
set edited {}
while {[gets $f s]>=0} {
    set ff [$b findInst $s]
    set dp [$ff findITerm D]
    set qp [$ff findITerm QN]
    set dn [$dp getNet]
    set qn [$qp getNet]
    set walk $dn
    set chain {}
    for {set j 0} {$j<2} {incr j} {
        if {[llength [$walk getITerms]]!=2 || [llength [$walk getBTerms]]} break
        set src NULL
        foreach p [$walk getITerms] {if {[[$p getMTerm] getIoType] eq "OUTPUT"} {set src [$p getInst]}}
        if {$src eq "NULL" || ![string match g3_repwire_* [$src getName]]} break
        lappend chain $src
        set walk [[$src findITerm A] getNet]
    }
    if {![llength $chain]} continue
    set near [lindex $chain end]
    set far [lindex $chain 0]
    set loc [$ff getLocation]
    set ffloc [$near getLocation]
    foreach buf $chain {
        set old [$buf getLocation]
        $buf setLocation {*}$loc
        set loc $old
        dict set edited [$buf getId] 1
    }
    $ff setLocation {*}$ffloc
    dict set edited [$ff getId] 1
    $dp connect $walk
    $qp connect $dn
    [$near findITerm A] connect $dn
    [$far findITerm Y] connect $qn
    puts "ROTATED $s [llength $chain] positive repeaters"
}
close $f
set frozen {}
foreach i [$b getInsts] {
    if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $edited [$i getId]]} {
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
