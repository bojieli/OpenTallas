#!/bin/bash
# attn_link_slot.sh OUT CALENDAR.json STAGES.json [SERVICE_PAD STATUS_DELAY D_RL_ADD] : TX slots of the compiled link calendar at the
# attention tile of hub_C, through the register stages of the lanes (STAGES.json {"rx": CMD lane, "slot": TX slot lane}: count them in the
# bound netlists of sys_c and hub_C, not from the compiler: a check with the same formula cannot see a lane that is left out).
# Wanted: the calendar as compiled PASS; slot 1 cycle early / late, and 1 stage fewer / more in the lane, SLOT_FAULT.
export CCACHE_DISABLE=1; set -u; r=$(cd "$(dirname "$0")/../../.." && pwd); o=$(realpath -m "$1"); c=$2; j=$3; P=${4:-1023}; SD=${5:-290}; RL=${6:-297}; mkdir -p "$o"; b=$r/rtl/qwen_sys/kv_bootage_20261019
V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; [ -x "$V" ] || V=verilator
"$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -j 4 --top-module tb_attn_link_slot --Mdir "$o/c" -o sim "$r/rtl/test/kv_hubboot_1225/tb_attn_link_slot.sv" "$r/rtl/qwen_sys/kv_hubboot_20261225/qkd_kvs_attn_r18.sv" \
 "$b/qkd_kvs_attn_r17.sv" "$r/rtl/qwen_sys/split_20261014/qkd_native_attention_record.sv" --bbox-unsup -y "$r/rtl/lib" -y "$r/rtl/lib/face_land" > "$o/b.log" 2>&1 || { grep -m5 '%Error' "$o/b.log"; echo "LINK_SLOT ALL FAIL build"; exit 1; }
set -- $(python3 -I - "$c" "$j" <<'P'
import json, sys
m = [x for x in json.load(open(sys.argv[1]))['messages'] if x.get('seg', 0) == 0]; s = json.load(open(sys.argv[2]))
one = lambda src, kind: next(x for x in m if x['src'] == src and x['kind'] == kind and x['beat'] == 0)
# + 1: the pin register of the d2d end (both directions)
print(one('C', 1)['rx_out'] + 1, one('K', 3)['cyc'] + 1, one('K', 4)['cyc'] + 1, s['rx'], s['slot'])
P
); [ $# = 5 ] || { echo "LINK_SLOT ALL FAIL inputs"; exit 1; }
C=$1; S=$2; T=$3; RX=$4; TX=$5; g=0; n=0; : > "$o/res.txt"
# R0: the run pulse that puts CMD on age 2; it does not depend on the slot
R=$((C+RX-4))
t(){ w=$1; shift; l=$("$o/c/sim" +C0=$C +R0=$R +RXN=$RX +PAD=$P +SD=$SD +RL=$RL "$@" | grep '^LINK_SLOT'); n=$((n+1)); [ "$(echo "$l" | cut -d' ' -f2)" = "$w" ] && { g=$((g+1)); echo "ok $l"; } || echo "WRONG want $w | $l"; }
{ for x in 1 300 7937; do t PASS +S0=$S +T0=$T +TXN=$TX +CTX=$x; done
  for d in -1 1 104; do t SLOT_FAULT +S0=$((S+d)) +T0=$((T+d)) +TXN=$TX; done
  for d in -1 1; do t SLOT_FAULT +S0=$S +T0=$T +TXN=$((TX+d)); done; } >> "$o/res.txt"
cat "$o/res.txt"; g=$(grep -c '^ok' "$o/res.txt"); [ "$g" = 8 ] && echo "LINK_SLOT ALL PASS 8/8" || { echo "LINK_SLOT ALL FAIL $g/8"; exit 1; }
