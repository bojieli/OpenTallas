source /out/load.tcl
set b [ord::get_db_block]; set db [ord::get_db]
set root [$b findInst {u_bound.u_prg_kvpc3_f_11/q$_DFF_P_}]
set inv [$b findInst {u_bound.u_prg_kvpc3_f_11/_3_}]
set src [[$root findITerm QN] getNet]
set sink [$inv findITerm A]
if {$src ne [$sink getNet]} {error "expected direct inverted reset net"}
puts "RELOAD_SEED [sta::worst_slack -max]"
set last $src
set u [$b getDbUnitsPerMicron]
foreach {name x y} {g3_rst_a 503 1144 g3_rst_b 167 1160} {
    set inst [odb::dbInst_create $b [$db findMaster BUFx16f_ASAP7_75t_SL] $name]
    set out [odb::dbNet_create $b ${name}_y]
    $inst setLocation [expr {int($u*$x)}] [expr {int($u*$y)}]
    $inst setPlacementStatus PLACED
    [$inst findITerm A] connect $last
    [$inst findITerm Y] connect $out
    set last $out
}
$sink connect $last
set dst [$db findMaster INVx5_ASAP7_75t_SL]; if {$dst ne "NULL"} {$inv swapMaster $dst}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
check_placement
estimate_parasitics -placement
puts "LEGAL WNS [sta::worst_slack -max]"
report_checks -path_delay max -group_path_count 10000 -unique_paths_to_endpoint -slack_max -35 -fields {slew cap fanout input_pins} -digits 3 > /out/fail.rpt
write_db /out/legal.odb
