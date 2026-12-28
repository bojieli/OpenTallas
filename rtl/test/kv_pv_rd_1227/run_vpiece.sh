#!/bin/bash
# run_vpiece.sh OUTDIR : vport piece link, delayed equivalence plus planted faults.  exit 0 = all as expected.
set -u
R=$(cd "$(dirname "$0")/../../.." && pwd); O=$1; mkdir -p "$O"
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; bad=0
one(){ name=$1; want=$2; def=$3; mut=$4; rr=$5; gap=$6
  "$VL" --binary --timing -Wno-fatal $def -GMUT=$mut -GR=$rr -GGAPMIN=$gap --top-module tb_vp --Mdir "$O/$name" -o sim \
    "$R/rtl/common/ot_rd_link.sv" "$R/rtl/qwen_sys/kv_pv_rd_20261227/ot_qwen_tp8_pv_vpiece_rd.sv" \
    "$R/rtl/test/kv_pv_rd_1227/tb_qwen_tp8_pv_vpiece_rd.sv" > "$O/$name.build.log" 2>&1 || { echo "$name BUILD FAIL"; bad=1; return; }
  l=$("$O/$name/sim" | grep '^VPIECE'); echo "$name: $l"; case "$l" in *" $want") ;; *) bad=1;; esac; }
one off       PASS ""             0 0 1
one on_r0     PASS -DOT_RD_SLICE  0 0 2
one on_r3     PASS -DOT_RD_SLICE  0 3 2
one mut_flip  FAIL -DOT_RD_SLICE  1 0 2
one mut_gate  FAIL -DOT_RD_SLICE  2 0 2
one mut_tag   FAIL -DOT_RD_SLICE  3 0 2
one too_close FAIL -DOT_RD_SLICE  0 0 1
echo "RD_VPIECE exit $bad"; exit $bad
