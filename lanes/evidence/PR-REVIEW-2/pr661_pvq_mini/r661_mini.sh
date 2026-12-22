#!/bin/bash
set -e
D=/srv/opentallas-scratch2/claude/PR-REVIEW-2; cd $D/tm661
VL=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; M=physical/asap7_memory_macros_v2
$VL --binary --top-module tb_pvq_mini -Mdir $D/mini/obj -j 8 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN -MAKEFLAGS OBJCACHE= -CFLAGS -O1 \
  rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_ar.sv $M/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v $M/ot_sram_1r1w_160x256_m1_r0c0/ot_sram_1r1w_160x256_m1_r0c0.v \
  $D/tb_pvq_mini.sv > $D/mini/build.log 2>&1 || { tail -30 $D/mini/build.log; exit 1; }
for m in 0 1; do for s in 1 2 3; do $D/mini/obj/Vtb_pvq_mini +seed=$s +mode=$m > $D/mini/run_m${m}_s$s.log 2>&1 & done; done; wait
cat $D/mini/run_m*_s*.log | grep PVQMINI
