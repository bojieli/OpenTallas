#!/usr/bin/env bash
# SERDES-REP 12-05: lock-step bench ot_s81_kp4_enc OT_S81_KP4_ENC_OQ (output relay, p_v/p_d +1 cycle) vs the define-off encoder.
# usage: run_kp4_enc_oq_bench.sh <repo> <workdir> [verilator]
# Runs {LA, no LA} x PPCYC 0/1 x seeds 1..2 (PIN_FAULT 1), MUT=1, PIN_FAULT=0, and mutant RCKRF_MUT_OQ_PD (must FAIL).
set -u
REPO=$1; W=$2; VL=${3:-verilator}
S=$REPO/rtl/dsrom_sys/s81_link
mkdir -p "$W/src" && cd "$W" || exit 2
cp "$S"/ot_s81_kp4_enc.sv "$S"/ot_s81_kp4_common.sv "$S"/ot_s81_gf1024.svh "$S"/ot_s81_kp4_enc_mat.svh \
   "$S"/ot_s81_kp4_enc_mat_q4.svh "$S"/ot_s81_kp4_enc_la_mat.svh "$S"/ot_s81_kp4_enc_la_mat_q4.svh \
   "$S"/tb_kp4_enc_oq.sv src/
# ref: the same file with every opt-in macro renamed, so it is always the define-off form (as run_kp4_enc_la_bench.sh)
sed -e 's/^module ot_s81_kp4_enc /module ot_s81_kp4_enc_ref /' -e 's/OT_S81_KP4_ENC_LA/OT_S81_KP4_ENC_LA_REFOFF/g' \
    -e 's/OT_S81_KP4_ENC_OQ/OT_S81_KP4_ENC_OQ_REFOFF/g' -e 's/RCKRF_MUT_LA_LANE/RCKRF_MUT_LA_LANE_REFOFF/g' \
    -e 's/RCKRF_MUT_OQ_PD/RCKRF_MUT_OQ_PD_REFOFF/g' -e 's/`PV_N/`PV_N_R/g;s/`PD_N/`PD_N_R/g;s/`define PV_N/`define PV_N_R/;s/`define PD_N/`define PD_N_R/' \
    "$S"/ot_s81_kp4_enc.sv > src/ot_s81_kp4_enc_ref.sv
grep -q "module ot_s81_kp4_enc_ref" src/ot_s81_kp4_enc_ref.sv || { echo "ref rename failed"; exit 2; }
build() {
    local n=$1; shift
    "$VL" --binary -j 16 -O3 --x-assign fast --x-initial unique -Wno-fatal -Wno-lint -Wno-style -Wno-WIDTH \
        -Isrc "$@" --top-module tb_kp4_enc_oq -Mdir "obj_$n" src/ot_s81_kp4_common.sv src/ot_s81_kp4_enc_ref.sv \
        src/ot_s81_kp4_enc.sv src/tb_kp4_enc_oq.sv > "build_$n.log" 2>&1 || { echo "BUILD FAIL $n"; tail -20 "build_$n.log"; }
}
run() {
    "./obj_$1/Vtb_kp4_enc_oq" +verilator+seed+"$2" > "run_$1.log" 2>&1
    { grep -m1 "^MISMATCH" "run_$1.log" | cut -c1-120; grep "^KP4_ENC_OQ" "run_$1.log"; } | sed "s/^/[$3] /"
}
for LA in 0 1; do
  D=-DOT_S81_KP4_ENC_OQ; [ $LA = 1 ] && D="$D -DOT_S81_KP4_ENC_LA"
  for P in 0 1; do for s in 1 2; do build oq_l${LA}_p${P}_s$s $D -GPPCYC=$P -GSEED=$s; run oq_l${LA}_p${P}_s$s $s "OQ LA=$LA PPCYC=$P seed $s"; done; done
done
build oq_mut1 -DOT_S81_KP4_ENC_OQ -DOT_S81_KP4_ENC_LA -GMUT=1 -GSEED=3;  run oq_mut1 3 "OQ LA MUT=1"
build oq_pf0 -DOT_S81_KP4_ENC_OQ -DOT_S81_KP4_ENC_LA -GPIN_FAULT=0 -GSEED=4; run oq_pf0 4 "OQ LA PIN_FAULT=0"
build m_pd -DOT_S81_KP4_ENC_OQ -DOT_S81_KP4_ENC_LA -DRCKRF_MUT_OQ_PD -GSEED=1; run m_pd 1 "MUTANT p_d bit0 flipped (expect FAIL)"
build m_off -GSEED=1; run m_off 1 "MUTANT define off = latency 0 (expect FAIL)"
