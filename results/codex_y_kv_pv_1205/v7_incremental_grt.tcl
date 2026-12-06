source $::env(SCRIPTS_DIR)/util.tcl
source_env_var_if_exists PLATFORM_TCL
source $::env(SCRIPTS_DIR)/read_liberty.tcl
set base /work/run/results/asap7/dp_kv3_pv_v7/base
set out /out/run/results/asap7/dp_kv3_pv_v7/base
read_db $base/5_1_grt.odb
read_sdc $base/5_1_grt.sdc
if {![grt::have_routes]} {error "Reference checkpoint lacks saved global guides"}
source /work/grt_layers.tcl
source /work/grt_pg_replay.tcl
ot_grt_pg_replay_begin /work
global_route -allow_congestion -start_incremental
set fh [open /out/ring_sites.tsv]
gets $fh
set blk [ord::get_db_block]
set moved 0
while {[gets $fh line]>=0} {
  lassign [split $line "\t"] name x y nx width
  set cell [$blk findInst $name]
  if {$cell eq "NULL" || [$cell getLocation] ne [list $x $y] || [$cell getPlacementStatus] ne "FIRM"} {error "ECO site drift: $name"}
  $cell setPlacementStatus PLACED
  $cell setLocation $nx $y
  $cell setPlacementStatus FIRM
  incr moved
}
close $fh
check_placement -verbose
puts "CODEX_Y incremental placed $moved ring cells"
global_route -end_incremental -allow_congestion -verbose
ot_grt_pg_replay_end
if {![grt::have_routes]} {error "Incremental update lost routes"}
estimate_parasitics -global_routing
write_guides $out/route.guide
write_db $out/5_1_grt.odb
puts "CODEX_Y incremental routes saved"
