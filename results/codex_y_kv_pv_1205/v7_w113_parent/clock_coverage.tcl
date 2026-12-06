source $::env(SCRIPTS_DIR)/util.tcl
source_env_var_if_exists PLATFORM_TCL
source $::env(SCRIPTS_DIR)/read_liberty.tcl
set base /work/run/results/asap7/dp_kv3_pv_v7/base
read_db $base/1_synth.odb
read_sdc $base/1_synth.sdc
puts "CODEX_Y_COVERAGE_BEGIN"
check_setup -verbose
puts "CODEX_Y_COVERAGE_END"
if {[llength [get_ports -quiet clk_c14]]} {
 set srcs {}
 foreach p [get_property [get_clocks clk] sources] {lappend srcs [get_full_name $p]}
 if {[lsearch -exact $srcs clk_c14]<0} {error "missing clk_c14 in propagated clock source ports"}
 puts "CODEX_Y dedicated source clk_c14 verified on clk"
}
