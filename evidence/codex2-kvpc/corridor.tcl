read_db /seed/4_cts.odb
source /scripts/geometry_procs.tcl
set b [ord::get_db_block]
set fd [open /seed/moves.tsv]; set lines [split [string trim [read $fd]] \n]; close $fd
set moved {}
foreach line $lines {
    lassign [split $line \t] name pin master ox oy tx ty
    set i [$b findInst $name]
    if {$i eq "NULL" || [[$i getMaster] getName] ne $master || [$i getPlacementStatus] ne "PLACED"} {error "unexpected bus repeater $name"}
    set p [$i findITerm $pin]
    lassign [center $p] x y
    if {abs($x-$ox)>2000 || abs($y-$oy)>2000} {error "stale placement for $name"}
    lassign [$i getLocation] ix iy
    $i setLocation [expr {$ix+$tx-$x}] [expr {$iy+$ty-$y}]
    dict set moved [$i getId] 1
}
set fixed {}
foreach i [$b getInsts] {
    if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $moved [$i getId]]} {
        $i setPlacementStatus FIRM; lappend fixed $i
    }
}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach i $fixed {$i setPlacementStatus PLACED}
check_placement
puts "CORRIDOR moved [dict size $moved] existing bus repeaters"
write_db /out/split.odb
