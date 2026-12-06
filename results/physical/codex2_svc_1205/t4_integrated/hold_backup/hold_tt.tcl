set root /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
 foreach group {AO INVBUF OA SIMPLE SEQ} {
  if {$group in {INVBUF SEQ}} {set d /work/nomcap} else {set d $root}
  foreach l [glob $d/asap7sc7p5t_${group}_${vt}_TT*.lib*] {read_liberty $l}
 }
}
foreach l [glob /work/macros/*_tt.lib] {read_liberty $l}
read_db $::env(ECO_DB)
read_sdc $::env(ECO_SDC)
source /work/setRC_rcx.tcl
set blk [ord::get_db_block]
set db [ord::get_db]
set libs [$db getLibs]
source /work/tt_path_dump.tcl


check_placement -verbose
puts SO_HOLD_TT_LEGAL
foreach {tag tbl} {native /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl kit /work/setRC_rcx.tcl cal /work/rc_wire_cal.tcl} {
 source $tbl; estimate_parasitics -placement
 puts "SO_HOLD_TT $tag [sta::worst_slack -max] [sta::total_negative_slack -max]"
}
