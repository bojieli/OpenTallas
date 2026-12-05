source /out/load.tcl
set b [ord::get_db_block]; set db [ord::get_db]
set i [$b findInst _219374_]
if {[[$i getMaster] getName] ne "INVx1_ASAP7_75t_SL"} {error "bad source"}
if {![$i swapMaster [$db findMaster INVx8_ASAP7_75t_SL]]} {error "resize failed"}
$i setPlacementStatus PLACED
set added [dict create [$i getId] 1]
set frozen {}
foreach i [$b getInsts] {
    if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $added [$i getId]]} {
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
