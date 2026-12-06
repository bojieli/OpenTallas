# Rebuild OpenSTA state on the exact balanced clock tree, then run the
# remaining native hooks. Keep the replay independent of the failed result.
source $::env(SCRIPTS_DIR)/load.tcl
erase_non_stage_variables cts
source /work/routecut.tcl
load_design 4_1_before_tap_balance.odb 4_1_before_tap_balance.sdc
set_dont_use $::env(DONT_USE_CELLS)
set_placement_padding -global \
    -left $::env(CELL_PAD_IN_SITES_DETAIL_PLACEMENT) \
    -right $::env(CELL_PAD_IN_SITES_DETAIL_PLACEMENT)
set_propagated_clock [all_clocks]
estimate_parasitics -placement
source /work/cts_post_after_subtree.tcl
check_placement -verbose
orfs_write_db $::env(RESULTS_DIR)/4_1_replayed_cts.odb
orfs_write_sdc $::env(RESULTS_DIR)/4_1_replayed_cts.sdc
puts SVCRT_REPLAYED_CTS_COMPLETE
