source /work/fast_frame.tcl
set b [ord::get_db_block];set db [ord::get_db];set u [$b getDbUnitsPerMicron]
puts "CL19_BASE_DIRECT_RELOADED TT GRT [sta::worst_slack -max]"
source /work/grt_pg_replay.tcl
ot_grt_pg_replay_begin /work
global_route -allow_congestion -start_incremental
source /work/wave2_branch.tcl
source /work/r4_reset_contract.tcl
cl19_r4_resets
source /work/missing_guides.tcl
cl19_refresh_guides
global_route -allow_congestion -end_incremental
ot_grt_pg_replay_end
estimate_parasitics -global_routing
puts "CL19_R4_WAVE2 GRT TT setup [sta::worst_slack -max] tns [sta::total_negative_slack -max]"
source /work/tt_path_dump.tcl
ot_tt_path_dump /work/wave2.tsv 100
write_db /work/wave2.odb
write_guides /work/wave2.guide
