#!/bin/bash
# frame_station_stage_bench.sh prep|seam <name>|lock <name> <outdir> (cwd = repo root; heavy modes via ot-run, ~8-16 GB)
# TIMING-FUNDAMENTAL 12-03: exactness of frame_band_plan.py --station-stage u_t0 on the col_h9 banded frame.
#   prep         bench twins (plan contents + bench top): base (option off), stg (option on, with its flat twin schedule),
#                mutants xaonly (only u_t0.xa) and nopay (xa / xb / cc without the x2 payload); lock-step testbenches
#   seam <n>     tools/s81_dv/frame_seam_bench.sh (framed K-split q programme, compiler calendar, seam observer):
#                base (committed schedule, must PASS)   stg (twin schedule, must PASS)
#                stale (stg RTL, committed schedule, must FAIL)   xaonly / nopay (twin schedule)
#   lock <n>     random-column-word lock-step of twin <n> against base, every element pin shifted by the recorded delta:
#                stg must PASS; xaonly / nopay must FAIL
# MUT_DROP="inst.port ..." (default unset): prep also writes mutants drop_<inst>_<port> = the stage on every member of the
#   column word but that one (lock drop_... must FAIL)
set -u
MODE=$1
if [ $MODE = prep ]; then O=$2; else N=$2; O=$3; fi
M=${MASTER:-col_h9}; F=rtl/dsrom_sys/s81_dv/frame_lp/plan
TD=${TWIN_DIR:-results/arch/s81_station_stage_1203/col_h9_t0/bench}
# BASE calendar = the unstaged frame's schedule re-extracted on the same RTL (frame_station_stage.py twin)
export PYTHONDONTWRITEBYTECODE=1
CMT=$TD/twin/${M}_base_schedule.json
if [ $MODE = prep ]; then
  mkdir -p $O $TD
  python3 tools/s81_dv/frame_band_plan.py --master $M --from $F/${M}_l4_lp_plan.sv --station-stage ${STATIONS:-u_t0} --twin-dir $TD/twin \
    --out $O/stg_plan.sv --map $O/map.json || exit 1
  cp $O/map.json $TD/map.json
  python3 tools/s81_dv/frame_station_stage.py mutant --from $F/${M}_l4_lp_plan.sv --ports ${MUT_ONE:-u_t0.xa} --out $O/xaonly_plan.sv || exit 1
  python3 tools/s81_dv/frame_station_stage.py mutant --from $F/${M}_l4_lp_plan.sv --ports ${MUT_NOPAY:-u_t0.xa,u_t0.xb,u_t0.cc} --out $O/nopay_plan.sv || exit 1
  cat $F/${M}_l4_lp_plan.sv $F/${M}_l4_lp_plan_btop.sv > $O/base.sv
  for v in stg xaonly nopay; do cat $O/${v}_plan.sv $F/${M}_l4_lp_plan_btop.sv > $O/$v.sv; done
  for v in stg xaonly nopay; do
    python3 tools/s81_dv/frame_station_stage.py lockstep --base $O/base.sv --map $O/map.json --out-tb $O/tb_$v.sv --out-base $O/base_renamed.sv || exit 1
  done
  for q in ${MUT_DROP:-}; do
    n=drop_${q//./_}
    p=$(python3 -c "import json,sys;m=json.load(open(sys.argv[1]));print(','.join(sorted({e['station']+'.'+e['port'] for e in m['plan_edits']}-{sys.argv[2]})))" $O/map.json $q) || exit 1
    python3 tools/s81_dv/frame_station_stage.py mutant --master $M --from $F/${M}_l4_lp_plan.sv --ports $p --out $O/${n}_plan.sv || exit 1
    cat $O/${n}_plan.sv $F/${M}_l4_lp_plan_btop.sv > $O/$n.sv
    python3 tools/s81_dv/frame_station_stage.py lockstep --base $O/base.sv --map $O/map.json --out-tb $O/tb_$n.sv --out-base $O/base_renamed.sv || exit 1
  done
  python3 tools/s81_dv/frame_bench.py gen --master $M --out $O/vec --seed 1 --plan --nseg 4 --K 2048 --land-e 2 \
    --frame-schedule $CMT --cycles 3000 > $O/gen.log 2>&1 || { echo VEC_FAIL; tail -3 $O/gen.log; exit 1; }
  echo PREP_DONE
  exit 0
fi
S1=$TD/twin/${M}_schedule.json
if [ $MODE = seam ]; then
  case $N in base) TW=$O/base.sv; SC=$CMT ;; stg) TW=$O/stg.sv; SC=$S1 ;; stale) TW=$O/stg.sv; SC=$CMT ;;
             xaonly|nopay) TW=$O/$N.sv; SC=$S1 ;; *) exit 3 ;; esac
  TWIN=$TW FRAME_SCHED=$SC XO_LAT=2 MUTS=base J=${J:-8} bash tools/s81_dv/frame_seam_bench.sh $O/seam_$N ${M#col_} > $O/seam_$N.log 2>&1
  rc=$?; grep -h '^SEAM_BENCH' $O/seam_$N.log; echo "SEAM_EXIT $N $rc"; exit 0
fi
if [ $MODE = lock ]; then
  V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
  B=$O/lock_$N; mkdir -p $B
  FR=rtl/dsrom_sys/s81_dv/frame_lp
  $V --binary --timing -O1 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-lint -Wno-style -Wno-MULTIDRIVEN -DLK=2 \
    -DDSFD_PQ_STATIC_X2 -DDSFD_PQ_HAS_BF_X2 --top-module tb_s81_station_stage -Mdir $B/obj -f tools/s81_dv/frame_bench.f \
    $O/$N.sv $O/base_renamed.sv rtl/dsrom_sys/s81_dv/land/dsfd_cfifo_crs4.sv rtl/dsrom_sys/s81_dv/land/ot_s81_land.sv \
    rtl/common/landed_parent/ot_pl_land.sv rtl/common/landed_parent/ot_pl_land_field_copies.sv \
    rtl/common/landed_parent/ot_pl_land_reset_forest.sv rtl/lib/ot_reset_sync.sv rtl/common/landed_parent/ot_pl_seam.sv \
    rtl/dsrom_sys/s81_dv/frame/dsfd_rly_frame_exact.sv $O/tb_$N.sv \
    --build-jobs ${J:-8} -MAKEFLAGS "OPT_FAST=-O1 OPT_SLOW=-O0 OPT_GLOBAL=-O0" > $B/build.log 2>&1 \
    || { echo "BUILD_FAILED $N"; grep -m8 %Error $B/build.log; tail -5 $B/build.log; exit 3; }
  $B/obj/Vtb_s81_station_stage $(cat $O/vec/ARGS) +HOP_N=${HOP_N:-1500} > $B/run.log 2>&1
  grep -h -E '^STAGE_LOCKSTEP|^STAGE_MISMATCH|^STAGE_PIN' $B/run.log | head -80 > $B/summary.log
  grep -h '^STAGE_LOCKSTEP' $B/run.log || { echo NO_RESULT; tail -5 $B/run.log; exit 3; }
  exit 0
fi
