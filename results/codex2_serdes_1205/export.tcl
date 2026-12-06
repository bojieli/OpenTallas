source /tools/die_plan/timing_libs.tcl
ot_lib_load TT /out/export.libs.json /work/config.mk
read_db /out/5_2_route.odb
source /work/fill.tcl
source /work/pg_connect.tcl
ot_pg_connect_all codex2_serdes
ot_pg_require_bound codex2_serdes
write_db /out/6_final.odb
source /OpenROAD-flow-scripts/flow/scripts/deleteRoutingObstructions.tcl
deleteRoutingObstructions
write_def /out/6_final.def
set ::env(REPORTS_DIR) /out
source /OpenROAD-flow-scripts/flow/scripts/util.tcl
write_verilog /out/6_final.v -remove_cells [find_physical_only_masters]
define_process_corner -ext_model_index 0 X
extract_parasitics -ext_model_file /OpenROAD-flow-scripts/flow/platforms/asap7/rcx_patterns.rules
write_spef /out/6_final.spef
puts SERDES_EXPORT_DONE
