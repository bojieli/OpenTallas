# CODEX-R 12-05 (serdes capture-skew ECO "arm4"), packaged verbatim by SERDES-ECO 12-06; see run.py.
set f [open /out/libs.tcl r]
eval [read $f]
close $f
read_db /out/placed.odb
set_routing_layers -signal M2-M8 -clock M2-M8
set_global_routing_layer_adjustment M2-M8 0.25
set blk [ord::get_db_block]
set f [open /out/ripped.txt r]
set names [split [string trim [read $f]] "\n"]
close $f
foreach name $names {
  set n [$blk findNet $name]
  if {$n eq "NULL" || [$n getWire] ne "NULL"} {error "wrong candidate net: $name"}
  foreach g [$n getGuides] {odb::dbGuide_destroy $g}
  grt::add_net_to_route $n
}
puts "CODEX_R_SELECTED_NETS [llength $names]"
source /work/pg_track_truth.tcl
source /work/pg_pair_cap.tcl
ot_pgtt_add
ot_pgcap_add
pin_access
global_route -congestion_iterations 30 -congestion_report_file /out/grt_congestion.rpt -verbose
ot_pgtt_remove
write_db /out/native_guides.odb
puts "CODEX_R_GRT_DONE"
