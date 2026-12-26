#!/bin/bash
# attn_cal_r18.sh OUT
export CCACHE_DISABLE=1   # ccache mixed up builds that differ only in -G values
set -u; r=$(cd "$(dirname "$0")/../../.." && pwd); o=$(realpath -m "$1"); mkdir -p "$o"; b=$r/rtl/qwen_sys/kv_bootage_20261019
V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; [ -x "$V" ] || V=verilator
bw=$(grep -lE '^module qkd_attn_cal_gen_bw\b' "$b"/*.sv | head -1)
run(){ w=$1; shift; d=$o/c$(echo "$*" | tr -dc A-Z0-9-); mkdir -p "$d"
 "$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -j 4 --top-module tb_attn_cal_r18 "$@" --Mdir "$d" -o sim "$r/rtl/test/kv_hubboot_1225/tb_attn_cal_r18.sv" "$r/rtl/qwen_sys/kv_hubboot_20261225/qkd_kvs_attn_r18.sv" \
  "$b/qkd_kvs_attn_r17.sv" "$bw" --bbox-unsup -y "$r/rtl/lib" > "$d/b.log" 2>&1 || { grep -m3 '%Error' "$d/b.log"; echo "WRONG build $*"; return; }
 l=$("$d/sim" | grep '^ATTN_CAL'); [ "$(echo "$l" | cut -d' ' -f2)" = "$w" ] && echo "ok want=$w | $l" || echo "WRONG want=$w | $l"; }
{ run PASS & run PASS -GLAG=126 -GPAD=300 & run PASS -GADD=100 & run PASS -GADD=259 -GPAD=500 & run PASS -GADD=259 -GLAG=145 -GPAD=511 & run PASS -GADD=259 -GLAG=145 -GPAD=0 &
  run FAIL -GLAG=126 -GPAD=300 -GMUT=9 & run FAIL -GADD=100 -GMUT=10 & run FAIL -GPAD=300 -GMUT=11 & run PASS -GZA=83 -GPAD=200 & run PASS -GZA=255 -GD=255 -GF=127 -GPAD=1000 -GLAG=145 & run FAIL -GZA=83 -GPAD=200 -GMUT=12 &
  run PASS -GXA=69 -GZA=127 -GD=255 -GF=55 -GLAG=149 -GPAD=576 -GPG=176 & run PASS -GLAG=-90 -GPAD=100 -GPG=700 & run PASS -GLAG=-300 -GXA=1000 -GZA=1000 -GPAD=1023 & run PASS -GQ=0 -GD=0 -GF=1 &
  run PASS -GSDL=511 -GPAD=926 & run FAIL -GMUT=19 & run FAIL -GXA=69 -GPAD=200 -GMUT=13 & run FAIL -GPG=700 -GPAD=100 -GMUT=15 & run FAIL -GD=0 -GMUT=16 &
  run PASS -GD=339 -GPAD=576 & run FAIL -GD=339 -GPAD=576 -GMUT=17 & run FAIL -GADD=100 -GMUT=18 &
  run PASS -GADD=504 -GOFF=84 -GLAG=149 -GF=55 -GPAD=821 & run PASS -GADD=504 -GOFF=84 -GLAG=149 -GF=55 -GPAD=1023 & run PASS -GD=511 -GADD=511 -GOFF=522 -GLAG=511 -GF=127 -GPAD=1023 &
  run FAIL -GADD=504 -GOFF=84 -GERR=1 -GLAG=149 -GF=55 -GPAD=821 & run FAIL -GADD=504 -GOFF=84 -GERR=-1 -GLAG=149 -GF=55 -GPAD=821 &
  run PASS -GADD=259 -GLAG=149 -GF=55 -GPAD=970 -GFIX=1 & run PASS -GADD=259 -GLAG=149 -GF=55 -GPAD=970 -GFIX=186 & run PASS -GADD=259 -GPAD=1023 -GFIX=1023 & run PASS -GADD=100 -GFIX=700 & run FAIL -GADD=259 -GLAG=149 -GF=55 -GPAD=970 -GFIX=186 -GMUT=20 & wait
  # SERVICE_PAD above 1023 (11 bits since 2026-12-26); MUT 21 drops bit 10
  run PASS -GADD=259 -GLAG=149 -GF=55 -GPAD=1024 & run PASS -GADD=504 -GOFF=84 -GLAG=149 -GF=55 -GPAD=1050 & run PASS -GXA=75 -GZA=156 -GD=255 -GF=55 -GLAG=149 -GPAD=1100 -GPG=176 -GFIX=395 &
  run PASS -GADD=504 -GOFF=84 -GLAG=149 -GF=55 -GPAD=1200 -GFIX=395 & run PASS -GD=511 -GADD=511 -GOFF=522 -GLAG=511 -GF=127 -GPAD=2047 -GFIX=1023 & run FAIL -GADD=259 -GLAG=149 -GF=55 -GPAD=1100 -GMUT=21 & wait; } > "$o/res.txt"
# RTL rule against the compiler's rule, every context; controls: old P1 (18) and old HUB_PUB (16) must be seen
cc(){ w=$1; m=$2; shift 2; d=$o/cc$m; mkdir -p "$d"; "$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -j 4 --top-module tb_attn_cal_r18 -GD=$1 -GADD=$2 -GF=$3 -GLAG=$4 -GPAD=$5 -GZA=$6 -GXA=$7 -GPG=$8 -GQ=$9 -GOFF=400 -GMUT=$m \
  --Mdir "$d" -o sim "$r/rtl/test/kv_hubboot_1225/tb_attn_cal_r18.sv" "$r/rtl/qwen_sys/kv_hubboot_20261225/qkd_kvs_attn_r18.sv" "$b/qkd_kvs_attn_r17.sv" $bw --bbox-unsup -y "$r/rtl/lib" > "$d/b.log" 2>&1
 for x in "" $([ "$m" = 0 ] && echo law); do l=$(TMPDIR=$o python3 -B "$r/rtl/test/kv_hubboot_1225/attn_cal_vs_compiler.py" "$d/sim" "$@" $x 2>&1 | tail -n 1); echo "$l" | grep -q "^CAL_COMPILER.* $w " && echo "ok want=$w | $l" || echo "WRONG want=$w | $l"; done; }
{ cc PASS 0 340 245 55 149 862 133 70 176 38 & cc FAIL 18 340 245 55 149 862 133 70 176 38 & cc FAIL 16 340 245 55 149 862 133 70 176 38 & wait; } >> "$o/res.txt"
cat "$o/res.txt"; g=$(grep -c '^ok' "$o/res.txt"); [ "$g" = 44 ] && echo "ATTN_CAL_R18 ALL PASS 44/44" || { echo "ATTN_CAL_R18 ALL FAIL $g/44"; exit 1; }
