read_db /work/seed.odb
set b [ord::get_db_block]
set names {clk clk_c3 clk_c4 clk_t1 clk_t2}
set pin_insts {}
foreach name $names {
 set net [$b findNet $name]
 foreach it [$net getITerms] {dict set pin_insts [[$it getInst] getId] 1}
}
foreach i [$b getInsts] {if {![dict exists $pin_insts [$i getId]]} {odb::dbInst_destroy $i}}
foreach t [$b getBTerms] {if {[$t getName] ni $names} {odb::dbBTerm_destroy $t}}
foreach n [$b getNets] {if {[$n getName] ni $names} {odb::dbNet_destroy $n}}
puts "AC_PORT_FIXTURE old_wires=5 nets=[llength [$b getNets]] insts=[llength [$b getInsts]] bterms=[llength [$b getBTerms]]"
if {$::env(AC_ARM) eq "landed"} {source /work/clock_port_landing.tcl}
if {$::env(AC_ARM) eq "reroute"} {
 foreach name $names {set wire [[$b findNet $name] getWire]; if {$wire ne "NULL"} {odb::dbWire_destroy $wire}}
}
set_routing_layers -signal M2-M7 -clock M4-M7
detailed_route -droute_end_iter 5 -output_drc /work/$::env(AC_ARM).rpt -verbose 1
puts "AC_PORT_FIXTURE completion routed=[design_is_routed]"
write_db /work/$::env(AC_ARM)-complete.odb
