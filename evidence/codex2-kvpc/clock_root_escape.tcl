read_db /seed/4_cts.odb
source /scripts/geometry_procs.tcl
set b [ord::get_db_block]
set fd [open /seed/taps.txt];set targets [read $fd];close $fd
set movers {}
set before {}
foreach name $targets {
    set bt [$b findBTerm $name]
    set net [$bt getNet]
    if {[$net getNonDefaultRule] eq "NULL" || [llength [$net getITerms]]!=1} {continue}
    set sink [lindex [$net getITerms] 0]
    set i [$sink getInst]
    if {![$sink isInputSignal] || [$i getPlacementStatus] ne "PLACED" || ![string match BUFx* [[$i getMaster] getName]]} continue
    set box [lindex [[lindex [$bt getBPins] 0] getBoxes] 0]
    set tx [expr {([$box xMin]+[$box xMax])/2}];set ty [expr {([$box yMin]+[$box yMax])/2}]
    lassign [center $sink] x y
    lassign [$i getLocation] ix iy
    $i setLocation [expr {$ix+$tx-$x}] [expr {$iy+$ty-$y}]
    dict set movers [$i getId] 1
    lappend before [list $name $tx $ty $sink $x $y]
}
set fixed {}
foreach i [$b getInsts] {
    if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $movers [$i getId]]} {$i setPlacementStatus FIRM;lappend fixed $i}
}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach i $fixed {$i setPlacementStatus PLACED}
check_placement
set f [open /out/root_delta.tsv w]
foreach line $before {
    lassign $line name tx ty sink x y
    lassign [center $sink] nx ny
    puts $f [join [list $name $tx $ty $x $y $nx $ny] \t]
}
close $f
source /work/pg_connect.tcl
ot_pg_require_bound kvpc_root_escape
write_db /out/split.odb
