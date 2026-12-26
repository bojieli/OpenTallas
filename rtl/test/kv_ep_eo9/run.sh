#!/bin/bash
# run.sh OUT : offset above 255 in the attention endpoint (tb_ep_eo9.sv), Verilator
export CCACHE_DISABLE=1 OBJCACHE=; unset MAKEFLAGS; set -u; r=$(cd "$(dirname "$0")/../../.." && pwd); o=$(realpath -m "$1"); mkdir -p "$o"; Q=$r/rtl/qwen_sys; M=$r/physical/asap7_memory_macros
V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; [ -x "$V" ] || V=verilator; g=0
S="$r/rtl/test/kv_ep_eo9/tb_ep_eo9.sv $Q/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv $Q/kv_plan_leaves_1023/qkd_astk_ep_s_head_e.sv $Q/split_20261014/qkd_astk_static_leaves.sv $Q/kv_die_20261009/qkd_astk_leaves.sv $Q/split_20261014/qkd_astk_phys.sv $r/rtl/hdc/ot_hdc_prefix.sv $r/rtl/hdc/ot_hdc_fastfp.sv ${MEMV:-}"
t(){ w=$1; n=$2; shift 2; "$V" --binary --timing -j 6 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN --x-initial unique -DKVD_HEADS=1 "$@" -y "$r/rtl/hdc" -y "$r/rtl/hdc/nearhbm" -I"$r/rtl/hdc" --top-module tb_ep_eo9 -Mdir "$o/$n" -o sim $S > "$o/$n.log" 2>&1 || { echo "WRONG build $n: $(grep -m1 '%Error' "$o/$n.log")"; return; }
 for s in 1 2 3; do l=$("$o/$n/sim" +seed=$s | grep '^EP_EO9'); [ "$(echo "$l" | awk '{print $2}')" = "$w" ] && { g=$((g+1)); echo "ok $l"; } || echo "WRONG want $w | $l"; done; }
t EQUAL big; t DIFFERENT off1 -GEB=43 -GRB=0; t DIFFERENT wrap -GD=0
[ $g = 9 ] && echo "EP_EO9 ALL PASS 9/9" || { echo "EP_EO9 ALL FAIL $g/9"; exit 1; }
