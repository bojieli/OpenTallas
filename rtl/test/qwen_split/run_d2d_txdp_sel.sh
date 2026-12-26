#!/usr/bin/env bash
# TXDP-SEL: the selectable link delay against the constant shift register, both link ends (QC sf7, KV sfm), several words,
# and four planted faults (+MUT=1..4) that must be caught.  Usage: run_d2d_txdp_sel.sh [workdir].  Exit 0 = all as expected.
set -u
R=$(cd "$(dirname "$0")/../../.." && pwd); W=${1:-$(mktemp -d)}; mkdir -p "$W"; D=$R/rtl/qwen_sys/d2d_static_20261015
M=$R/physical/asap7_memory_macros_v2/d2d_sram_1r1w_64x137_m1_r2c2_p192/d2d_sram_1r1w_64x137_m1_r2c2_p192.v; [ -f "$M" ] || { echo "SRAM model missing"; exit 2; }
S="$R/rtl/test/qwen_split/tb_d2d_txdp_sel.sv $D/ot_d2d_txdp_sel.sv $D/ot_qwen_d2d_safe7.sv $D/ot_qwen_d2d_sfm.sv $D/ot_qwen_d2d_safe5.sv
 $D/ot_qwen_d2d_services.sv $D/ot_qwen_d2d_static.sv $R/rtl/qwen_sys/split_20261014/ot_qwen_crc_parallel.sv $R/rtl/lib/ot_rst_pipe.sv $M"
bad=0
for c in "QC 15011213 1" "QC 01200120 0" "QC 20010120 0" "KV 15011213 1" "KV 03b2b9be 1" "KV ff01ff02 0"; do set -- $c
  iverilog -g2012 -DOT_TXDP_SEL $([ $1 = KV ] && echo -DKV) "-DWORD=32'h$2" -s tb_d2d_txdp_sel -o "$W/tb_$1_$2" $S 2>"$W/build_$1_$2.log" || { echo "BUILD FAIL $1 $2"; exit 2; }
  for m in 0 $([ $3 = 1 ] && echo 1 2 3 4); do
    o=$(vvp "$W/tb_$1_$2" +MUT=$m); p=$(grep -cE "^RESULT (PASS|CAUGHT)" <<<"$o")
    [ "$p" = 1 ] && r=ok || r=BAD; [ $m != 0 ] && [ $r = ok ] && r="ok (caught)"
    [ "$r" = BAD ] && bad=1; echo "$1 $2 MUT=$m $r"; done; done
[ $bad = 0 ] && echo "RUN PASS" || echo "RUN FAIL"; exit $bad
