source /arm/clk_freeze.tcl
read_db $::env(ODB_INPUT)
set block [ord::get_db_block]
set fixed [dict create]
foreach net [$block getNets] {
    if {[$net getSigType] in {POWER GROUND}} { continue }
    if {[ot_clk_wire_types $net] eq {64}} {
        dict set fixed [$net getName] $net
    }
}
if {[dict size $fixed] != 286976} {
    error "Expected 286976 fixed wires, found [dict size $fixed]"
}
set stream [open $::env(WIRE_STREAM) w]
foreach name [lsort -ascii [dict keys $fixed]] {
    set wire [[dict get $fixed $name] getWire]
    set raw {}
    for {set index 0} {$index < [$wire length]} {incr index} {
        lappend raw [$wire getOpcode $index] [$wire getData $index]
    }
    puts $stream [list $name $raw]
}
close $stream
puts "FIXED_WIRE_STREAM_COMPLETE [dict size $fixed]"
