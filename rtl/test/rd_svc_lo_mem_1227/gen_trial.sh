#!/usr/bin/env bash
# gen_trial.sh REPO OUT top : kit (src, sdc, config.mk) for synth -> global route of one trial top, asap7, 833 ps, same die for both.
set -eu
R=$1; O=$2; T=$3; W=$O/$T; mkdir -p $W/src $W/run
M=$R/physical/asap7_memory_macros_v2/ot_sram_1r1w_32x128_m1_r0c0; N=ot_sram_1r1w_32x128_m1_r0c0
cp $M/$N.lef $M/${N}_tt.lib $M/${N}_bb.v $W/src/
cp $R/rtl/common/ot_rd_link.sv $R/rtl/dsrom_sys/s81_dv/svc_rs/{dsdv_svc_wqt.sv,dsdv_svc_mem_ar.sv} $R/rtl/test/rd_svc_lo_mem_1227/wq_trial_tops.sv $W/src/
cat > $W/constraint.sdc <<E
set clk_period 833
create_clock -name clk -period \$clk_period [get_ports clk]
set_input_delay 100 -clock clk [all_inputs -no_clocks]
set_output_delay 100 -clock clk [all_outputs]
E
FILES="/work/src/ot_rd_link.sv /work/src/dsdv_svc_wqt.sv /work/src/wq_trial_tops.sv /work/src/${N}_bb.v"
[ $T = rd_wq_base ] && FILES="$FILES /work/src/dsdv_svc_mem_ar.sv"
cat > $W/config.mk <<E
export PLATFORM = asap7
export DESIGN_NAME = $T
export VERILOG_FILES = $FILES
export VERILOG_DEFINES = -DOT_RD_SLICE
export SDC_FILE = /work/constraint.sdc
export ADDITIONAL_LEFS = /work/src/$N.lef
export ADDITIONAL_LIBS = /work/src/${N}_tt.lib
export CORNER = BC
export DIE_AREA = 0 0 300 250
export CORE_AREA = 2 2 298 248
export PLACE_DENSITY = 0.30
export MACRO_PLACE_HALO = 3 3
export MIN_ROUTING_LAYER = M2
export MAX_ROUTING_LAYER = M9
export SKIP_CTS_REPAIR_TIMING = 1
E
