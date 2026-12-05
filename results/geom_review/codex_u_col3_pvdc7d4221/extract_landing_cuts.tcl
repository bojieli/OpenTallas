read_db /input/parent.odb
set b [ord::get_db_block]
set input [open /grid/parent-native.tsv]
gets $input
while {[gets $input line] >= 0} {
    lassign [split $line \t] inst net rail x y
    set land($net,[expr {round($x*1000)}],[expr {round($y*1000)}]) [list $inst $rail]
}
close $input
set f [open /out/actual-cuts.tsv w]
puts $f "inst\tnet\trail\tx_um\ty_um"
set hit 0
set cuts 0
foreach nn {VDD VSS} {
    foreach sw [[$b findNet $nn] getSWires] {
        foreach s [$sw getWires] {
            if {![$s isVia]} continue
            set x [expr {([$s xMin]+[$s xMax])/2}]
            set y [expr {([$s yMin]+[$s yMax])/2}]
            if {![info exists land($nn,$x,$y)]} continue
            set v [$s getTechVia]
            if {$v eq "NULL"} {set v [$s getBlockVia]}
            if {[[$v getBottomLayer] getName] ne "M5" || [[$v getTopLayer] getName] ne "M6"} continue
            lassign $land($nn,$x,$y) inst rail
            lassign [$s getViaXY] ox oy
            incr hit
            foreach g [$v getBoxes] {
                if {[[$g getTechLayer] getName] ne "V5"} continue
                puts $f "$inst\t$nn\t$rail\t[expr {($ox+([$g xMin]+[$g xMax])/2.0)/1000}]\t[expr {($oy+([$g yMin]+[$g yMax])/2.0)/1000}]"
                incr cuts
            }
        }
    }
}
close $f
puts "matched $hit landing arrays and $cuts real V5 cuts"
if {$hit != [array size land] || $cuts < $hit} {error "incomplete via census"}
