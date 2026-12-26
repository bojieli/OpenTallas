#!/bin/bash
# run_emb_after_kv.sh WORKDIR : the two embedding reads of a token soon after another layer's K / V accesses (12-26, found by XS4-RTL).
# A layer brings some banks of the refresh round forward.  Until that round is over, code bank 22 / 23 and scale bank 12..15 can lie two
# refreshes apart: the second read then waits for both and takes longer than the calendar's 535 edges.  Real rf5 cores, writer, calendar.
#   1. order: every refresh phase (STEP, default 8 edges; 1 = all 4,608) x contexts x write times: the last refresh of such a pair,
#      + 43 edges (a read that late still waits for it), must not lie beyond EMB_DISTURBED of kv_static_programme.py
#   2. control: reads issued right at those refreshes MUST be later than 535, up to the measured last issue
#   3. reads at the compiler's smallest distance EMB_SETTLE and at the distance of the compiled frame (2,869): never later than 535
# Last line EMB-AFTER-KV PASS or FAIL.  JOBS = parallel runs.
set -u
W=$(mkdir -p "${1:?WORKDIR}" && cd "$1" && pwd); J=${JOBS:-32}; STEP=${STEP:-8}
B=$(cd "$(dirname "$0")" && pwd); R=$(cd "$B/../../../.." && pwd); L=$R/rtl/qwen_sys/static_kv_20261014
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; export OBJCACHE= W
python3 "$B/ctx_prep.py" src "$W" && python3 "$B/ctx_prep.py" words "$W/words" 1 345 1398 0 2 1 8 || exit 1
"$V" --binary -j 8 --timing -O3 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-WIDTH -Wno-TIMESCALEMOD --top-module tb -Mdir "$W/m" -o Vtb \
  "$B/tb_kv_context.sv" "$B/../kv_window/hbm_cmd_chk.sv" "$W/new.sv" "$W/lib.sv" \
  "$R/rtl/qwen_sys/static_kv_die_20261017/qkd_kvs_tiles_hroot_ff_k_hl_mu_ba_n32_pj_nc32_ldx.sv" "$L/qkd_kv_static_writer.sv" "$L/qkd_kv_landing_cal.sv" \
  "$R/physical/die_plan/qwen_kvsys/bind/kv45/group_r2c_native.sv" "$R/rtl/model/hbm_pc40_native_sim_20261003/ot_sram_1r1w_128x256_m1_r2c2_sim.sv" \
  > "$W/m.log" 2>&1 || { echo "BUILD FAIL"; grep %Error "$W/m.log" | head; exit 1; }
run(){ "$W/m/Vtb" +DIR="$W/words" +GROUP=1 +DG=345 +VG=1398 +CK=314 +CV=400 +H0=211 +TOK=1 "$@" < /dev/null; }
order(){ echo "CASE $1 $2 $3"; run +LAY=2 +P=4160 +TT=$1 +SK=$2 +WAT=$3 +TR=1 +TL=5000 | grep -E '^(R|LAST|CTX)'; }
read2(){ echo "$1 $(run +LAY=1 +P=2800 +TT=8192 +WAT=560 +SK=$2 +D=$3 +B1=$4 +B2=$5 | grep ^PAIR)"; }
export -f run order read2; mkdir -p "$W/order"
for w in 560 700; do for t in 8192 7000 5000 1000 1; do for k in $(seq 0 "$STEP" 4607); do echo "$t $k $w"; done; done; done |
  xargs -P "$J" -L1 bash -c 'order "$@" > "$W/order/$1_$2_$3.txt"' x
python3 "$B/emb_after_kv.py" cases "$W/order" > "$W/reads.txt" || exit 1
xargs -a "$W/reads.txt" -P "$J" -L1 bash -c 'read2 "$@"' x > "$W/lat.txt"
python3 "$B/emb_after_kv.py" check "$W/order" "$W/reads.txt" "$W/lat.txt"
