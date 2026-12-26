#!/bin/bash
# boot-driven control tile against the compiled one: controller_boot.sh OUT
set -u; r=$(cd "$(dirname "$0")/../../.." && pwd); o=$(realpath -m "$1"); n=$r/rtl/hdc/nearhbm; bad=0
V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; [ -x "$V" ] || V=verilator
run(){ w=$1; shift; t=$(echo "$*" | tr -c 'A-Za-z0-9=\n' '_'); d=$o/$t; mkdir -p "$d"; g=(); for x in "$@"; do g+=("-G$x"); done
 "$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -j 2 --top-module tb_controller_boot "${g[@]}" --Mdir "$d" -o sim "$r/rtl/test/kv_pvalign_join/tb_controller_boot.sv" "$n"/ot_qwen_tp8_pv_wide_ctl_tbf{w,l}.sv \
  "$n/ot_qwen_tp8_pv_wide_pair.sv" "$r/rtl/lib/ot_rst_relay_bounded32.sv" "$r"/rtl/hdc/ot_hdc_{fp32_add_lat,prefix,fastfp}.sv > "$d/b.log" 2>&1 || { echo "BUILD FAIL $*"; return; }
 l=$("$d/sim" 2>&1 | grep "^PVCTL_BOOT" | tail -1); g=$(echo "$l" | cut -d' ' -f2); [ "$g" = "$w" ] && echo "ok want=$w $* | $l" || echo "WRONG want=$w $* | $l"; }
{ run PASS A=332 & run PASS A=332 JG=3 TD=113 FD=123 & run PASS A=95 TD=54 FD=58 & run PASS A=350 JG=3 TD=111 FD=180 & run PASS A=332 EFL=0 & wait
run FAIL A=332 EF=117 & run FAIL A=332 ET=112 & run FAIL A=332 EJ=3 & run FAIL A=332 MUT=6 & run FAIL A=332 MUT=1 & wait; } | tee "$o.txt"
[ "$(grep -c '^ok' "$o.txt")" = 10 ] && echo "CONTROLLER_BOOT PASS" || { echo "CONTROLLER_BOOT FAIL"; exit 1; }
