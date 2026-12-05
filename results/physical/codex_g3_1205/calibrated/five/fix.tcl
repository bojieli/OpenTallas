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
        set ni [odb::dbInst_create $b [$db findMaster INVx5_ASAP7_75t_SL] g3_align_[dict size $touched]]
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

dict for {id v} $touched {dict set edited $id 1}
set port [$b findBTerm {i_kvpc_Q_N_o_next[296]}]
set buf [$b findInst input12270]
if {[[$buf findITerm A] getNet] ne [$port getNet]} {error "physical landing mismatch"}
set bb [$port getBBox]
set px [expr {([$bb xMin]+[$bb xMax])/2}]; set py [expr {([$bb yMin]+[$bb yMax])/2}]
lassign [$buf getLocation] ox oy
set dst [$db findMaster BUFx12f_ASAP7_75t_SL]
if {![$buf swapMaster $dst]} {error "input buffer resize failed"}
$buf setPlacementStatus PLACED
$buf setLocation [expr {int(.55*$px+.45*$ox)}] [expr {int(.55*$py+.45*$oy)}]
dict set edited [$buf getId] 1
puts "LANDING $ox $oy towards $px $py"
# Rebalance the two single-load buffer pairs on the PC0 macro leg.
foreach {aa bb cc} {wire247417 g3_seg_54_0 g3_seg_54_1 wire243858 g3_seg_53_0 g3_seg_53_1} {
    set prev [$b findInst $aa]; set mid [$b findInst $bb]; set far [$b findInst $cc]
    set a [$mid findITerm A]; set y [$mid findITerm Y]; set fa [$far findITerm A]
    if {[$fa getNet] ne [$y getNet] || [$a getNet] ne [[$prev findITerm Y] getNet]} {error "macro path unexpected"}
    $fa connect [$a getNet]
}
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
