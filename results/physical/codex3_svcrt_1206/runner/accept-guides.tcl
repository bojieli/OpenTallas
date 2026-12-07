proc guide_identity {guide} {
    set box [$guide getBox]
    return [list [$guide getLayer] [$guide getViaLayer] \
        [$box xMin] [$box yMin] [$box xMax] [$box yMax] \
        [$guide isJumper] [$guide isConnectedToTerm]]
}

read_db /probe/prepared_grt.odb
set block [ord::get_db_block]
set guided_nets 0
set total_guides 0
set accepted_guides 0
foreach net [$block getNets] {
    set original [$net getGuides]
    if {![llength $original]} { continue }
    incr guided_nets
    incr total_guides [llength $original]
    set rebuilt {}
    # dbGuide_create prepends to its net. Reverse traversal preserves the order.
    foreach guide [lreverse $original] {
        if {![$guide isCongested]} {
            error "expected the original global congestion flag on every source guide"
        }
        set identity [guide_identity $guide]
        lassign $identity layer via_layer x0 y0 x1 y1 jumper connected
        set replacement [odb::dbGuide_create $net $layer $via_layer [$guide getBox] 0]
        if {$jumper} { $replacement setIsJumper 1 }
        if {$connected} { $replacement setIsConnectedToTerm 1 }
        if {[guide_identity $replacement] ne $identity || [$replacement isCongested]} {
            error "guide geometry or pin metadata differs from source"
        }
        lappend rebuilt $replacement
        incr accepted_guides
    }
    foreach guide $original { odb::dbGuide_destroy $guide }
    if {[$net getGuides] ne [lreverse $rebuilt]} {
        error "guide order changed for net [$net getName]"
    }
    if {$guided_nets % 50000 == 0} {
        puts "SVCRT_M9_ACCEPT_PROGRESS guided=$guided_nets checked=$accepted_guides"
    }
}
if {$guided_nets != 395276 || $total_guides != 5400480 || $accepted_guides != $total_guides} {
    error "guide reconciliation incomplete"
}
write_db /probe/accepted_grt.odb
puts "SVCRT_M9_ACCEPTED guided_nets=$guided_nets guides=$total_guides advisory_global_overflow=617"
