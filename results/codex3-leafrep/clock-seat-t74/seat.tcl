# Move the two measured out-of-seat tap buffer chains without changing their logic.
read_db /seed/5_2_route.odb
set block [ord::get_db_block]
set dbu [$block getDbUnitsPerMicron]
set fixed [dict create]
set moving [dict create]
set dirty [dict create]
foreach tap {clk_c8 clk_c17} {
    set term [$block findBTerm $tap]
    if {$term eq "NULL"} { error "missing tap $tap" }
    set pins [$term getBPins]
    if {[llength $pins] != 1} { error "expected one tap BPin for $tap" }
    set boxes [[lindex $pins 0] getBoxes]
    if {[llength $boxes] != 1} { error "expected one tap box for $tap" }
    set box [lindex $boxes 0]
    set x [expr {([$box xMin] + [$box xMax])/2}]
    set y [expr {([$box yMin] + [$box yMax])/2}]
    set names [list ${tap}_tb1_d0]
    for {set i 0} {$i < 8} {incr i} { lappend names ${tap}_tb0_d$i }
    set index 0
    foreach name $names {
        set inst [$block findInst $name]
        if {$inst eq "NULL" || [[$inst getMaster] getName] ne "BUFx4_ASAP7_75t_R"} {
            error "expected measured tap buffer $name"
        }
        foreach term [$inst getITerms] {
            set net [$term getNet]
            if {$net ne "NULL" && [$net getSigType] ni {POWER GROUND}} {
                dict set dirty [$net getName] $net
            }
        }
        dict set moving $name [list $inst [$inst getPlacementStatus] [$inst getLocation] $x $y $index]
        incr index
    }
}
if {[dict size $moving] != 18 || [dict size $dirty] != 20} {
    error "unexpected two-chain tap connectivity: [dict size $moving] buffer cells, [dict size $dirty] nets"
}
foreach inst [$block getInsts] {
    set name [$inst getName]
    if {[dict exists $moving $name]} { continue }
    set status [$inst getPlacementStatus]
    if {$status ni {PLACED FIRM}} { continue }
    dict set fixed $name [list $inst $status [$inst getLocation] [$inst getOrient]]
    $inst setPlacementStatus LOCKED
}
dict for {name row} $moving {
    lassign $row inst status old x y index
    $inst setPlacementStatus PLACED
    # A small cluster around the frozen landing leaves DPL to find legal sites.
    $inst setLocation [expr {$x + ($index % 3 - 1) * $dbu}] [expr {$y + ($index / 3 - 1) * $dbu}]
}
detailed_placement
check_placement -verbose
dict for {name row} $fixed {
    lassign $row inst status location orientation
    if {[$inst getLocation] ne $location || [$inst getOrient] ne $orientation} {
        error "nonclock placement changed: $name"
    }
    $inst setPlacementStatus $status
}
dict for {name row} $moving {
    lassign $row inst status old x y index
    lassign [$inst getLocation] new_x new_y
    set dist [expr {(abs($new_x-$x)+abs($new_y-$y))/double($dbu)}]
    if {$dist > 40} { puts "no nearby legal tap buffer site for $name: $dist um" }
    puts "TAP_CHAIN_SEAT $name $old -> [$inst getLocation] dist_um $dist"
    $inst setPlacementStatus $status
}
dict for {name net} $dirty {
    set wire [$net getWire]
    if {$wire eq "NULL"} { error "missing original detailed wire on $name" }
    odb::dbWire_destroy $wire
}
set_routing_layers -signal M2-M8 -clock M4-M8
set_nets_to_route [dict keys $dirty]
global_route -allow_congestion -verbose
dict for {name net} $dirty {
    if {![llength [$net getGuides]]} { error "missing route guides for $name" }
}
write_guides /out/route.guide
write_db /out/5_1_grt.odb
