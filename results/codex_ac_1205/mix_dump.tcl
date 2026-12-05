foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/$::env(DB).odb
read_sdc /work/constraint.sdc
if {$::env(C) eq "ff"} {source /work/vclk_ff.sdc}
set_clock_uncertainty 60 -setup [all_clocks]
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set f [open /work/physically_routed.txt w]
foreach net [[ord::get_db_block] getNets] {
 if {[$net getWire] ne "NULL" && ![$net isSpecial] && [$net getSigType] ni {POWER GROUND}} {puts $f [$net getName]}
}
close $f
estimate_parasitics -global_routing -spef_file /work/guide_estimate.spef
