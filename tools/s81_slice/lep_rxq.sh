#!/usr/bin/env bash
# lep_rxq.sh OUT [portfix|rtl] : OT_S81SL_LEP_RXQ1 lockstep benches (cwd = repo root).  DUT = lep top with the define, reference = same file
# without it, modules renamed ref_*.  Tops: ab_idxq (lepw_mu_LP t2) and ab_tpr (lepw_mus_LP t2) with the instance parameters of the slices.
# PASS runs: seeds x gaps, two error injections (both sides must fault); red controls must FAIL: RXQDROP (data not registered),
# RXQREPLAY (replay not moved), EXP 0 / EXP 2 (wrong cycle count).  OT_S81SL_LEP_TXP<n> (transmit output stages): tx1 / tx3, both with RXQ1,
# own-credit run (order and count of the beats), red controls wrong count and lane 1 data one edge early.
set -u
O=$(realpath -m "${1:?out}"); W=${2:-portfix}; mkdir -p "$O"
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
case $W in portfix) F=physical/die_plan/s81/bind/source_modules/portfix178/ot_s81sl_slice_lep.sv;; rtl) F=rtl/dsrom_sys/s81_dv/slice/ot_s81sl_slice_lep.sv;; *) exit 2;; esac
LIB="rtl/common/ot_link_credit.sv rtl/lib/ot_rst_relay.sv rtl/lib/ot_rst_relay_tree3.sv rtl/lib/ot_sram_oldread_wreg.sv rtl/lib/ot_sram_showahead_1r1w.sv
 physical/asap7_memory_macros/ot_sram_1r1w_32x128_m1/ot_sram_1r1w_32x128_m1.v physical/asap7_memory_macros_v2/ot_sram_1r1w_512x128_m4_r2c2/ot_sram_1r1w_512x128_m4_r2c2.v"
PROF="${LEP_DEFS:-}"                                   # per-type profile defines, both sides
python3 - "$F" "$O/ref.sv" <<'P' || exit 2
import re, sys
t = open(sys.argv[1]).read(); names = set(re.findall(r'(?m)^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+(\w+)', t))
t = re.sub(r'\b(' + '|'.join(sorted(names, key=len, reverse=True)) + r')\b', r'ref_\1', t)
U = ''.join('`undef OT_S81SL_LEP_%s\n' % x for x in ('RXQ1', 'TXP1', 'TXP2', 'TXP3', 'TXP4', 'TXP', 'KST'))   # not the MUT_ names: a command-line define would be lost for the DUT read after this file
open(sys.argv[2], 'w').write(U + t + '\n`undef LEP_RXF\n`undef LEP_RPL\n')
P
for v in RXQ1 TXP3 TXP1 TXQ3; do { echo "\`define OT_S81SL_LEP_$v"; cat "$F"; } > "$O/$v.sv"; done; { printf "\`define OT_S81SL_LEP_RXQ1\n\`define OT_S81SL_LEP_TXP3\n"; cat "$F"; } > "$O/BOTH.sv"
{ printf "\`define OT_S81SL_LEP_RXQ1\n\`define OT_S81SL_LEP_TXQ3\n"; cat "$F"; } > "$O/RXTXQ.sv"
build() { local n=$1 top=$2 tb=$3; shift 3
  $V --binary --timing -O2 --x-assign unique --x-initial unique -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN -Wno-lint -Wno-style $PROF +define+LEP_TOP=$top $tb "$@" \
   --top-module tb_lep_rxq -Mdir $O/$n $LIB $O/ref.sv $O/${DUT:-RXQ1}.sv rtl/dsrom_sys/s81_dv/slice/test/tb_s81sl_lep_rxq.sv --build-jobs ${J:-4} > $O/$n.build.log 2>&1 || { grep -m6 %Error $O/$n.build.log; return 1; }; }
run() { local n=$1 b=$2 want=$3 v ok=0; shift 3               # one case on build b: ok=1 only for the wanted verdict
  $O/$b/Vtb_lep_rxq "$@" +verilator+seed+7 +verilator+rand+reset+0 > $O/$n.log 2>&1
  v=$(grep -E "^LEP_RXQ (PASS|FAIL)" $O/$n.log); [ "$v" = "LEP_RXQ $want" ] && ok=1
  echo "RXQ_CASE $n want=$want ok=$ok :: $(grep -s '^LEP_RXQ top' $O/$n.log)" | tee -a $O/cases.txt; }
