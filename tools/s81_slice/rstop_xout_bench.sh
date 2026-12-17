#!/bin/bash
# rstop_xout_bench.sh <outdir>  (cwd = repo root): S81-DSDV-OUTLINE 12-17 bench of the ring stop XOUT out-leg relay stages
# (ot_s81sl_rstopt_xo, parameter XOUT / bare define OT_S81SL_RSTOP_XOUT<n>) and of the x streamer XOUT stages (ot_s81sl_xs4,
# bare define OT_S81SL_XS4_XOUT<n>).
#   rstopt_xo : for K = 1, 2, 3: tb_s81sl_rstop_xout (ro_e / ro_w delayed exactly K edges, every other output unchanged,
#               4 strap pairs, sparse random traffic on every port) must PASS; the MUT_XOUT mutant (K - 1 stages) must FAIL
#               for every K, and the K = 0 form must still equal itself (XOUT = 0 pair == identity).
#   xs4       : tools/s81_slice/xs4_equiv.sh xout1 / xout4 (xw_v / xw_d = main xs + 1 + K edges) must PASS; mutxout4 must FAIL.
# Exit 0 = every expected verdict.
set -u; O=${1:?outdir}; mkdir -p "$O"
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
SL=rtl/dsrom_sys/s81_dv/slice; bad=0
for k in 1 2 3; do
  for m in none mut; do
    D="+define+TB_XOUT_K=$k"; [ $m = mut ] && D="$D +define+OT_S81SL_RSTOP_MUT_XOUT"
    n=rstopt_xo_k${k}_$m
    $V --binary --timing -O1 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD $D --top-module tb_s81sl_rstop_xout -Mdir "$O/obj_$n" \
      rtl/lib/ot_rst_relay.sv $SL/ot_s81sl_rstopt_xo.sv $SL/test/tb_s81sl_rstop_xout.sv --build-jobs ${J:-4} > "$O/build_$n.log" 2>&1 \
      || { echo "BUILD_FAILED $n"; grep -m6 %Error "$O/build_$n.log"; bad=1; continue; }
    "$O/obj_$n/Vtb_s81sl_rstop_xout" > "$O/run_$n.log" 2>&1; v=$(grep -m1 -E "^(PASS|FAIL) " "$O/run_$n.log")
    echo "$n: $v"
    if [ $m = none ]; then echo "$v" | grep -q "^PASS" || bad=1; else echo "$v" | grep -q "^FAIL" || { echo "  $n mutant NOT detected"; bad=1; }; fi
  done
done
# x streamer: the existing xs4_equiv bench (stage0 / stage3 production programs + late-beat, injection and in-flight reset
# cases, outputs compared every edge against main ot_s81sl_xs + 1 + K edges): XOUT 1 and 4 must PASS every case, the K - 1 stage mutant must FAIL both of its cases
for m in xout1 xout4 mutxout4; do
  bash tools/s81_slice/xs4_equiv.sh "$O/xs4_$m" $m > "$O/xs4_$m.log" 2>&1; v=$(grep -m1 "^XS4_EQUIV_BENCH" "$O/xs4_$m.log")
  echo "xs4_equiv $m: $v"
  echo "$v" | grep -q "PASS" || bad=1   # the bench prints PASS when every expected verdict is met (mutxout4: both cases FAIL as expected)
done
[ $bad = 0 ] && echo "RSTOP_XOUT_GATE PASS" || echo "RSTOP_XOUT_GATE FAIL"
exit $bad
