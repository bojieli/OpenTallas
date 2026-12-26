#!/bin/bash
# run_kv_pair.sh COMPILE_DIR OUT_DIR : the longest wait of the two embedding reads of one token behind bank refreshes (12-26).
# The real controller with the rtl_rf5 endpoint, one layer.  First every bank pair a token can have at the PCs whose code words
# lie in the banks in front of the scale's (PC 16: banks 8-11, PC 24: 12-15; scale 12-15), every refresh phase in steps of 8 edges;
# then steps of 1 around the longest waits of each pair.  All other PCs: raw reads over every distance of the refresh order.
# PASS = every word right and at its slot, longest wait <= 429 (EMB_PAIR_WAIT in kvjc3_pc_chain.py); the endpoint without the swap FAILs.
set -eu
C=$(readlink -f "$1"); O=$2; H=$(dirname "$(readlink -f "$0")"); R=$(cd "$H/../../../.." && pwd); mkdir -p "$O"; O=$(readlink -f "$O")
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; J=${JOBS:-16}; export OBJCACHE= O
python3 "$H/frame_seq.py" "$C" "$O/seq.txt" > /dev/null; head -1024 "$C/target6.hex" > "$O/image.hex"
K=$R/results/kv_host_regen_1; M=qkd_static_kv_pc_es_merge.sv; E=$K/rtl_rf5/qkd_kvs_pcc/$M
cmp "$E" "$K/rtl_rf5/qkd_kvs_pcc_h_head_p/$M"
[ "$(grep -c 'wire sw = !scale && near' "$E")" = 1 ]; sed "s/wire sw = !scale \&\& near/wire sw = 1'b0 \&\& near/" "$E" > "$O/$M"
S=$(ls "$K"/rtl_rf4/qkd_kvs_pcc/*.sv | grep -v "/$M\|/qkd_kvs_pcc.sv\|bind_cells\|group_r2c\|/ot_dp_\|/kv3_pc__cl\|/qkd_kvs_pc_h_head")
b() { "$V" --binary --timing -O3 -j 8 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN --top-module tb_kv_window_all --Mdir "$O/$1" -o tb $2 \
  "$H/tb_kv_window_all.sv" "$H/hbm_cmd_chk.sv" "$R/rtl/qwen_sys/static_kv_20261014/qkd_kv_static_writer.sv" $S > "$O/$1.log" 2>&1 || { echo "BUILD FAIL $1"; exit 1; }; }
b swap "-DKV_ENDPOINT $E"; b noswap "-DKV_ENDPOINT $O/$M"; b raw "$E"
export BOF=$(awk 'NR==1{print $1}' "$O/seq.txt")
one() { # model pc phase {token bank bits | code bank, scale bank}
  if [ $1 = raw ]; then a="+EB=$4 +EB2=$5"; else a="+ETB=$4"; fi
  echo "$1 $2 $3 $4 ${5:-} : $(timeout 300 "$O/$1/tb" +IMAGE="$O/image.hex" +SEQ="$O/seq.txt" +BOF=$BOF +EG=8 $a +LAYERS=1 +LPER=8012 +TAIL=3000 +PC=$2 +ERPC=$2 \
    +SKEW=$3 +WAT=583 +EAT=259 | grep -oE 'endpoint fault|beats=.*open=[0-9]+|emb_returns=[0-9]+|lat_code=[0-9]+ lat_scale=[0-9]+' | tr '\n' ' ')"; }
export -f one; go() { xargs -P "$J" -L1 bash -c 'one "$@"' x; }
for v in swap noswap; do for p in 16 24; do for b in $(seq 0 15); do for k in $(seq 0 8 4607); do echo $v $p $k $b; done; done; done; done | go > "$O/pair.txt"
for b in $(seq 0 31); do for k in $(seq 0 8 4607); do echo raw 22 $k 10 $b; done; done | go > "$O/raw.txt"
python3 "$H/kv_pair_check.py" "$O/pair.txt" "$O/raw.txt" --around "$O/around.txt"
go < "$O/around.txt" > "$O/fine.txt"
python3 "$H/kv_pair_check.py" "$O/pair.txt" "$O/raw.txt" "$O/fine.txt"