N=0; Q_=""
c() { Q_="$Q_$*;"; N=$((N+1)); }                       # queue a case (name want plusargs) for the next build
b() { local n=$1 d=$2 q=$Q_; shift 2; Q_=""; while [ $(jobs -rp | wc -l) -ge ${P:-6} ]; do wait -n; done     # build, then its cases
  { DUT=$d build $n "$@" && { IFS=';'; for x in $q; do IFS=' '; set -- $x; k=$1; w=$2; shift 2; run $k $n $w "$@"; done; }; } & }
: > $O/cases.txt
# default form: the preprocessed text equals the file before RXQ1 / TXP (git BASE_REV) in every define set below
BASE_REV=8b81d3d1521dd73dd3deb29d89368db0a23c3c1d
if [ -n "${BASE_DIR:-}" ]; then cp "$BASE_DIR/$F" $O/base.sv; else git show $BASE_REV:$F > $O/base.sv; fi || exit 2     # BASE_DIR: a tree of BASE_REV, for a host without git objects
pp() { $V -E -P $PROF $2 $1 | sed 's/^`.*//' | tr -s ' \n\t' '\n' | sha256sum; }
for D in "" "-DSYNTHESIS" "-DSYNTHESIS -DOT_S81SL_LEP_RIP3 -DOT_S81SL_LEP_CRP2 -DOT_S81SL_LEP_WREP5"; do
  N=$((N+1)); ok=0; [ "$(pp $O/base.sv "$D")" = "$(pp $F "$D")" ] && [ "$(pp $F "$D")" != "$(pp $F "$D -DOT_S81SL_LEP_TXP1")" ] && ok=1
  echo "RXQ_CASE default_text [$D] ok=$ok" | tee -a $O/cases.txt; done
Q="+define+LEP_HAS_Q +define+LEP_HAS_CB +define+LEP_HAS_TL"; T="+define+LEP_NO_RT +define+LEP_TPR"
I="+define+LEP_HAS_CB +define+LEP_HAS_TL"               # rtl/ copy: no ab_idxq / ab_tpr top; ab_idx = the same core without query frames
[ $W = rtl ] && TOPS=idx || TOPS="idxq tpr habtp"
for t in $TOPS; do case $t in habtp) D="+define+LEP_TPR +define+LEP_HST";; idxq) D="$Q";; idx) D="$I";; *) D="$T";; esac; top=ot_s81sl_lep_mu_ab_$t; [ $t = habtp ] && top=ot_s81sl_lep_mu_hab_tp       # lepe_mu_LP t2: transmit stages only
  c ${t}_tx3_exp2 FAIL +EXP=0 +TXN=2; c ${t}_tx3 PASS +EXP=0 +TXN=3; c ${t}_tx3own PASS +EXP=0 +TXN=3 +OWN=1; b ${t}_TX3 TXP3 $top "$D"
  c ${t}_tx3_mut FAIL +EXP=0 +TXN=3 +OWN=1; b ${t}_TX3M TXP3 $top "$D" +define+OT_S81SL_LEP_MUT_TXPDROP
  c ${t}_tx1 PASS +EXP=0 +TXN=1 +SEED=2; b ${t}_TX1 TXP1 $top "$D"
  [ $t = habtp ] && continue
  c ${t}_txq PASS +EXP=0; c ${t}_txq_g4 PASS +EXP=0 +GAP=4 +SEED=2; c ${t}_txq_exp1 FAIL +EXP=1; b ${t}_TXQ TXQ3 $top "$D"
  c ${t}_mut_TXQ FAIL +EXP=0; b ${t}_M_TXQ TXQ3 $top "$D" +define+OT_S81SL_LEP_MUT_TXQ
  c ${t}_rxtxq PASS; c ${t}_rxtxq_g4 PASS +GAP=4 +SEED=3; b ${t}_RXTXQ RXTXQ $top "$D"
  for m in RXQDROP RXQREPLAY; do c ${t}_mut_$m FAIL; b ${t}_M_$m RXQ1 $top "$D" +define+OT_S81SL_LEP_MUT_$m; done
  c ${t}_both PASS +EXP=1 +TXN=3 +SEED=3; b ${t}_BOTH BOTH $top "$D"
  c ${t}_exp0 FAIL +EXP=0; c ${t}_exp2 FAIL +EXP=2; for e in 1 2; do c ${t}_err$e PASS +ERR=$e; done
  for s in 1 2 3; do for g in 0 4; do c ${t}_s${s}_g$g PASS +SEED=$s +GAP=$g; done; done; b ${t}_RXQ RXQ1 $top "$D"
done
wait; g=$(grep -c ' ok=1' $O/cases.txt)
[ $g = $N ] && { echo "LEP_RXQ_GATE PASS $g of $N"; exit 0; }; echo "LEP_RXQ_GATE FAIL $g of $N"; exit 1
