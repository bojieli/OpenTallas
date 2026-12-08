#!/bin/bash
# KV-HG-STAGES 12-08: A/B of the hg endpoint boundary stages (rtl/test/qwen_kv_die/tb_qkd_astk_strip_hgstg.sv).
# usage: astk_hgstg_bench.sh OUTDIR [J]   PASS: all zero, each stage group alone, the plan values (qi 6 / so 5 / ri 3 / xa 8,6,4,1).
# must FAIL: calendar not shifted, EX stages without EX_ADD, e-row data staged without controls, score data without valid.
set -u
R=$(cd "$(dirname "$0")/../.." && pwd); OUT=${1:-/tmp/astk_hgstg}; J=${2:-4}; mkdir -p "$OUT"; rm -f "$OUT"/*.res
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
[ -x "$V" ] || V=$(command -v verilator)
M=$R/physical/qkd_astk_strip/macros
SRC="$R/rtl/test/qwen_kv_die/tb_qkd_astk_strip_hgstg.sv $R/rtl/test/qwen_kv_die/qkd_astk_strip_st_hgstg.sv
 $R/rtl/qwen_sys/split_20261014/qkd_astk_strip_st.sv $R/physical/die_plan/qwen_kvsys/hgrr2_1203/leaves/qkd_astk_ep_s_e.sv
 $R/rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_head_e.sv
 $R/rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv $R/rtl/qwen_sys/kv_die_20261009/qkd_astk_leaves.sv
 $R/rtl/qwen_sys/split_20261014/qkd_astk_phys.sv $R/rtl/hdc/ot_hdc_delay.sv $R/rtl/hdc/ot_hdc_fp32_add_lat.sv $R/rtl/hdc/ot_hdc_fp32_add_lat_nr.sv
 $R/rtl/hdc/nearhbm/ot_qwen_nearhbm_sfu_p.sv $R/rtl/hdc/ot_hdc_sfu.sv $R/rtl/hdc/ot_hdc_prefix.sv $R/rtl/hdc/ot_hdc_fastfp.sv
 $R/rtl/hdc/ot_hdc_fp32_mul_lat.sv $M/ot_sram_1r1w_256x128_m1_r2c2/ot_sram_1r1w_256x128_m1_r2c2.v
 $M/ot_sram_1r1w_64x128_m1_r2c2/ot_sram_1r1w_64x128_m1_r2c2.v"
# the 64 identical EX units are one hierarchical block (compiled once per build)
printf '`verilator_config\nhier_block -module "qkd_astk_ex_s"\n' > "$OUT/hier.vlt"
one() {  # tag expect(PASS|FAIL) gparams...
  local tag=$1 exp=$2; shift 2
  "$V" --binary --hierarchical -j 8 -MAKEFLAGS OPT_FAST=-O1 -MAKEFLAGS OPT_SLOW=-O0 --timing -Wno-fatal -Wno-lint -Wno-style --top-module tb_qkd_astk_strip_hgstg -DKVD_HEADS=1 "$@" \
    -Mdir "$OUT/$tag" -o Vtb "$OUT/hier.vlt" $SRC > "$OUT/$tag.build.log" 2>&1 || { echo "BUILD_FAIL $tag" | tee "$OUT/$tag.res"; return; }
  "$OUT/$tag/Vtb" > "$OUT/$tag.log" 2>&1
  local got; got=$(grep -m1 -E '^(PASS|FAIL)' "$OUT/$tag.log" || echo "NORESULT")
  if [ "$exp" = PASS ]; then case "$got" in PASS*) echo "PASS   $tag $got";; *) echo "FAIL   $tag $got";; esac
  else case "$got" in FAIL*) echo "CAUGHT $tag $got";; *) echo "MISSED $tag $got";; esac; fi | tee "$OUT/$tag.res"
  rm -rf "$OUT/$tag"
}
job() { while [ "$(jobs -rp | wc -l)" -ge "$J" ]; do wait -n; done; one "$@" & }
job zero PASS -GNQ=0 -GNS=0 -GNR=0 -GNX0=0 -GNX1=0 -GNX2=0 -GNX3=0
job q6 PASS -GNQ=6 -GNS=0 -GNR=0 -GNX0=0 -GNX1=0 -GNX2=0 -GNX3=0
job s5 PASS -GNQ=0 -GNS=5 -GNR=0 -GNX0=0 -GNX1=0 -GNX2=0 -GNX3=0
job r3 PASS -GNQ=0 -GNS=0 -GNR=3 -GNX0=0 -GNX1=0 -GNX2=0 -GNX3=0
job x8641 PASS -GNQ=0 -GNS=0 -GNR=0 -GNX0=8 -GNX1=6 -GNX2=4 -GNX3=1
job all PASS
job nocal FAIL -GNOCAL=1
job noexadd FAIL -GMUT=1
job rmut FAIL -GMUT=2
job smut FAIL -GMUT=3
wait
NP=$(cat "$OUT"/*.res | grep -c '^PASS'); NC=$(cat "$OUT"/*.res | grep -c '^CAUGHT'); NF=$(cat "$OUT"/*.res | grep -vc '^PASS\|^CAUGHT')
echo "SUMMARY pass $NP mutants_caught $NC fail $NF"
[ "$NF" = 0 ]
