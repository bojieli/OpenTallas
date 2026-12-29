#!/bin/bash
# Bench of rtl/qwen_split/qfd_emb_int8_fp32.sv. Usage: run_emb_conv.sh OUTDIR   (needs verilator and numpy; about 4 minutes)
# Passes only if the plain runs show no difference and every control shows what it must.
set -eu; O=$1; H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); mkdir -p "$O"; cd "$O"
V=$R/rtl/qwen_split/qfd_emb_int8_fp32.sv
M=$R/physical/asap7_memory_macros_v2/ot_sram_1r1w_64x32_m1_r0c0_g32/ot_sram_1r1w_64x32_m1_r0c0_g32.v
N=$(python3 "$H/emb_conv_vectors.py"); bad=0
build(){ n=$1; top=$2; shift 2; verilator --binary --timing -j 4 -Wno-fatal -Wno-lint --top-module "$top" --Mdir "o_$n" -o s "$@" > "b_$n.log" 2>&1; }
want(){ # NAME PATTERN command...: the RESULT line must match the pattern
  n=$1; p=$2; shift 2; l=$("$@" | grep -E "^(RESULT|DEC)" || true)
  if echo "$l" | grep -qE "$p"; then echo "ok   $n: $l"; else echo "FAIL $n: $l"; bad=1; fi; }
T="$H/tb_qfd_emb_int8_fp32.sv $V $M -GCASES=$N"
build dec tb_dec "$H/tb_qfd_emb_dec_p.sv" "$V" "$R/rtl/hdc/ot_hdc_qwen_int8_embed_decode.sv" "$M"
want "converter, all 2^24 inputs" "n=16777216 bad=0$" ./o_dec/s
build a tb $T; want "rows, LAT 2 GAP 12" "diffs=0 fault=0 fp=[1-9]" ./o_a/s
build b tb $T -GLAT=5 -GGAP=0; want "rows, LAT 5 GAP 0" "diffs=0 fault=0 fp=[1-9]" ./o_b/s
want "control: wrong scale" "diffs=[1-9]" ./o_a/s +k=scale
want "control: swapped words" "diffs=[1-9].* fault=0" ./o_a/s +k=swap      # values wrong, no fault: known limit
for k in drop swapbeat ropeearly attn; do want "control: $k" "diffs=[1-9].* fault=1" ./o_a/s +k=$k; done
want "control: second row while busy" "fault=1" ./o_a/s +k=row2
for m in 1 2 3; do build m$m tb $T -GMUT=$m; want "wrong version $m" "diffs=[1-9]" ./o_m$m/s; done
build m4 tb $T -GMUT=4; want "wrong version 4" "diffs=[1-9].* fault=0" ./o_m4/s +k=attn
[ $bad = 0 ] && echo EMB_CONV_PASS || { echo EMB_CONV_FAIL; exit 1; }
