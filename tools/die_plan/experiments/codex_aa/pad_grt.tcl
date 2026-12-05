source /out/libs.tcl
read_db /src/5_1_grt.odb
read_sdc /work/constraint.sdc
global_route -start_incremental
set ::env(OT_PRD_HOLD_PLAN) /out/hold_plan.tsv
set ::env(RESULTS_DIR) /out
set ::env(OT_HOLD_SLOT_RADIUS_UM) 30.0
source /helpers/hold_eco_internal_insert.tcl
check_placement -verbose
global_route -end_incremental -allow_congestion
write_guides /out/route.guide
write_db /out/5_1_grt.odb
