source /work/fast_frame.tcl
source /work/guide_geometry.tcl
set w [sta::worst_slack -max]
puts "CL19_WAVE2_RELOADED GRT TT setup $w"
source /work/holdbudget.tcl
set budget [cl19_hold_budget /work/hold_budget.tsv]
source /work/grt_pg_replay.tcl
ot_grt_pg_replay_begin /work
global_route -allow_congestion -start_incremental
cl19_hold_apply $budget
global_route -allow_congestion -end_incremental
ot_grt_pg_replay_end
estimate_parasitics -global_routing
puts "CL19_WAVE3 GRT TT setup [sta::worst_slack -max] tns [sta::total_negative_slack -max]"
source /work/tt_path_dump.tcl
ot_tt_path_dump /work/wave3.tsv 100
write_db /work/wave3.odb
write_guides /work/wave3.guide
