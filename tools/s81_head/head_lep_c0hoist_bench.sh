#!/bin/bash
# LEP0N-EAST-SPLIT-1 option A bench: tb_head_lepk_split (real split pieces, hoisted coll0, West RX absorb) at KCRED 28.
# Usage: head_lep_c0hoist_bench.sh SNAP OUT [case ...]
#   SNAP = HEAD W14a source tree (rtl/, physical/); OUT = work dir (holds the case logs).  Run under ot-run.
#   NEW = the directory of the new files (default: the repo that holds this script).
set -uo pipefail
S=$(realpath "$1"); mkdir -p "$2"; W=$(realpath "$2"); shift 2
R=$(cd "$(dirname "$0")/../.." && pwd)
C0=${C0SV:-$R/rtl/dsrom_sys/s81_head/ot_s81hd_lep0N_c0.sv}
TB=${TBSV:-$R/rtl/dsrom_sys/s81_head/test/tb_head_lepk_split.sv}
export PATH=$HOME/.local/opentallas-tools/bin:$PATH
H=$S/rtl/dsrom_sys/s81_head
SRC=()
for f in physical/asap7_memory_macros_v2/{ot_sram_1r1w2c_256x64_m1,ot_sram_1r1w2c_32x64_m1,ot_sram_1r1w_128x256_m1_r0c0,ot_sram_1r1w_32x128_m1_r0c0,ot_sram_1r1w_512x128_m4_r0c0}; do
  SRC+=("$S/$f/$(basename $f).v"); done
for f in physical/die_plan/s81/bind/source_modules/portfix178/{ot_s81_mu72_lnland,ot_s81sl_slice_lep}.sv \
  rtl/common/landed_parent/{ot_pl_land,ot_pl_land_field_copies,ot_pl_land_kept_enable,ot_pl_land_reset_forest}.sv \
  rtl/common/{ot_link_credit_rx_b64,ot_link_credit_tx_rc,ot_dp_feed}.sv rtl/dsrom_sys/s81_dv/slice/mu72/ot_s81_mu72_land.sv \
  rtl/dsrom_sys/s81_head/{generated/ot_s81hd_lep_nr,ot_s81hd_lep0N_core,ot_s81hd_lep0N_split_tx_io_stages,ot_s81hd_lep0N_parts,ot_s81hd_lep0N_rgnl,ot_s81hd_lep_pair}.sv \
  rtl/dsrom_sys/s81_ph/coll/ot_s81ph_coll_lane_safe4.sv rtl/dsrom_sys/s81_ph/{ot_s81ph_link_ep_safe4,ot_s81ph_link_gbx_safe3}.sv \
  rtl/lib/{ot_rst_relay,ot_rst_relay_tree3,ot_sram_oldread_b64,ot_sram_showahead_1r1w,ot_sram_showahead_b64,ot_rst_fan,ot_rst_relay_tree3m}.sv \
  rtl/link/ot_link_crc32.sv; do SRC+=("$S/$f"); done
SRC+=("$C0" "$TB")
# HEAD-HL8: PUB=<plan published/> TOP=<bound s81_head_top.sv> adds the landing status collector check to every case
# (BASE_PUB/BASE_TOP/BASE_PLAN with PLAN: every leaf depth must move by exactly the plan's status-stage change)
STAT=()
if [ -n "${PUB:-}" ]; then
  python3 -I $R/tools/s81_head/head_lep_status_tb.py "$PUB" "$TOP" $W/tb_lepk_status.sv ${BASE_PUB:+--base-pub "$BASE_PUB" --base-top "$BASE_TOP" --plan "$PLAN" --base-plan "$BASE_PLAN"} > $W/status.log 2>&1 \
    || { tail -5 $W/status.log; echo "STATUS_GEN FAIL"; exit 3; }
  SRC+=($W/tb_lepk_status.sv "$S/rtl/common/ot_dp_clk_landing.sv"); STAT=(-DOT_LEPK_STATUS)
fi
(cd "$S" && sha256sum "${SRC[@]#$S/}" 2>/dev/null) > $W/sources.sha256; sha256sum "$C0" "$TB" >> $W/sources.sha256

