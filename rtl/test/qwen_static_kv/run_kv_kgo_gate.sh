#!/bin/bash
# run_kv_kgo_gate.sh [TREE] OUT : no kgo from the die-bound layer programme without a start pulse; red control injects one start.
D=$(cd "$(dirname "$0")" && pwd); if [ $# -ge 2 ]; then T=$1; O=$2; else T=$(cd "$D/../../.." && pwd); O=${1:?OUTDIR}; fi; mkdir -p "$O"
F=$T/rtl/qwen_sys/static_kv_die_20261017/qkd_kv_ctl_nc32_face.sv
{ echo '`timescale 1ns/1ps'; sed -n '/^module qkd_static_kv_layer_programme_nc32/,/^endmodule/p' $F; } > $O/lprg.sv
F0=$F; F=$O/lprg.sv
M="$T/physical/asap7_memory_macros_v2/ctl_sram_1r1w_64x128_p192/ctl_sram_1r1w_64x128_p192.v $T/rtl/qwen_sys/mu_qwen_20261018/qkd_static_kv_layer_programme_s32.sv"; for f in $T/physical/asap7_memory_macros_v2/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2.v; do M="$M $f"; done
for c in "gate 0" "red 1"; do set -- $c
 ( iverilog -g2012 -s tb_kv_kgo_gate -Ptb_kv_kgo_gate.RED=$2 -o $O/$1.vvp $D/tb_kv_kgo_gate.sv $F $T/rtl/lib/ot_s32_cells.sv $M && vvp -n $O/$1.vvp ) > $O/$1.log 2>&1 & done; wait
grep -q KGO_GATE_PASS $O/gate.log && grep -q KGO_GATE_FAIL $O/red.log && grep -q "kgo without start: [1-9]" $O/red.log && echo KV_KGO_GATE_BENCH_PASS || { echo KV_KGO_GATE_BENCH_FAIL; exit 1; }
