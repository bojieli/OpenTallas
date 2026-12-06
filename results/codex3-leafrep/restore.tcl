read_db /seed/5_2_route.odb
set block [ord::get_db_block]
set dbu [$block getDbUnitsPerMicron]
set changed {}
set stream [open /runlane/restore.tsv]
while {[gets $stream line] >= 0} {
    lassign $line name layer px py old_x old_y
    set term [$block findBTerm $name]
    if {$term eq "NULL"} { error "Missing clock port $name" }
    set pins [$term getBPins]
    if {[llength $pins] != 1} { error "Expected one physical pin on $name" }
    set pin [lindex $pins 0]
    set boxes [$pin getBoxes]
    if {[llength $boxes] != 1} { error "Expected one shape on $name" }
    set box [lindex $boxes 0]
    set pin_layer [$box getTechLayer]
    if {[$pin_layer getName] ne $layer} { error "Unexpected layer on $name" }
    set coords [list [$box xMin] [$box yMin] [$box xMax] [$box yMax]]
    lassign $coords x0 y0 x1 y1
    set old_x [expr {round($old_x * $dbu)}]
    set old_y [expr {round($old_y * $dbu)}]
    if {abs(($x0 + $x1)/2.0 - $old_x) > 40 || abs(($y0 + $y1)/2.0 - $old_y) > 40} {
        error "Seed site mismatch on $name: $coords, expected centre $old_x $old_y"
    }
    set dx [expr {round($px * $dbu) - ($x0 + $x1)/2}]
    set dy [expr {round($py * $dbu) - ($y0 + $y1)/2}]
    set net [$term getNet]
    if {$net eq "NULL" || [$net getSigType] ne "CLOCK"} {
        error "Unexpected net for $name"
    }
    set ns [$net getName]
    if {$ns in $changed} { error "Multiple moved terms on $ns" }
    puts "CLOCK_SITE_RESTORE $name $ns $layer $coords shift_dbu $dx $dy"
    set status [$pin getPlacementStatus]
    odb::dbBPin_destroy $pin
    set replacement [odb::dbBPin_create $term]
    odb::dbBox_create $replacement $pin_layer [expr {$x0+$dx}] [expr {$y0+$dy}] [expr {$x1+$dx}] [expr {$y1+$dy}]
    $replacement setPlacementStatus $status
    set wire [$net getWire]
    if {$wire eq "NULL"} { error "Seed has no wire for $name" }
    odb::dbWire_destroy $wire
    lappend changed $ns
}
close $stream
if {[llength $changed] != 7} { error "Expected seven clock entry nets" }
set_routing_layers -signal M2-M8 -clock M4-M8
set_nets_to_route $changed
global_route -allow_congestion -verbose
foreach name $changed {
    if {![llength [[$block findNet $name] getGuides]]} { error "No clock route guides for $name" }
}
write_guides /out/route.guide
write_db /out/5_1_grt.odb
