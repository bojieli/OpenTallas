#!/bin/bash
# rstop_xout_bench.sh <outdir>  (cwd = repo root): S81-DSDV-OUTLINE 12-17 bench of the ring stop XOUT out-leg relay stages
# (ot_s81sl_rstopt_xo, parameter XOUT / bare define OT_S81SL_RSTOP_XOUT<n>) and of the x streamer XOUT stages (ot_s81sl_xs4,
# bare define OT_S81SL_XS4_XOUT<n>).
#   rstopt_xo : for K = 1, 2, 3, 4: tb_s81sl_rstop_xout (ro_e / ro_w delayed exactly K edges, every other output unchanged,
#               4 strap pairs, sparse random traffic on every port) must PASS; the MUT_XOUT mutant (K - 1 stages) must FAIL
#               for every K, and the K = 0 form must still equal itself (XOUT = 0 pair == identity).
#   xs4       : tools/s81_slice/xs4_equiv.sh xout1 / xout4 (xw_v / xw_d = main xs + 1 + K edges) must PASS; mutxout4 must FAIL.
# Exit 0 = every expected verdict.
set -u; O=${1:?outdir}; mkdir -p "$O"
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
SL=rtl/dsrom_sys/s81_dv/slice; bad=0
SRCS="rtl/lib/ot_rst_relay.sv $SL/ot_s81sl_rstopt_xo.sv $SL/test/tb_s81sl_rstop_xout.sv"
# case <name> <expect PASS|FAIL> <defines...>
case_() {
  local n=$1 e=$2; shift 2
  $V --binary --timing -O1 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD "$@" --top-module tb_s81sl_rstop_xout -Mdir "$O/obj_$n" $SRCS --build-jobs ${J:-4} > "$O/build_$n.log" 2>&1 \
    || { echo "BUILD_FAILED $n"; grep -m6 %Error "$O/build_$n.log"; bad=1; return; }
  "$O/obj_$n/Vtb_s81sl_rstop_xout" > "$O/run_$n.log" 2>&1; local v=$(grep -m1 -E "^(PASS|FAIL) " "$O/run_$n.log")
  echo "$n: $v   (expected $e)"
  echo "$v" | grep -q "^$e" || { echo "  $n: verdict is not the expected $e"; bad=1; }
  rm -rf "$O/obj_$n"
}
for k in 1 2 3 4; do
  case_ rstopt_xo_k${k}_none PASS +define+TB_XOUT_K=$k
  case_ rstopt_xo_k${k}_mut  FAIL +define+TB_XOUT_K=$k +define+OT_S81SL_RSTOP_MUT_XOUT
done
# mid-run reset: the chain valid bits must be 0 while the stop is reset; the no-reset mutant must go red
for k in 2 4; do
  case_ rstopt_xo_k${k}_midrst     PASS +define+TB_XOUT_K=$k +define+TB_XOUT_MIDRST
  case_ rstopt_xo_k${k}_midrst_mut FAIL +define+TB_XOUT_K=$k +define+TB_XOUT_MIDRST +define+OT_S81SL_RSTOP_MUT_XORST
done
# default-value cases: the instance omits .XOUT.  No define: the macro default must be the XOUT 0 form (a default of 1 makes the second
# case red: the bare define XOUT1 stands in for the changed default); a bare define must select its depth.
case_ rstopt_xo_default0      PASS +define+TB_XOUT_K=0 +define+TB_XOUT_OMIT
case_ rstopt_xo_default_is1   FAIL +define+TB_XOUT_K=0 +define+TB_XOUT_OMIT +define+OT_S81SL_RSTOP_XOUT1
case_ rstopt_xo_bare2         PASS +define+TB_XOUT_K=2 +define+TB_XOUT_OMIT +define+OT_S81SL_RSTOP_XOUT2
case_ rstopt_xo_bare4         PASS +define+TB_XOUT_K=4 +define+TB_XOUT_OMIT +define+OT_S81SL_RSTOP_XOUT4
case_ rstopt_xo_bare3_not_2   FAIL +define+TB_XOUT_K=2 +define+TB_XOUT_OMIT +define+OT_S81SL_RSTOP_XOUT3
# x streamer: the existing xs4_equiv bench (stage0 / stage3 production programs + late-beat, injection and in-flight reset
# cases, outputs compared every edge against main ot_s81sl_xs + 1 + K edges): XOUT 1 and 4 must PASS every case, the K - 1 stage mutant must FAIL both of its cases
for m in xout1 xout4 mutxout4; do
  bash tools/s81_slice/xs4_equiv.sh "$O/xs4_$m" $m > "$O/xs4_$m.log" 2>&1; v=$(grep -m1 "^XS4_EQUIV_BENCH" "$O/xs4_$m.log")
  echo "xs4_equiv $m: $v"
  echo "$v" | grep -q "PASS" || bad=1   # the bench prints PASS when every expected verdict is met (mutxout4: both cases FAIL as expected)
done
[ $bad = 0 ] && echo "RSTOP_XOUT_GATE PASS" || echo "RSTOP_XOUT_GATE FAIL"
exit $bad
