set libdir /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach g {AO INVBUF OA SEQ SIMPLE} { read_liberty [lindex [glob $libdir/asap7sc7p5t_${g}_RVT_TT_nldm*] 0] }
read_liberty /work/macros/kv_cland_w1560_ew_0433f_tt.lib
read_db [lindex [glob /work/run/results/asap7/*/base/$::env(STAGE).odb] 0]
read_sdc /out/$::env(PERIOD).sdc
source /work/setRC_rcx.tcl
set_propagated_clock [get_clocks {clk fclk_t fclk_e}]
estimate_parasitics -placement
puts "TREE_SETUP $::env(PERIOD) [worst_slack -max]"
report_checks -path_delay max -group_path_count 1 -format full_clock_expanded -digits 3
