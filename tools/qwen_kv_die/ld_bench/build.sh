#!/bin/bash
# KV-R5F-BENCH: build the group + 4 PC bench (Verilator 5.050); usage: build.sh OUTDIR
set -eu
W=/srv/opentallas-scratch2/claude/KV-R5F-BENCH; R=/srv/opentallas-scratch2/claude/KV-BOOT-R5F/root
V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator
OUT=${1:-$W/build}; mkdir -p $OUT; cd $W
python3 closure.py $R x $W/tb_kv_r5f_ld.sv $W/tiles_nc32.sv > $OUT/files.txt
$V --binary -j 8 --timing -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-WIDTH --top-module tb_kv_r5f_ld \
  -Mdir $OUT/obj -o Vtb $(cat $OUT/files.txt) > $OUT/build.log 2>&1 && echo BUILD_OK || { echo BUILD_FAIL; tail -30 $OUT/build.log; exit 1; }
