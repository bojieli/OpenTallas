#!/bin/bash
# attn_status_late.sh OUT : late unit fault against STATUS in the attention tile of hub_C (tb_attn_status_late.sv)
export CCACHE_DISABLE=1; set -u; r=$(cd "$(dirname "$0")/../../.." && pwd); o=$(realpath -m "$1"); mkdir -p "$o"; b=$r/rtl/qwen_sys/kv_bootage_20261019
V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; [ -x "$V" ] || V=verilator
for m in 0 20; do "$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -j 4 --top-module tb_attn_status_late -GMUT=$m --Mdir "$o/c$m" -o sim "$r/rtl/test/kv_hubboot_1225/tb_attn_status_late.sv" \
  "$r/rtl/qwen_sys/kv_hubboot_20261225/qkd_kvs_attn_r18.sv" "$b/qkd_kvs_attn_r17.sv" "$r/rtl/qwen_sys/split_20261014/qkd_native_attention_record.sv" --bbox-unsup -y "$r/rtl/lib" -y "$r/rtl/lib/face_land" > "$o/b$m.log" 2>&1 || { grep -m5 '%Error' "$o/b$m.log"; echo "STATUS_LATE ALL FAIL build"; exit 1; }; done; M=0
n=0; g=0; : > "$o/res.txt"
t(){ w=$1; shift; l=$("$o/c$M/sim" "$@" | grep '^STATUS_LATE'); n=$((n+1)); [ "$(echo "$l" | cut -d' ' -f2)" = "$w" ] && { g=$((g+1)); echo "ok $l"; } || echo "WRONG want $w | $l"; }
{
# path 277 = lane 256 + the 21 cycles of the rule STATUS_DELAY >= lane + 21 (kv_retirement); pin 2 = ufs_ES, 10 = ufk_ES
for c in 300 7937; do for s in 213 280 511; do t LEGAL +SD=$s +CTX=$c; done; done
for p in 0 1 2 3 4 5 6 7 8 9 10 11; do t REPORTED +SD=280 +LANE=256 +PIN=$p; t MISSED +SD=213 +LANE=256 +PIN=$p; t REPORTED +SD=213 +LANE=192 +PIN=$p; done
t REPORTED +SD=280 +LANE=256 +PIN=2 +CTX=7937; t MISSED +SD=213 +LANE=256 +PIN=2 +CTX=7937; t REPORTED +SD=280 +LANE=259 +PIN=2
# a fault of one cycle: held by the tile from the end of the service to STATUS; control MUT 20 = without the hold register
for p in 0 1 2 3 4 5 6 7 8 9 10 11; do for l in 0 1 100 256 278; do t REPORTED +SD=280 +LANE=$l +PIN=$p +HOLD=0; done; done
for l in 1 100 256; do M=20; t MISSED +SD=280 +LANE=$l +PIN=2 +HOLD=0; t MISSED +SD=280 +LANE=$l +PIN=9 +HOLD=0; M=0; done
} >> "$o/res.txt"
# the last cycle that is still reported, per kind of pin: must leave the lane at least SD - 21
for p in 0 4 7 8; do k=-1; for l in $(seq 250 290); do "$o/c0/sim" +SD=280 +LANE=$l +PIN=$p | grep -q ' REPORTED ' && k=$l; done; echo "LAST pin $p: lane $k of 280 still reported" >> "$o/res.txt"; done
cat "$o/res.txt"; w=$(grep -c '^WRONG' "$o/res.txt"); k=$(grep -c '^ok' "$o/res.txt"); [ "$w" = 0 ] && [ "$k" = 111 ] && echo "STATUS_LATE ALL PASS $k/111" || { echo "STATUS_LATE ALL FAIL $k/111"; exit 1; }
