#!/bin/bash
# kv_emb_two_reads.sh OUT_DIR : the embedding endpoint of the KV PC cores (rtl_rf5) with two reads in flight, tb_kv_emb_two_reads.sv.
# Must PASS at LAT 92 and 535: random pairs in both orders, tokens back to back, answers early by up to LAT/3 (a refresh in between);
# one read at a time; each illegal event raises the fault; no pair that can wait for two refreshes.  Must FAIL: the source's endpoint for one read, and every planted fault.
set -eu
O=$1; mkdir -p "$O"; O=$(readlink -f "$O"); H=$(dirname "$(readlink -f "$0")"); R=$(cd "$H/../../.." && pwd)
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; export OBJCACHE=
E=$R/rtl/qwen_sys/static_embedding_20261014; K=$R/results/kv_host_regen_1/rtl_rf5; M=qkd_static_kv_pc_es_merge.sv
cmp "$K/qkd_kvs_pcc/$M" "$K/qkd_kvs_pcc_h_head_p/$M"
b() { "$V" --binary --timing -O1 -Wno-fatal -Wno-lint -Wno-style --top-module tb_kv_emb_two_reads -DLAT=$3 --Mdir "$O/$1" "$H/tb_kv_emb_two_reads.sv" "$2" \
  "$E/qkd_embedding_static_map.sv" > "$O/$1.log" 2>&1 || { echo "BUILD FAIL $1"; grep -m3 '%Error' "$O/$1.log"; return 1; }; }
r() { timeout 300 "$O/$1/Vtb_kv_emb_two_reads" +MODE=$2 +SEED=${3:-1} +PC=${4:-31} | grep -E '^(PASS|FAIL)' | tail -1; }
b n535 "$K/qkd_kvs_pcc/$M" 535 & b n92 "$K/qkd_kvs_pcc/$M" 92 & b one535 "$E/$M" 535 & b one92 "$E/$M" 92 &
m=0; while IFS=@ read -r a z; do m=$((m+1)); python3 - "$K/qkd_kvs_pcc/$M" "$O/m$m.sv" "$a" "$z" <<'P'
import sys
s, o, a, z = sys.argv[1:]; t = open(s).read()
if t.count(a) != 1: sys.exit(f'planted fault: text found {t.count(a)} times: {a}')
open(o, 'w').write(t.replace(a, z))
P
b m$m "$O/m$m.sv" 92 & done <<'L'
issue_v && np_l != 2'd0) tag[1]@issue_v && np_l == 2'd0) tag[1]
else if (return_slot) tag[0] <= tag[1]@else if (0) tag[0] <= tag[1]
if (push && nh_l != 2'd0) h_d[1]@if (0) h_d[1]
else if (pop && !x) h_d[0] <= h_d[1]@else if (0) h_d[0] <= h_d[1]
er[0] && (!return_slot || hx)@er[0] && !return_slot
np == 2'd2 || !valid_address@!valid_address
if (er[0] && nh >= np) fault <= 1;@if (0) fault <= 1;
|| !eff[0] || eff[258]@|| eff[258]
|| !eff[0] || eff[258]@|| !eff[0]
if (er[260] || (return_slot@if (1'b0 || (return_slot
wire sw = !scale && near@wire sw = 1'b0 && near
(!token[7] || token[12:11] > token[1:0])@(!token[7])
(!token[7] || token[12:11] > token[1:0])@(token[12:11] > token[1:0])
 && token < 18'd151936 && token[10:4]@ && token[10:4]
 && token[10:4] == {strap_stack, strap_pc}@
x ? h_d[1] : h_d[0]@h_d[0]
else if (pop && !x) h_d[0]@else if (pop) h_d[0]
wire hx = x ? nh == 2'd2 : held;@wire hx = held;
if (issue_v) sw_q <= sw;@sw_q <= 1'b0;
(scale && sw_q) ? strap_pc[0]@(scale && sw_q) ? 1'b0
L
for p in $(jobs -p); do wait $p; done; bad=0     # set -e: a model that does not build ends the gate
for d in n535 n92; do for s in 1 2 3 4 5 6 7 8; do for p in 23 31 7; do l=$(r $d 0 $s $p); echo "$l"; [[ $l == PASS* ]] || bad=1; done; done
  for k in 1 2 3 4 5 6; do l=$(r $d $k); echo "$l"; [[ $l == PASS* ]] || bad=1; done; done
for d in one535 one92; do l=$(r $d 1); echo "one-read endpoint, one read: $l"; [[ $l == PASS* ]] || bad=1
  l=$(r $d 0); echo "one-read endpoint, two reads (must fail): $l"; [[ $l == FAIL* ]] || bad=1; done
for i in $(seq 1 $m); do f=; for k in 0 1 2 3 4 5 6; do for p in 23 31; do l=$(r m$i $k 1 $p); [[ $l == PASS* ]] || f="$f $k/$p"; done; done
  echo "planted fault $i: modes that fail:${f:- NONE}"; [ -n "$f" ] || bad=1; done
[ $bad = 0 ] && echo "PASS kv_emb_two_reads" || { echo "FAIL kv_emb_two_reads"; exit 1; }
