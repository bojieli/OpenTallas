source /out/load.tcl
set b [ord::get_db_block]; set db [ord::get_db]
set map {}; set u [$b getDbUnitsPerMicron]
foreach i [$b getInsts] {dict set map [string map {\\ ""} [$i getName]] $i}
proc src {net} {
    foreach p [$net getITerms] {if {[[$p getMTerm] getIoType] eq "OUTPUT"} {return $p}}
    return NULL
}
proc root {net} {
    set inv 0
    while {1} {
        set d [src $net]; if {$d eq "NULL"} break
        set prev [$d getInst]; set m [[$prev getMaster] getName]
        if {![regexp {^(INV|BUF)x} $m -> type]} break
        if {$type eq "INV"} {set inv [expr {!$inv}]}
        set net [[$prev findITerm A] getNet]
    }
    return [list $net $inv]
}
set f [open /out/cuts.tsv]; set touched {}
while {[gets $f line]>=0} {
    lassign [split $line "\t"] name gate pin
    set ff [dict get $map $name]; set gi [dict get $map $gate]; set p [$gi findITerm $pin]
    set ref [root [[$ff findITerm D] getNet]]
    lassign [root [$p getNet]] origin phase
    if {$origin ne [[$ff findITerm QN] getNet]} continue
    lassign [$gi getLocation] x y
    set winner NULL; set best 1e20
    foreach i [$b getInsts] {
        if {![string match g3_rep_* [$i getName]] || [$i getMaster] ne [$ff getMaster]} continue
        if {[[$i findITerm CLK] getNet] ne [[$ff findITerm CLK] getNet]} continue
        if {[root [[$i findITerm D] getNet]] ne $ref} continue
        lassign [$i getLocation] px py
        set d [expr {double(abs($px-$x)+abs($py-$y))/$u}]
        puts "CANDIDATE [$i getName] for $gate/$pin distance $d"
        if {$d<$best} {set winner $i; set best $d}
    }
    if {$winner eq "NULL"} continue
    set net [[$winner findITerm QN] getNet]
    if {$phase} {
        set ni [odb::dbInst_create $b [$db findMaster INVx5_ASAP7_75t_SL] g3_second_align_[dict size $touched]]
        set no [odb::dbNet_create $b [$ni getName]_y]
        [$ni findITerm A] connect $net; [$ni findITerm Y] connect $no
        $ni setLocation $x $y; $ni setPlacementStatus PLACED
        dict set touched [$ni getId] 1
        set net $no
    }
    puts "CONNECTED [$winner getName] to $gate/$pin polarity $phase distance $best"
    $p connect $net
}
close $f
set frozen {}
foreach i [$b getInsts] {
    if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $touched [$i getId]]} {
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
