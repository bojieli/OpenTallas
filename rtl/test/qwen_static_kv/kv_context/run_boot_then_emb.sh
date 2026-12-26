#!/bin/bash
# run_boot_then_emb.sh WORKDIR : the first token's embedding reads after the boot writes of the embedding image (12-26).
# Boot writes open banks, so they change the refresh order as a layer does (run_emb_after_kv.sh); the gateway releases reads 65 edges after BOOT_END.
# Real rf5 core behind the unchanged slice of the HOST (host_slice.svh), 60 words a boot.
#   1. order: every STEP-th refresh phase x three sending rates (2 = as fast as the credits allow) x four bank patterns x five first banks.
#      Every boot must end without a fault and with every word written and acknowledged
#   2. control: reads issued right at the risky refreshes found there MUST be later than 535
#   3. reads EMB_BOOT_WAIT (program_target_frames.py) after the last write, every part of the refresh round: never later than 535
# Last line BOOT-THEN-EMB PASS or FAIL.  JOBS = parallel runs.
set -u
W=$(mkdir -p "${1:?WORKDIR}" && cd "$1" && pwd); J=${JOBS:-32}; STEP=${STEP:-64}
B=$(cd "$(dirname "$0")" && pwd); R=$(cd "$B/../../../.." && pwd); L=$R/rtl/qwen_sys/static_kv_20261014; H=$R/results/kv_host_regen_1/rtl_rf5/qkd_kvs_pcc
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; export OBJCACHE= W
python3 "$B/ctx_prep.py" src "$W" && python3 "$B/ctx_prep.py" words "$W/words" 1 345 1398 0 2 1 8 || exit 1
"$V" --binary -j 8 --timing -O3 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-WIDTH -Wno-TIMESCALEMOD --top-module tb -DHOST_SLICE -I"$B" -Mdir "$W/m" -o Vtb \
  "$B/tb_kv_context.sv" "$B/../kv_window/hbm_cmd_chk.sv" "$W/new.sv" "$W/lib.sv" \
  "$R/rtl/qwen_sys/static_kv_die_20261017/qkd_kvs_tiles_hroot_ff_k_hl_mu_ba_n32_pj_nc32_ldx.sv" "$L/qkd_kv_static_writer.sv" "$L/qkd_kv_landing_cal.sv" \
  "$R/physical/die_plan/qwen_kvsys/bind/kv45/group_r2c_native.sv" "$R/rtl/model/hbm_pc40_native_sim_20261003/ot_sram_1r1w_128x256_m1_r2c2_sim.sv" \
  "$H"/qkd_host_{pc_slice,ingest_station,static_pc_emback}.sv "$H"/qkd_hbm_boot_{static_completion,static,pc}.sv "$H/qkd_static_completion_ownerdemux.sv" \
  > "$W/m.log" 2>&1 || { echo "BUILD FAIL"; grep %Error "$W/m.log" | head; exit 1; }
run(){ "$W/m/Vtb" +DIR="$W/words" +GROUP=1 +DG=345 +VG=1398 +CK=314 +CV=400 +H0=211 +TOK=1 +LAY=1 +BW=60 +BG=$1 +BB=$2 +BS=$3 +SK=$4 "${@:5}" < /dev/null; }
order(){ run "$@" +TR=1 +TL=6200 | grep -E '^(R|LAST|BOOT)'; }
read2(){ local o=$(run $2 $3 $4 $5 +D=$6 +B1=$7 +B2=$8); echo "$1 $2_$3_$4_$5_$6_$7_$8 $(grep -q '^BOOT PASS' <<< "$o" && grep ^PAIR <<< "$o")"; }
export -f run order read2; mkdir -p "$W/order"
for k in $(seq 0 "$STEP" 4607); do for g in 2 37 128; do for s in 0 1 5 12; do for b in 0 12 15 22 23; do echo "$g $b $s $k"; done; done; done; done |
  xargs -P "$J" -L1 bash -c 'order "$@" > "$W/order/$1_$2_$3_$4.txt"' x || { echo "BOOT-THEN-EMB FAIL: an order run failed"; exit 1; }
python3 "$B/boot_then_emb.py" cases "$W/order" > "$W/reads.txt" || exit 1
xargs -a "$W/reads.txt" -P "$J" -L1 bash -c 'read2 "$@"' x > "$W/lat.txt" || { echo "BOOT-THEN-EMB FAIL: a read run failed"; exit 1; }
python3 "$B/boot_then_emb.py" check "$W/order" "$W/reads.txt" "$W/lat.txt" "$STEP"
