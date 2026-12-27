#!/bin/bash
# rstop_lanes_bench.sh <outdir>  (cwd = repo root): RTL-RSTOP4.  The 4-lane ring stop (+define+OT_S81SL_RSTOP_LANES4) under
# the existing ring-stop benches (tb sources unchanged; a copy under <outdir> swaps the instance master), then the lockstep
# bench tb_s81sl_rstop_lanes and its lane mutant OT_S81SL_RSTOP_MUT_LANE2 (lane 2 forwards beats that end here).  The
# existing sid / xo / xmid benches do NOT see that mutant (they check header / valid bits there, or compare mutant against
# mutant), so only the lockstep bench and run_lanes_eq.sh guard the lane data paths.
# Sequential equivalence: tools/s81_slice/yosys_eq/run_lanes_eq.sh.  Exit 0 = every expected verdict.
set -u; O=${1:?outdir}; mkdir -p "$O"; SL=rtl/dsrom_sys/s81_dv/slice; bad=0
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
sed 's/ot_s81sl_rstop u /ot_s81sl_rstopt u /' $SL/test/tb_s81sl_rstop_sid.sv > "$O/tb_sid_rstopt.sv"
sed 's/ot_s81sl_rstop u /ot_s81sl_rstopt_xo u /' $SL/test/tb_s81sl_rstop_sid.sv > "$O/tb_sid_rstopt_xo.sv"
sed 's/ot_s81sl_rstop_xo u /ot_s81sl_rstopt_xo u /' $SL/test/tb_s81sl_rstop_xo.sv > "$O/tb_xo_rstopt_xo.sv"
# case <name> <PASS|FAIL> <dut> <top> <tb> <extra files / defines...>
case_() {
  local n=$1 e=$2 d=$3 t=$4 tb=$5; shift 5
  $V --binary --timing -O1 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD +define+OT_S81SL_RSTOP_LANES4 "$@" --top-module $t -Mdir "$O/obj_$n" \
    rtl/lib/ot_rst_relay.sv $SL/$d.sv $tb --build-jobs ${J:-8} > "$O/build_$n.log" 2>&1 || { echo "BUILD_FAILED $n"; grep -m6 %Error "$O/build_$n.log"; bad=1; return; }
  "$O/obj_$n/V$t" > "$O/run_$n.log" 2>&1; local v=$(grep -m1 -E "^(PASS|FAIL) " "$O/run_$n.log")
  echo "$n: $v   (expected $e)"; echo "$v" | grep -q "^$e" || bad=1
}
M=+define+OT_S81SL_RSTOP_MUT_LANE2
for d in rstopt rstopt_xo; do
  case_ sid_$d       PASS ot_s81sl_$d tb_s81sl_rstop_sid "$O/tb_sid_$d.sv"
  case_ xmid_$d       PASS ot_s81sl_$d tb_s81sl_rstop_xmid $SL/test/tb_s81sl_rstop_xmid.sv +define+TB_XMID_DUT=ot_s81sl_$d
done
case_ xo_rstopt_xo     PASS ot_s81sl_rstopt_xo tb_s81sl_rstop_xo "$O/tb_xo_rstopt_xo.sv"
# lockstep against the monolithic form of the same source: REF = a renamed copy whose lane branch is compiled out
for d in rstopt rstopt_xo; do
  sed -e "s/^module ot_s81sl_$d #(/module ot_s81sl_${d}_ref #(/" -e 's/OT_S81SL_RSTOP_LANES4/OT_S81SL_RSTOP_LANES4_REFOFF/g' \
    $SL/ot_s81sl_$d.sv > "$O/ot_s81sl_${d}_ref.sv"
  [ $(grep -c "^module ot_s81sl_${d}_ref #(" "$O/ot_s81sl_${d}_ref.sv") = 1 ] || { echo "BENCH_SETUP_FAILED ref $d"; exit 4; }
  D="+define+TB_LANES_DUT=ot_s81sl_$d +define+TB_LANES_REF=ot_s81sl_${d}_ref"
  case_ lock_$d       PASS ot_s81sl_$d tb_s81sl_rstop_lanes $SL/test/tb_s81sl_rstop_lanes.sv "$O/ot_s81sl_${d}_ref.sv" $D
  case_ lock_${d}_mut FAIL ot_s81sl_$d tb_s81sl_rstop_lanes $SL/test/tb_s81sl_rstop_lanes.sv "$O/ot_s81sl_${d}_ref.sv" $D $M
done
[ $bad = 0 ] && echo "RSTOP_LANES_BENCH PASS" || echo "RSTOP_LANES_BENCH FAIL"; exit $bad
