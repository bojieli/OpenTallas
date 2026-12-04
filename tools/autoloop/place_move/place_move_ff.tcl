# FF hold of an ODB in the kit frame (BC libs, propagated clocks, FF vclk, placement RC).  env ODB, OT_VCLK_FF.  prints PM_FF <tag> hold wns / tns / n<0
set s [open /work/tt_setup_repair.tcl]; set txt [read $s]; close $s
set a [string first "proc ot_bc_libs" $txt]; set b [string first "proc ot_cts_multiscene_on" $txt]
eval [string range $txt $a [expr {$b-1}]]
foreach f [ot_bc_libs] { read_liberty $f }
read_db $::env(ODB)
read_sdc /work/constraint.sdc
set_propagated_clock [get_clocks clk]
source /work/vclk_corner.tcl
ot_vclk_bind ff
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
estimate_parasitics -placement
set n [llength [find_timing_paths -path_delay min -slack_max 0 -group_path_count 500000 -endpoint_path_count 1 -unique_paths_to_endpoint]]
puts [format "PM_FF %s hold wns %.2f tns %.2f below_0 %d" $::env(PM_TAG) [sta::worst_slack -min] [sta::total_negative_slack -min] $n]
