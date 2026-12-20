# A repeater can belong to the router by name even when its two neighbours
# and its legalizer seed are together far outside the router fence. Returning
# it to the fence forces both wires back across the block. Keep its existing
# placement seed and let detailed placement legalize it with its neighbours.
proc ot_release_router_bridges {} {
    set block [ord::get_db_block]
    set group [$block findGroup ot_region_xg_ring_router_grp]
    if {$group eq "NULL" || [$group getRegion] eq "NULL"} {
        error "OT_DPL_RELEASE_ROUTER_BRIDGES requires the XG ring router region"
    }
    set boxes [[$group getRegion] getBoundaries]
    if {[llength $boxes] != 1} {error "expected one XG router rectangle"}
    set rect [lindex $boxes 0]
    set margin [expr {50 * [$block getDbUnitsPerMicron]}]
    set release {}
    foreach cell [$group getInsts] {
        set master [$cell getMaster]
        if {[$cell isFixed] || ![$cell isPlaced] || [$master isBlock]} continue
        if {![regexp {^(INV|BUF)x} [$master getName]]} continue
        lassign [$cell getLocation] x y
        set distance [expr {max(0, [$rect xMin]-$x, $x-[$rect xMax]) +
                            max(0, [$rect yMin]-$y, $y-[$rect yMax])}]
        if {$distance < $margin} continue
        set directions {}
        set peers {}
        foreach pin [$cell getITerms] {
            if {[$pin getSigType] in {POWER GROUND}} continue
            if {[$pin getSigType] ne "SIGNAL"} {set directions {}; break}
            set net [$pin getNet]
            if {$net eq "NULL" || [$net getSigType] ne "SIGNAL" ||
                [$net getITermCount] != 2 || [llength [$net getBTerms]]} {
                set directions {}
                break
            }
            foreach other [$net getITerms] {
                set peer [$other getInst]
                if {[$peer getId] == [$cell getId] || [$peer getGroup] ne "NULL" ||
                    ![$peer isPlaced] || [[$peer getMaster] isBlock]} continue
                set direction [$pin getIoType]
                if {[$other getIoType] ne ($direction eq "INPUT" ? "OUTPUT" : "INPUT")} continue
                lassign [$peer getLocation] px py
                if {2 * (abs($px-$x) + abs($py-$y)) > $distance} continue
                lappend directions $direction
                lappend peers [$peer getId]
            }
        }
        if {[lsort $directions] ne {INPUT OUTPUT} || [lindex $peers 0] == [lindex $peers 1]} continue
        lappend release $cell
    }
    # Decide against the original groups so iteration order cannot propagate releases.
    foreach cell $release {
        $group removeInst $cell
        if {[$cell getGroup] ne "NULL"} {error "failed to release [$cell getName]"}
        puts "OT_DPL_RELEASE_ROUTER_BRIDGES released [$cell getName]"
    }
    puts "OT_DPL_RELEASE_ROUTER_BRIDGES count [llength $release]"
}
ot_release_router_bridges
