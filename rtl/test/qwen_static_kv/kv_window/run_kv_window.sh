#!/bin/bash
# run_kv_window.sh COMPILE_DIR OUT_DIR [LAYERS] : both controller cores against a compiled KV programme (target1.hex, target6.hex, report.json).
# Every calendar launch of the interleaved frame, all 32 PCs, KV writes, the two embedding reads of each token; needs verilator.
# PASS = no fault, every K/V read and its data, every write and embedding return.  The run with the rf3 cores must FAIL (control).
set -eu
C=$(readlink -f "$1"); O=$2; L=${3:-288}; H=$(dirname "$(readlink -f "$0")"); R=$(cd "$H/../../../.." && pwd); mkdir -p "$O"; O=$(readlink -f "$O")
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; J=${JOBS:-16}; export OBJCACHE=
python3 "$H/frame_seq.py" "$C" "$O/seq.txt"
head -1024 "$C/target6.hex" > "$O/image.hex"
b() { S=$(ls "$1"/*.sv | grep -v "${4:-no such file}" | grep -v "/qkd_kvs_pcc.sv\|/qkd_kvs_pcc_h_head_p.sv\|/kv3_pc__cl\|/qkd_kvs_pc_h_head\|bind_cells\|group_r2c\|/ot_dp_")
  "$V" --binary --timing -O3 -j 8 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN --top-module tb_kv_window_all --Mdir "$O/$2" -o tb ${3:-} \
    "$H/tb_kv_window_all.sv" "$H/hbm_cmd_chk.sv" "$R/rtl/qwen_sys/static_kv_20261014/qkd_kv_static_writer.sv" $S > "$O/$2.log" 2>&1 || { echo "BUILD FAIL $2"; grep -m5 "%Error" "$O/$2.log"; exit 1; }; }
K=$R/results/kv_host_regen_1; b "$K/rtl_rf4/qkd_kvs_pcc" new; b "$K/rtl_rf4/qkd_kvs_pcc_h_head_p" new_h; b "$K/rtl_rf3/qkd_kvs_pcc" old
# two / two_h: the same controllers with the PC's embedding endpoint (rtl_rf5) in the read path: both reads of a token open behind a
# refresh, every answer taken on the calendar's slot.  one: the same with the one-read endpoint of the source (control).
# The rtl_rf5 controllers need the context of a pass: kv_context/run_kv_context.sh
M=qkd_static_kv_pc_es_merge.sv; for c in qkd_kvs_pcc:two qkd_kvs_pcc_h_head_p:two_h; do b "$K/rtl_rf4/${c%:*}" ${c#*:} "-DKV_ENDPOINT $K/rtl_rf5/${c%:*}/$M" /$M; done
b "$K/rtl_rf4/qkd_kvs_pcc" one -DKV_ENDPOINT
BOF=$(awk 'NR==1{print $1}' "$O/seq.txt")
run() { echo "$1" | xargs -P "$J" -L1 bash -c "echo \"\$0 \$1 \$2 \$3 \$4 \$5 \$(timeout 7000 $O/\$0/tb +IMAGE=$O/image.hex +SEQ=$O/seq.txt +BOF=$BOF +EG=8 +EB2=\$5 +LAYERS=\$6 +LPER=8012 +TAIL=3000 +PC=\$1 +ERPC=\$1 +SKEW=\$2 +WAT=\$3 +EAT=\$4 +EB=7 | grep 'FIRST\|ENDPOINT\|REFRESH\|RES\|HBMSUM' | tr '\n' ' ')\"" > "$O/$2.txt"; python3 "$H/eval_kv_window.py" "$O/$2.txt" "$3"; }
run "$(n=0; for c in new new_h; do for pc in $(seq 0 31); do for w in 460 510 560 610; do n=$((n+1)); echo "$c $pc $((n*577%4608)) $((w+n*53%50)) $((150+n*37%181)) $((n*7%32)) $L"; done; done; done)" frame 0
run "$(n=0; for c in two two_h; do for pc in $(seq 0 31); do for w in 460 510 560 610; do n=$((n+1)); echo "$c $pc $((n*577%4608)) $((w+n*53%50)) $((150+n*37%181)) $((n*7%32)) $L"; done; done; done)" two_reads 0
run "$(for s in 100 1700 3300; do echo "old 8 $s 500 200 7 60"; done)" control all
run "$(for pc in 0 8 21; do echo "one $pc $((100+pc*77)) 500 200 7 60"; done)" one_read all