# W14a u_core parameters (DIECOMP E1 w14a_plan.json, plan hd_lep0N); NEW maps from tools/s81_head/head_lep_rfan_remap.py
RFPL_W14A="512'h00010402010102010102020404000003030303000004040404040404000003030000040404040403030105050202010202020201010101010101020202030301"
RFPL_HOIST="512'h00000000000000000000010202040400000303030300000404040404040400000303000004040404040303010202010202020201010101010101020202030301"
RFPL_A="512'h00000000000000000000000000000000000000000000000000000102020404000003030303040004040303010202010202020201010101010101020202030301"
RTGS="752'h03bc03bb03ba03b903a90389036903490329030902fb02e802e502df02bf029f029b0287027b026d024d02350229021b01fb01eb01cb01c701bf01b101a701a50191017c015c013c011c011600f600d600c000a000800060004000200000"
RTRM="188'h23130000002002203111111111110101110032213333010"
COM=(-DKTX_DUT="16'h1111" -DKTR_DUT="16'h3112" -DTXI_DUT="16'h2222" -DPIN_DUT=6 -DPOUT_DUT=8 -DPLW_DUT=3 -DCOL0_DUT=2
  -DRFAN_DUT=5 -DRFN1_DUT=2 -DRFN2_DUT=4 -DRFN3_DUT=6 -DRFMX_DUT=1 -DRFPM_DUT="32'h00000100" -DRFPQ_DUT="48'h020300010103"
  -DRTG_DUT=47 -DRTR_DUT=4 -DRTGS_DUT="$RTGS" -DRTRM_DUT="$RTRM")
# W14a die form: coll0 in the hub, West KR = RA = 4, 2 die ranks on lanes 1 / 2
W14A=(-DKRX_DUT="16'h2440" -DRXA_DUT="16'h0440" -DW_KR_DUT=4 -DSEAM12=2 -DSEAM03=0 -DSEAM_C3=0 -DRFPL_DUT="$RFPL_W14A")
# split seam ranks (EAST-SPLIT1 latency table): lanes 1 / 2 2+4, lanes 0 / 3 +2 (rs0 / rs3 too), coll3 +1
SPL=(-DSEAM12=6 -DSEAM03=2 -DSEAM_C3=1)
OPTA=(-DOT_LEPK_SPLIT_HOIST "${SPL[@]}" -DKRX_DUT="16'h2000" -DRXA_DUT="16'h0000" -DW_KR_DUT=0 -DRFPL_DUT="$RFPL_A")
HONLY=(-DOT_LEPK_SPLIT_HOIST "${SPL[@]}" -DKRX_DUT="16'h2440" -DRXA_DUT="16'h0440" -DW_KR_DUT=4 -DRFPL_DUT="$RFPL_HOIST")
NOFIX=("${SPL[@]}" -DKRX_DUT="16'h2440" -DRXA_DUT="16'h0440" -DW_KR_DUT=4 -DSEAM_C0I=6 -DSEAM_C0O=5 -DRFPL_DUT="$RFPL_W14A")

