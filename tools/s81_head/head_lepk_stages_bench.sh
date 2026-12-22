#!/bin/bash
# DIE-HEAD-84 hd_lep0N leg-stage bench: build + run the transaction bench for the planned counts, a stress count,
# a zero-count control and three mutants (each must FAIL).  Usage: run_bench.sh BENCH_DIR
# DIE-HEAD-85 11-07: ONLY="case ..." runs a subset (pass it as `ot-run ... -- env ONLY=plan bash head_lepk_stages_bench.sh DIR`;
# ot-run does not forward the environment), --build-jobs 32, and the COL0 cases (coll0 +2 legs, COORD 22:0x (A)).
# Run in a dir holding rtl/ (kit rtl), models/ (SRAM sim models), ot_s81hd_lep0N_core.sv, ot_s81hd_lep_nr.sv (generated)
# and tb_head_lepk_stages.sv (rtl/dsrom_sys/s81_head/test/).
set -uo pipefail
B=$1; cd "$B"
export PATH=$HOME/.local/opentallas-tools/bin:$PATH
SRC="$(ls rtl/*.sv | grep -v -e ot_s81hd_lep0N.sv -e ot_s81hd_lep0N_core.sv -e ot_s81hd_lep_nr.sv) ot_s81hd_lep0N_core.sv ot_s81hd_lep_nr.sv $(ls models/*.v) tb_head_lepk_stages.sv"
run() { # name expect defines...
  local n=$1 exp=$2; shift 2
  if [ -n "${ONLY:-}" ] && [[ " $ONLY " != *" $n "* ]]; then return; fi   # ONLY="plan zero ..." runs a subset
  mkdir -p "case_$n"
  verilator --binary --timing -j 16 --build-jobs 32 -Wno-fatal -Wno-lint -Wno-style --top-module tb_head_lepk_stages --Mdir "case_$n/obj" \
    -DSYNTHESIS -DOT_COLL_NATIVE32 -DOT_COLL_NATIVE32_OFF "$@" $SRC > "case_$n/build.log" 2>&1 || { echo "CASE $n BUILD_FAIL"; tail -5 "case_$n/build.log"; return; }
  timeout 3000 "case_$n/obj/Vtb_head_lepk_stages" > "case_$n/run.log" 2>&1
  local got=FAIL; grep -q "LEPK_STAGES PASS" "case_$n/run.log" && got=PASS
  local verdict=OK; [ "$got" = "$exp" ] || verdict=UNEXPECTED
  echo "CASE $n expect=$exp got=$got $verdict"; grep "^LEPK_STAGES\|^FAIL" "case_$n/run.log" | head -6
}
P="-DKTX_DUT=16'h0000 -DKRX_DUT=16'h1220 -DTXI_DUT=16'h1221 -DPIN_DUT=2 -DPOUT_DUT=3 -DPLW_DUT=3"
K="-DKTX_DUT=16'h1111 -DKRX_DUT=16'h1331 -DTXI_DUT=16'h1331 -DPIN_DUT=3 -DPOUT_DUT=3 -DPLW_DUT=3"
run plan    PASS $P
run zero    PASS -DKTX_DUT=16\'h0000 -DKRX_DUT=16\'h0000 -DTXI_DUT=16\'h0000 -DPIN_DUT=0 -DPOUT_DUT=0 -DPLW_DUT=0
run stress  PASS -DKTX_DUT=16\'h3333 -DKRX_DUT=16\'h4444 -DTXI_DUT=16\'h4444 -DPIN_DUT=4 -DPOUT_DUT=4 -DPLW_DUT=4 -DCOL0_DUT=2
run mut_dbit    FAIL -DOT_S81HD_LEPK_MUT_DBIT    $K
run mut_vdepth  FAIL -DOT_S81HD_LEPK_MUT_VDEPTH  $K
run mut_muskew  FAIL -DOT_S81HD_LEPK_MUT_MUSKEW  $P
run mut_txiskew FAIL -DOT_S81HD_LEPK_MUT_TXISKEW $P
run plan_c0   PASS $P -DCOL0_DUT=2
run c0_only   PASS -DKTX_DUT=16\'h0000 -DKRX_DUT=16\'h0000 -DTXI_DUT=16\'h0000 -DPIN_DUT=0 -DPOUT_DUT=0 -DPLW_DUT=0 -DCOL0_DUT=4
run mut_c0bit FAIL -DOT_S81HD_LEPK_MUT_C0BIT $P -DCOL0_DUT=2
# HEAD-PLAN-R4 11-17 NF15f: the hop-halving tuple + the RX head rank (RXH), RXH alone, and two RXH mutants (must FAIL)
F="-DKTX_DUT=16'h1111 -DKRX_DUT=16'h2660 -DTXI_DUT=16'h2442 -DPIN_DUT=6 -DPOUT_DUT=8 -DPLW_DUT=3 -DCOL0_DUT=2"
# FABLE-PLAN-HEAD-NF15F 1: the NF15f tuple needs K-link credit depth >= the measured round trip (lanes 1/2 RX ~24):
# KCRED 28 = production (slack on lanes 1/2), 24 = floor, 12 = the old depth (pair A/B release collision, FAIL).
# The bench peer e-lane stays CORE_CRED 12 in every case (the peer type does not change).
K="-DKCRED_DUT=28"
run nf15f       PASS $F $K -DRXH_DUT=1
run nf15f_norxh PASS $F $K
run nf15f_k24   PASS $F -DKCRED_DUT=24 -DRXH_DUT=1
run nf15f_k12   FAIL $F -DKCRED_DUT=12 -DRXH_DUT=1
run rxh_only    PASS -DKTX_DUT=16\'h0000 -DKRX_DUT=16\'h0000 -DTXI_DUT=16\'h0000 -DPIN_DUT=0 -DPOUT_DUT=0 -DPLW_DUT=0 -DRXH_DUT=1
run mut_rxhbit  FAIL -DOT_S81HD_LEPK_MUT_RXHBIT  $F $K -DRXH_DUT=1
run mut_rxhskew FAIL -DOT_S81HD_LEPK_MUT_RXHSKEW $F $K -DRXH_DUT=1
# HEAD-LEP0N 12-22: RXH 2 / 3 = pre-ranks ahead of the RXH rank (tools/s81_head/head_lep_rxhn.py).  The production tuple at
# RXH 2 and 3, RXH 2 alone, the two RXH 1 mutants again at RXH 2, and two pre-rank mutants (one data bit of lane 2 skips
# pre-rank 0; the control pre-rank is skipped while the data keeps it).  Every mutant must FAIL.
run nf15f_rxh2     PASS $F $K -DRXH_DUT=2
run nf15f_rxh3     PASS $F $K -DRXH_DUT=3
run rxh2_only      PASS -DKTX_DUT=16\'h0000 -DKRX_DUT=16\'h0000 -DTXI_DUT=16\'h0000 -DPIN_DUT=0 -DPOUT_DUT=0 -DPLW_DUT=0 -DRXH_DUT=2
run mut_rxh2bit    FAIL -DOT_S81HD_LEPK_MUT_RXHBIT    $F $K -DRXH_DUT=2
run mut_rxh2skew   FAIL -DOT_S81HD_LEPK_MUT_RXHSKEW   $F $K -DRXH_DUT=2
run mut_rxhpre     FAIL -DOT_S81HD_LEPK_MUT_RXHPRE    $F $K -DRXH_DUT=2
run mut_rxhprectl  FAIL -DOT_S81HD_LEPK_MUT_RXHPRECTL $F $K -DRXH_DUT=2
# AUTOLOOP/CONS-HEAD: opt-in case "die" = parameters generated from a die's lane table, never typed:
#   HEAD_LANE_DEFS="$(python3 tools/diecomp/head_loops.py bench [--record R])"   (unset: no such case)
[ -n "${HEAD_LANE_DEFS:-}" ] && run die PASS $HEAD_LANE_DEFS
echo BENCH_DONE
