#!/bin/bash
# KV-HGRR2 lint: verilator -Wall warnings of each merged leaf against its main original (locations dropped); PASS = no new warning
set -u
R=$(cd "$(dirname "$0")/../../../../.." && pwd); H=$R/physical/die_plan/qwen_kvsys/hgrr2_1203; OUT=${1:-/tmp/hgrr2_lint}; mkdir -p $OUT
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
M=physical/qkd_astk_strip/macros
SRC="rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv rtl/hdc/ot_hdc_delay.sv rtl/hdc/ot_hdc_fp32_add_lat.sv rtl/hdc/ot_hdc_fp32_add_lat_nr.sv rtl/hdc/ot_hdc_prefix.sv rtl/hdc/ot_hdc_fastfp.sv rtl/hdc/ot_hdc_fp32_mul_lat.sv $M/ot_sram_1r1w_256x128_m1_r2c2/ot_sram_1r1w_256x128_m1_r2c2.v $M/ot_sram_1r1w_64x128_m1_r2c2/ot_sram_1r1w_64x128_m1_r2c2.v"
fail=0
one() {  # tag top file srcs...
  local f=$3 t=$1 top=$2; shift 3
  (cd $R; $V --lint-only -Wall --top-module $top $f "$@" 2>&1) | grep -E "^%(Warning|Error)" | sed -E "s/^(%[A-Za-z]+-?[A-Z0-9_]*): [^ ]+ /\1 /" | grep -v -e DECLFILENAME -e "due to" | sort -u > $OUT/$t.lint
}
lintpair() {  # name top orig new srcs...
  local n=$1 top=$2 o=$3 v=$4; shift 4
  one ${n}_orig $top $o "$@"; one ${n}_new $top $v "$@"
  local new; new=$(comm -13 $OUT/${n}_orig.lint $OUT/${n}_new.lint | wc -l)
  if [ $new = 0 ]; then echo "LINT $n no new warnings ($(wc -l < $OUT/${n}_orig.lint) orig / $(wc -l < $OUT/${n}_new.lint) merged)"; else echo "LINTNEW $n $new"; comm -13 $OUT/${n}_orig.lint $OUT/${n}_new.lint; fail=1; fi
}
lintpair ep qkd_astk_ep_s_e rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv $H/leaves/qkd_astk_ep_s_e.sv $SRC
lintpair owner qkd_astk_er_owner_st rtl/qwen_sys/split_20261014/qkd_astk_er_owner_st.sv $H/leaves/qkd_astk_er_owner_st.sv
lintpair owner_head qkd_astk_er_owner_st_head rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_er_owner_st_head.sv $H/leaves/qkd_astk_er_owner_st_head.sv
[ $fail = 0 ] && echo "LINT PASS" || echo "LINT FAIL"; exit $fail
