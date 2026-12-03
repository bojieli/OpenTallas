# KEEP=0|1 WRAP=<wrapper.sv> OUT=<name> ROOT=<repo> yosys -c syn.tcl   (run in a scratch directory)
yosys -import
set R $::env(ROOT)
set H [file join $R physical/die_plan/qwen_kvsys/hgrelay_1203/eq]
foreach f {rtl/mem/ot_sram_1r1w_64x128_m1_r2c2_bb.v rtl/mem/ot_sram_1r1w_256x128_m1_r2c2_bb.v} {
  read_verilog -sv -lib [file join $::env(BB) [file tail $f]]
}
foreach f {rtl/qwen_sys/split_20261014/qkd_astk_er_owner_st.sv rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv
           rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv} { read_verilog -sv -DSYNTHESIS [file join $R $f] }
foreach f {ot_hdc_prefix.sv ot_hdc_fp32_add_lat_nr.sv ot_hdc_fastfp.sv ot_hdc_delay.sv} { read_verilog -sv -DSYNTHESIS [file join $::env(BB) $f] }
read_verilog -sv $::env(WRAP)
hierarchy -check -top hgstrap
yosys setattr -mod -unset keep_hierarchy "*"
yosys setattr -unset keep_hierarchy "*/c:*"
if {$::env(KEEP) eq "1"} { set ::env(OT_KEEP_MODULES) qkd_astk_er_owner_st }
source [file join $R physical/common_flow/ot_keep_regs.tcl]
synth -top hgstrap -flatten
opt_clean -purge
write_rtlil $::env(OUT).il
write_verilog -noattr $::env(OUT).v
