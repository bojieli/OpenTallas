#!/bin/bash
# cells around the boot-loaded lane values of hub_C: hub_glue.sh OUT
export CCACHE_DISABLE=1
set -u; r=$(cd "$(dirname "$0")/../../.." && pwd); o=$(realpath -m "$1"); h=$r/rtl/qwen_sys/kv_hubboot_20261225
V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; [ -x "$V" ] || V=verilator
run(){ w=$1; shift; d=$o/$(echo "$*" | tr -dc A-Z0-9); mkdir -p "$d"
 "$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -j 2 --top-module tb_hub_glue "$@" --Mdir "$d" -o sim "$r/rtl/test/kv_hubboot_1225/tb_hub_glue.sv" "$h"/qkd_kv_{hub_glue,lane_ring}.sv > "$d/b.log" 2>&1 || { echo "WRONG build $*"; return; }
 l=$("$d/sim" | grep '^HUB_GLUE'); [ "$(echo "$l" | cut -d' ' -f2)" = "$w" ] && echo "ok want=$w $l" || echo "WRONG want=$w $l"; }
{ run PASS -GML=0 & run PASS -GEN=0 & run FAIL -GML=1 & run FAIL -GML=2 & run FAIL -GML=3 & run FAIL -GMF=1 & wait; } | tee "$o.txt"
[ "$(grep -c ^ok "$o.txt")" = 6 ] && echo "HUB_GLUE ALL PASS 6/6" || { echo "HUB_GLUE ALL FAIL"; exit 1; }
