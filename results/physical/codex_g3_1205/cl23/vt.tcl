source /out/load.tcl
set b [ord::get_db_block]
set db [ord::get_db]
set map {}
foreach i [$b getInsts] {
    dict set map [string map {\\ ""} [$i getName]] $i
}
set u [$b getDbUnitsPerMicron]
# This launch bit is the final relay before the south-facing i_next macro pin.
# Move its existing single-fanout output chain into legal rows south of that pin.
set x 285.0
foreach n {{u_bound.u_y_xd_kvpc3_i_next_0_1.q[743]$_DFF_P_} wire282757 wire282756 wire282755 place216894 _248004_} {
    set i [dict get $map $n]
    $i setLocation [expr {int($u*$x)}] [expr {int($u*1002.0)}]
    $i setPlacementStatus PLACED
    set x [expr {$x + 0.5}]
}
for {set pass 0} {$pass < 4} {incr pass} {
    estimate_parasitics -placement
    puts "PASS $pass PRE [sta::worst_slack -max]"
    report_checks -path_delay max -group_path_count 12000 -endpoint_path_count 1 -unique_paths_to_endpoint -slack_max -30 -fields {slew cap fanout input_pins} -digits 3 > /out/viol.$pass.rpt
    set f [open /out/viol.$pass.rpt]; set want {}
    while {[gets $f line] >= 0} {
        if {[regexp {\s[\^v]\s+(\S+)/(\S+) \(([^ ]+_ASAP7_75t_[LR])\)$} $line -> nm pin cell]} {
            dict set want [string map {\\ ""} $nm] $cell
        }
    }
    close $f
    set changed 0
    dict for {nm cell} $want {
        if {![dict exists $map $nm]} continue
        set i [dict get $map $nm]
        set m [$i getMaster]
        if {[$m getName] ne $cell} continue
        set dst [$db findMaster [regsub {_[LR]$} $cell _SL]]
        if {$dst eq "NULL"} continue
        if {![llength [get_lib_cells -quiet */[$dst getName]]]} continue
        if {[$dst getWidth] != [$m getWidth] || [$dst getHeight] != [$m getHeight]} continue
        if {[$i swapMaster $dst]} {incr changed}
    }
    puts "PASS $pass REBOUND $changed of [dict size $want]"
    if {$changed == 0} break
}
detailed_placement -max_displacement {1150 1521}
check_placement
estimate_parasitics -placement
puts "LEGAL WNS [sta::worst_slack -max]"
report_checks -path_delay max -group_path_count 10000 -unique_paths_to_endpoint -slack_max -42 -format end > /out/end.rpt
write_db /out/legal.odb
