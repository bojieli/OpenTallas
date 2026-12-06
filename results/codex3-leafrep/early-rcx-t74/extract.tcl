read_db /db/6_final.odb
set block [ord::get_db_block]
set dbu [$block getDbUnitsPerMicron]
set table [open /job/frozen_pins.tsv]
set total 0
while {[gets $table line] >= 0} {
    lassign $line port layer x y
    set term [$block findBTerm $port]
    if {$term eq "NULL" && [string match fclk_in_* $port]} {
        set term [$block findBTerm [format {%s[0]} $port]]
    }
    if {$term eq "NULL"} { error "Clock port is absent: $port" }
    set pins [$term getBPins]
    if {[llength $pins] != 1} { error "Expected one BPin for $port" }
    set boxes [[lindex $pins 0] getBoxes]
    if {[llength $boxes] != 1} { error "Expected one pin box for $port" }
    set box [lindex $boxes 0]
    set cx [expr {([$box xMin] + [$box xMax]) / (2.0 * $dbu)}]
    set cy [expr {([$box yMin] + [$box yMax]) / (2.0 * $dbu)}]
    set ly [[$box getTechLayer] getName]
    if {$ly ne $layer || abs($x - $cx) > 0.001 || abs($y - $cy) > 0.001} {
        error "Clock pin shifted: $port expected $layer $x $y, actual $ly $cx $cy"
    }
    incr total
}
close $table
if {$total != 137} { error "Expected 137 physically audited clock pins, got $total" }
puts "RCX_ODB_CLOCK_SITES_MATCH $total"
source /OpenROAD-flow-scripts/flow/scripts/deleteRoutingObstructions.tcl
deleteRoutingObstructions
define_process_corner -ext_model_index 0 X
extract_parasitics -ext_model_file $::env(RCX_RULES)
write_spef /db/6_final.spef
