#!/bin/bash
# hub_C boot values: complete KV boot through the real host loader, dispatcher and configuration leaf.  boot_ext.sh OUT
export CCACHE_DISABLE=1                 # ccache mixed up builds that differ only in -G values
set -u; r=$(cd "$(dirname "$0")/../../.." && pwd); o=$(realpath -m "$1"); D=$r/rtl/qwen_sys/static_kv_die_20261017; X=$r/rtl/qwen_sys/kv_hubboot_20261225
V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; [ -x "$V" ] || V=verilator
M=$r/physical/asap7_memory_macros/ot_sram_1rw_256x64_m4_r2c2/ot_sram_1rw_256x64_m4_r2c2.v
run(){ w=$1; c=$2; m=$3; d=$o/$c.$m; mkdir -p "$d"
 "$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -j 2 --top-module tb_hub_boot_ext -GCASE=$c -GMUT=$m -I"$X" --Mdir "$d" -o sim "$r/rtl/test/kv_hubboot_1225/tb_hub_boot_ext.sv" "$X/qkd_kv_hub_boot_ext.sv" \
  "$r/rtl/qwen_sys/host_20261013/qkd_host_program_loader_target.sv" "$D"/qkd_kv_ctl_c32_{boot,dcfg,misc}.sv "$D/qkd_kv_ctl_nc32_face.sv" "$r/rtl/lib/ot_s32_cells.sv" "$r/rtl/lib/ot_rst_relay_bounded32.sv" $M > "$d/b.log" 2>&1 || { echo "WRONG build case=$c mut=$m"; return; }
 l=$("$d/sim" 2>&1 | grep RESULT)
 case "$l" in *"B(setup=1 fault=0 ok=1 bad=0"*"face=0 core=0 cfg=0 wrong_fields=0 changed_after_ok=0"*) g=same;; *"B(setup=0 fault=1 ok=0 bad=1"*) g=stop;; *) g=other;; esac
 [ $g = $w ] && echo "ok want=$w $l" || echo "WRONG want=$w $l"; }
# "same" for 5 4: with the range check off the value 64 is taken as it is
{ for x in "same 0 0" "stop 1 0" "stop 2 0" "stop 3 0" "same 4 0" "stop 5 0" "stop 6 0" "stop 7 0" "stop 8 0" "stop 9 0" "stop 10 0" "other 0 1" "other 6 2" "other 8 3" "same 5 4" "stop 0 5" "other 0 6" "stop 12 0" "other 12 7" "stop 13 0" "same 13 8" "stop 14 0" "stop 15 0" "other 14 3"; do run $x & [ $(jobs -r | wc -l) -lt 6 ] || wait -n; done; wait; } | tee "$o.txt"
[ "$(grep -c ^ok "$o.txt")" = 24 ] && echo "HUB_BOOT_EXT PASS" || { echo "HUB_BOOT_EXT FAIL"; exit 1; }
