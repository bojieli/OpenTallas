#!/bin/bash
# CONG-ARCH/CI-LEAF vp HIDD bench: ot_s81sl_vp #(.HIDD(0)) vs #(.HIDD(1)) lock step (tb_vp_hidd.sv).
# usage: run_vp_hidd_bench.sh [OUTDIR]   (env: ROOT = source tree, TB, VP, BASEDEF = extra verilator flags for every case)
set -uo pipefail
H=$(cd "$(dirname "$0")"; pwd); R=${ROOT:-$(cd "$H/../../../../.."; pwd)}; E=${1:-$H/out_hidd}; mkdir -p $E
export PATH=/home/ubuntu/.local/opentallas-tools/bin:$PATH
TB=${TB:-$H/tb_vp_hidd.sv}; VP=${VP:-$R/rtl/dsrom_sys/s81_dv/slice/ot_s81sl_vp.sv}
grep -v 'ot_s81sl_vp.sv' $R/rtl/dsrom_sys/s81_dv/slice/test/leaf_bench.f | grep -E '^rtl/(lib|hdc|proto)/' | sed "s#^#$R/#" > $E/deps.f
echo "$R/physical/asap7_memory_macros_v2/ot_sram_1r1w_512x128_m4_r0c0/ot_sram_1r1w_512x128_m4_r0c0.v" >> $E/deps.f
{ grep -v "ot_dsrom_su_hcpost_lane_pr.sv" $E/deps.f; echo "$H/lane_stub_vp_hidd.sv"; } > $E/deps_stub.f
run(){ local n=$1 expect=$2; shift 2; local D=$E/$n; mkdir -p $D
  local DF=$E/deps.f; if [ "${n#real_}" = "$n" ]; then DF=$E/deps_stub.f; fi   # matrix cases: lane stub; real_*: the real lane
  nice verilator --binary --timing -j ${J:-4} -O1 -Wno-fatal -Wno-WIDTH -Wno-MULTIDRIVEN -Wno-UNOPTFLAT -Wno-lint -Wno-style \
     ${BASEDEF:-} "$@" --x-initial unique --x-assign unique -f $DF --top-module tb --Mdir $D/obj -o tb $TB $VP > $D/build.log 2>&1 \
     || { echo "$n BUILD_FAIL $(grep -m3 -i error $D/build.log)"; echo "$n $expect BUILD_FAIL WRONG"; return; }
  for seed in ${SEEDS:-1}; do $D/obj/tb +verilator+rand+reset+0 +verilator+seed+$seed > $D/run_s$seed.log 2>&1; rc=$?
    got=$(grep -ho 'VP_HIDD_RESULT [A-Z]*' $D/run_s$seed.log | awk '{print $2}'); v=WRONG; [ "$got" = "$expect" ] && v=ok
    echo "$n seed=$seed expect=$expect got=${got:-none} $v rc=$rc $(grep -h VP_HIDD_RESULT $D/run_s$seed.log | sed 's/.*checks/checks/')"; done
  rm -rf $D/obj; }
{
for c in ${CASES:-real_plan real_mut plan plan_dense d0 d1 d2g2 d3g2 d3g3 g2 g8 g16g1 cfx0 sr0 hqx2 rstpulse mut mut_d0}; do case $c in
  real_plan)  run real_plan PASS -DNCYC=20000 ;;
  real_mut)   run real_mut FAIL -DNCYC=20000 -DOT_S81SL_VP_MUT_HIDD ;;
  plan)       SEEDS="1 2 3" run plan PASS ;;
  plan_dense) SEEDS="1 2"   run plan_dense PASS -DDENSE=1 ;;
  d0)         run d0 PASS -DCSHID=0 ;;
  d1)         run d1 PASS -DCSHID=1 ;;
  d2g2)       run d2g2 PASS -DCSHID=2 -DCSHIGS=2 -DCSHOD=2 -DCSHOGS=2 ;;
  d3g2)       run d3g2 PASS -DCSHID=3 -DCSHIGS=2 ;;
  d3g3)       SEEDS="1 2" run d3g3 PASS -DCSHID=3 -DCSHIGS=3 ;;
  g2)         run g2 PASS -DCSHID=3 -DCSHIGS=2 -DCSHG=2 ;;
  g8)         run g8 PASS -DCSHID=3 -DCSHIGS=2 -DCSHG=8 ;;
  g16g1)      run g16g1 PASS -DCSHID=2 -DCSHIGS=1 -DCSHG=16 ;;
  cfx0)       run cfx0 PASS -DCFXV=0 ;;
  sr0)        run sr0 PASS -DSRV=0 -DCFXV=0 ;;
  hqx2)       GAP="" run hqx2 PASS -DHQXV=2 -DGAPMIN=48 ;;
  rstpulse)   SEEDS="1 2" run rstpulse PASS -DRSTPULSE ;;
  mut)        run mut FAIL -DOT_S81SL_VP_MUT_HIDD ;;
  mut_d0)     run mut_d0 FAIL -DCSHID=0 -DOT_S81SL_VP_MUT_HIDD ;;
esac; done
} 2>&1 | tee $E/summary.log
if grep -qE 'WRONG|BUILD_FAIL' $E/summary.log; then echo "VP_HIDD_BENCH FAIL"; exit 1; fi
echo "VP_HIDD_BENCH PASS"
