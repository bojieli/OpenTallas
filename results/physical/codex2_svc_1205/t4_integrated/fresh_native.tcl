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
puts FRESH_PLACEMENT_LEGAL
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
estimate_parasitics -placement
puts "FRESH_NATIVE_TT [sta::worst_slack -max] [sta::total_negative_slack -max]"
report_checks -path_delay max -group_path_count 8 -sort_by_slack -fields {cap slew fanout input_pin} -digits 3 > /out/3_detailed_place.rpt
puts "FRESH_DONE"