run() { # name defines...
  local n=$1; shift; local d=$W/case_$n; mkdir -p $d
  [[ " $* " == *" -DRXH_DUT="* ]] || set -- "$@" -DRXH_DUT=1      # HEAD-LEP0N 12-22: RXH 1 unless the case names its own
  printf '%s\n' "$@" > $d/defines.txt
  verilator --cc --exe --main --timing -Wno-fatal -Wno-lint -Wno-style --top-module tb_head_lepk_split --Mdir $d/obj \
    -DSYNTHESIS -DOT_COLL_NATIVE32 -DOT_COLL_NATIVE32_OFF -DOT_HEAD_LEP_EAST_RX_NZ_PREDICT "${COM[@]}" ${STAT[@]+"${STAT[@]}"} "$@" \
    -y $S/rtl/lib -y $S/rtl/common -y $S/rtl/link -y $S/rtl/dsrom_sys/s81_ph -y $S/rtl/dsrom_sys/s81_ph/coll -y $H +libext+.sv+.v \
    "${SRC[@]}" > $d/build.log 2>&1 \
    && /usr/bin/make -C $d/obj -f Vtb_head_lepk_split.mk -j ${JOBS:-6} OPT_FAST=-O1 OPT_SLOW=-O0 OPT_GLOBAL=-O1 >> $d/build.log 2>&1 \
    || { echo "CASE $n BUILD_FAIL"; grep -m8 -i error $d/build.log; return; }
  timeout 3000 $d/obj/Vtb_head_lepk_split > $d/run.log 2>&1
  echo "CASE $n rc=$?"; grep "^LEPK\|^FAIL\|^STATUS" $d/run.log | grep -v " TX \|LEPK_FAULT" | head -20
  command -v ot-delete >/dev/null && ot-delete $d/obj >/dev/null 2>&1
}
K=-DKCRED_DUT=28
dispatch() {
  case $1 in
    base_w14a)    run $1 $K "${W14A[@]}" ;;
    base_vdepth)  run $1 $K "${W14A[@]}" -DOT_S81HD_LEPK_MUT_VDEPTH ;;
    split_nofix)  run $1 $K "${NOFIX[@]}" ;;
    hoist_only)   run $1 $K "${HONLY[@]}" ;;
    opta)         run $1 $K "${OPTA[@]}" ;;
    opta_vdepth)  run $1 $K "${OPTA[@]}" -DOT_S81HD_LEPK_MUT_VDEPTH ;;
    opta_c0bit)   run $1 $K "${OPTA[@]}" -DOT_S81HD_LEPK_MUT_C0BIT ;;
    opta_c0x1)    run $1 $K "${OPTA[@]}" -DOT_S81HD_LEPK_MUT_C0HOIST=1 ;;
    opta_c0x2)    run $1 $K "${OPTA[@]}" -DOT_S81HD_LEPK_MUT_C0HOIST=2 ;;
    opta_c0x4)    run $1 $K "${OPTA[@]}" -DOT_S81HD_LEPK_MUT_C0HOIST=4 ;;
    opta_k12)     run $1 -DKCRED_DUT=12 "${OPTA[@]}" ;;
    # HEAD-LEP0N 12-22: the deployed split form at RXH 2 / 3 (pre-ranks, head_lep_rxhn.py) and its mutants (must FAIL)
    w14a_rxh2)        run $1 $K "${W14A[@]}" -DRXH_DUT=2 ;;
    w14a_rxh3)        run $1 $K "${W14A[@]}" -DRXH_DUT=3 ;;
    opta_rxh2)        run $1 $K "${OPTA[@]}" -DRXH_DUT=2 ;;
    w14a_rxh2_pre)    run $1 $K "${W14A[@]}" -DRXH_DUT=2 -DOT_S81HD_LEPK_MUT_RXHPRE ;;
    w14a_rxh2_prectl) run $1 $K "${W14A[@]}" -DRXH_DUT=2 -DOT_S81HD_LEPK_MUT_RXHPRECTL ;;
    w14a_rxh2_bit)    run $1 $K "${W14A[@]}" -DRXH_DUT=2 -DOT_S81HD_LEPK_MUT_RXHBIT ;;
    w14a_rxh2_skew)   run $1 $K "${W14A[@]}" -DRXH_DUT=2 -DOT_S81HD_LEPK_MUT_RXHSKEW ;;
    # PLAN=<plan.json>: option A with the per-bus seam ranks of that plan (relay stations per cut lane)
    plan)         run $1 $K "${OPTA[@]}" $(python3 -I $R/tools/s81_head/head_lep_seam_defines.py "$PLAN") ;;
    plan_vdepth)  run $1 $K "${OPTA[@]}" $(python3 -I $R/tools/s81_head/head_lep_seam_defines.py "$PLAN") -DOT_S81HD_LEPK_MUT_VDEPTH ;;
    v_*)          run $1 $K "${OPTA[@]}" $(cat "$VDIR/$1") ;;
    plan_k12)     run $1 -DKCRED_DUT=12 "${OPTA[@]}" $(python3 -I $R/tools/s81_head/head_lep_seam_defines.py "$PLAN") ;;
    *) echo "unknown case $1"; return 1 ;;
  esac
}
[ $# -gt 0 ] || set -- base_w14a base_vdepth split_nofix hoist_only opta opta_vdepth opta_c0bit opta_c0x1 opta_c0x2 opta_c0x4 opta_k12
for c in "$@"; do dispatch $c & done
wait; echo BENCH_DONE
