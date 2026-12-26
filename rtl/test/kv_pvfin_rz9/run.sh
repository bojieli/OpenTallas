#!/bin/bash
# run.sh OUT : pvfin pair with nine registers per half (iverilog)
r=$(cd "$(dirname "$0")/../../.." && pwd); o=$1; mkdir -p $o; Q=$r/rtl/qwen_sys/split_20261014; g=0
iverilog -g2012 -s tb_pvfin_rz9 -o $o/t.vvp $r/rtl/test/kv_pvfin_rz9/tb_pvfin_rz9.sv $Q/qkd_pv_fin_s2x8_rz9.sv $Q/qkd_pv_fin_s8_pin_physical_model.sv $Q/qkd_pv_fin_s8.sv $Q/qkd_pv_fin_s.sv $r/rtl/hdc/ot_hdc_fastfp.sv $r/rtl/hdc/ot_hdc_fp32_add_lat.sv $r/rtl/hdc/ot_hdc_fp32_mul_lat.sv $r/rtl/hdc/ot_hdc_prefix.sv > $o/build.log 2>&1 || { grep -m5 -i error $o/build.log; exit 1; }
for a in "EQUAL 9 1" "EQUAL 9 2" "EQUAL 9 3" "DIFFERENT 8 1" "DIFFERENT 10 1"; do set -- $a; l=$(vvp $o/t.vvp +n=$2 +seed=$3 | grep ^PVFIN_RZ9); [ "$(echo $l | cut -d' ' -f2)" = $1 ] && { g=$((g+1)); echo "ok $l"; } || echo "WRONG want $1 | $l"; done
[ $g = 5 ] && echo "PVFIN_RZ9 ALL PASS 5/5" || { echo "PVFIN_RZ9 ALL FAIL $g/5"; exit 1; }
