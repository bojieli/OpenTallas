source /out/load.tcl
set b [ord::get_db_block]; set db [ord::get_db]
set map {}
foreach i [$b getInsts] {dict set map [string map {\\ ""} [$i getName]] $i}
set want {}
set f [open /out/pre.rpt]
while {[gets $f line] >= 0} {
    if {![regexp {^\s*([0-9]+)\s+([0-9.]+)\s+([0-9.]+)\s+([0-9.]+)\s+[0-9.]+\s+[\^v]\s+(\S+)/(\S+) \((\S+)\)} $line -> fan cap slew delay nm pin cell]} continue
    if {$cap<5 && $slew<55 && $delay<65} continue
    set nm [string map {\\ ""} $nm]
    if {[dict exists $map $nm]} {dict set want $nm $cell}
}
close $f
set edited {}
dict for {nm cell} $want {
    if {![regexp {^([A-Za-z0-9]+)x([0-9]+)f?_ASAP7_75t_(SL|L|R)$} $cell -> func strength oldvt]} continue
    set v SL
    if {[string match DFF* $func]} {set v $oldvt}
    set i [dict get $map $nm]
    foreach size {8 6 5 4 3 2 1} {
        if {$size<$strength || ($size==$strength && $v eq $oldvt)} break
        set name ${func}x${size}_ASAP7_75t_${v}
        set m [$db findMaster $name]
        if {$m eq "NULL" || ![llength [get_lib_cells -quiet */$name]]} continue
        if {[$i getPlacementStatus] ne "PLACED" && [$m getWidth] != [[$i getMaster] getWidth]} continue
        if {[$i swapMaster $m]} {dict set edited [$i getId] 1}
        break
    }
}
puts "UPGRADED [dict size $edited] DRIVERS"
set frozen {}
foreach i [$b getInsts] {
    if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $edited [$i getId]]} {
        $i setPlacementStatus FIRM
        lappend frozen $i
    }
}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach i $frozen {$i setPlacementStatus PLACED}
check_placement
estimate_parasitics -placement
puts "LEGAL WNS [sta::worst_slack -max]"
report_checks -path_delay max -group_path_count 12000 -unique_paths_to_endpoint -slack_max -38 -fields {slew cap fanout input_pins} -digits 3 > /out/fail.rpt
write_db /out/legal.odb
