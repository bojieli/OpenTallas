read_db /seed/5_1_grt.odb
set keep {}
set f [open /runlane/restore.tsv]
while {[gets $f line] >= 0} {
    lassign $line name
    lappend keep $name
}
close $f
set block [ord::get_db_block]
set removed 0
set keep_count 0
foreach net [$block getNets] {
    set name [$net getName]
    set guides [$net getGuides]
    if {$name in $keep} {
        if {![llength $guides] || [$net getWire] ne "NULL"} { error "Expected guided, unrouted net: $name" }
        incr keep_count
    } else {
        # The existing wires remain as DRT's starting routing. Untouched
        # pre-existing open nets retain their guides for the native router.
        if {[$net getWire] eq "NULL"} continue
        foreach guide $guides {
            odb::dbGuide_destroy $guide
            incr removed
        }
    }
}
if {$keep_count != 7 || !$removed} { error "Could not isolate the seven clock route guides" }
puts "FOCUSED_GUIDES retained_clock_nets=$keep_count removed_guides_from_routed_nets=$removed"
write_guides /out/route.guide
write_db /out/5_1_grt.odb
