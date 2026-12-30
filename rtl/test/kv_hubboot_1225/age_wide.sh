#!/bin/bash
# age_wide.sh OUT : FIRST_INPUT_AGE / D_RL bit 8 from the boot image words to their users in hub_C, with the wide
# qkd_kvs_ctl packing (qkd_kvs_ctl_nc32_w.sv).  Red control in the same run: the parent of the 16 / 109 bit source.
set -eu
R=$(cd "$(dirname "$0")/../../.." && pwd); mkdir -p "$1"; O=$(cd "$1" && pwd); cd "$R"
Q=rtl/qwen_sys; V=${VERILATOR:-verilator}
python3 -I rtl/test/kv_hubboot_1225/age_wide_tb.py $Q/static_kv_die_20261017/qkd_kvs_ctl_nc32_w.sv "$O/tb.sv"
"$V" --binary -j 8 --top-module tb -Wno-fatal -I$Q/kv_hubboot_20261225 --Mdir "$O/obj" "$O/tb.sv" \
  $Q/split_20261014/qkd_native_attention_record.sv rtl/lib/ot_pin_land.sv rtl/lib/ot_rst_relay_bounded32.sv \
  rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbfl.sv $Q/kv_hubboot_20261225/qkd_kv_hub_glue.sv \
  $Q/kv_hubboot_20261225/qkd_kvs_attn_r18.sv $Q/kv_bootage_20261019/qkd_kvs_attn_r17.sv \
  $Q/static_kv_die_20261017/qkd_kv_ctl_c32_dcfg_wide.sv $Q/static_kv_die_20261017/qkd_kv_ctl_c32_dcfg.sv \
  $Q/static_kv_die_20261017/qkd_kv_ctl_c32_misc.sv > "$O/build.log" 2>&1 || { grep '%Error' "$O/build.log" | head; exit 1; }
"$O/obj/Vtb" | tee "$O/run.log"
grep -qx PASS "$O/run.log"
