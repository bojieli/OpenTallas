source /out/load.tcl
set b [ord::get_db_block]
set db [ord::get_db]
set master [$db findMaster BUFx16f_ASAP7_75t_SL]
set map {}
foreach i [$b getInsts] {dict set map [string map {\\ ""} [$i getName]] $i}
set u [$b getDbUnitsPerMicron]
proc center {pin} {
    set bb [$pin getBBox]
    return [list [expr {([$bb xMin]+[$bb xMax])/2}] [expr {([$bb yMin]+[$bb yMax])/2}]]
}
proc drv {net} {
    set found {}
    foreach p [$net getITerms] {if {[[$p getMTerm] getIoType] eq "OUTPUT"} {lappend found $p}}
    foreach p [$net getBTerms] {if {[$p getIoType] eq "INPUT"} {lappend found $p}}
    if {[llength $found] == 1} {return [lindex $found 0]}
    return NULL
}
set f [open /out/edges.tsv]
set added {}
set n 0
set nb 0
while {[gets $f line] >= 0} {
    lassign [split $line "\t"] name delay
    set slash [string last / $name]
    set nm [string map {\\ ""} [string range $name 0 $slash-1]]
    if {![dict exists $map $nm]} continue
    set pin [[dict get $map $nm] findITerm [string range $name $slash+1 end]]
    if {$pin eq "NULL" || [[$pin getMTerm] getIoType] ne "INPUT"} continue
    set net [$pin getNet]
    if {$net eq "NULL" || [$net getSigType] ne "SIGNAL"} continue
    set src [drv $net]
    if {$src eq "NULL"} continue
    lassign [center $src] x0 y0
    lassign [center $pin] x1 y1
    set dist [expr {double(abs($x1-$x0)+abs($y1-$y0))/$u}]
    if {$dist<75} continue
    set last $net
    set count [expr {int(ceil($dist/105.0))}]
    for {set j 0} {$j < $count} {incr j} {
        set fpos [expr {($j+0.12)/$count}]
        set name g3_repwire_${n}_${j}
        set ni [odb::dbInst_create $b $master $name]
        set no [odb::dbNet_create $b ${name}_y]
        $ni setLocation [expr {int($x0+$fpos*($x1-$x0))}] [expr {int($y0+$fpos*($y1-$y0))}]
        $ni setPlacementStatus PLACED
        dict set added [$ni getId] 1
        [$ni findITerm A] connect $last
        [$ni findITerm Y] connect $no
        set last $no
    }
    $pin connect $last
    incr n
    incr nb $count
}
close $f
puts "SPLIT_ARCS $n CELLS $nb"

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
