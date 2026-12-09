#!/bin/bash
# ex13run.sh (epyc9, unit kvpv-ex13): PV example on ASAP7+4: synth..place..cts, GRT at M9 (opened channel); route at M9 if the
# global route's total overflow < 1000, else GRT+route again at M11 (OWNER: M10/M11 only after an M9 physical fix failed).
H=${2:-epyc9}; W=/srv/opentallas-scratch2/claude/KV-PV; D=$W/${1:-ex13}; t=kv3_pv_v12e; K=$D/$t; export OT_LANE=KV-PV
rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current); runner=$D/run_kit.sh; cd $D
say() { echo "EX13 $(date -Is): $*"; echo "$*" >> $D/STATE; }
heavy() { # KITDIR MEM THREADS GOAL RUNNER
  local k=$1 mem=$2 th=$3 goal=$4 run=$5 o=$1/otw.out rc
  while :; do
    python3 -I $rt/tools/fleet/ot-run --mem $mem --threads $th --dir $k --hosts $H --no-spill -- env OT_STAGE=1 OT_LAYOUT_RENDER=0 bash $run $k $goal $mem $th 2>&1 | tee $o; rc=${PIPESTATUS[0]}
    grep -aqE "NOT RUN: every requested host|NOT-RUN every requested host" $o || return $rc
    sleep 600
  done; }
res() { # KITDIR STAGE : stage-1 runner + .resume_from (the runner's kit_resume makes resume.json itself)
  rm -f $1/resume.json $1/.kwrs_done.*
  python3 -I $rt/tools/autopilot/stage1_resume.py $1 --from $2 --runner $runner --mem 64 --threads 16; }
has() { ls $K/run/results/asap7/*/base/$1 >/dev/null 2>&1; }
ovf() { grep -a "^Total " $1/run/logs/asap7/*/base/5_1_grt*.log 2>/dev/null | tail -1 | awk '{print $NF}'; }
if ! has 4_cts.odb; then
  if ! has 3_place.odb; then rm -f $K/resume.json; heavy $K 32 8 place $runner; has 3_place.odb || { say FAIL-PLACE; exit 1; }; fi
  say PLACE-DONE
  # early M9 verdict on the placed database (clock not yet built), beside CTS
  P=$D/probe3/$t
  img=$(cat $D/orfs_image)
  ( if [ ! -f $P/.copied ]; then mkdir -p $P; (cd $K && tar -cf - --exclude=./run/reports --exclude=./run/objects --exclude='./run/results/*/*/base/1_*' --exclude='./run/results/*/*/base/2_*' --exclude='./run/results/*/*/base/3_1*' --exclude='./run/results/*/*/base/3_2*' --exclude='./run/results/*/*/base/3_3*' --exclude='./run/results/*/*/base/3_4*' --exclude='./run/results/*/*/base/3_5*' --exclude='./run/results/*/*/base/4_*' .) | tar -C $P -xf -; R=$(ls -d $P/run/results/asap7/*/base); cp -p $R/3_place.odb $R/4_cts.odb; cp -p $R/3_place.sdc $R/4_cts.sdc; touch $P/.copied; fi
    python3 -I $rt/tools/fleet/ot-run --mem 40 --threads 8 --dir $P --hosts $H --no-spill -- docker run --rm -e OT_STAGE=1 -v $P:/work $img bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow; make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8 do-5_1_grt > /work/probe_grt.log 2>&1; rc=\$?; chown -R $(id -u):$(id -g) /work/run /work/probe_grt.log; exit \$rc"
    o=$(ovf $P); echo "PROBE-M9 rc=$? total_overflow=${o:-none}" >> $D/STATE ) > $D/probe2.log 2>&1 &
  heavy $K 32 8 cts $runner; has 4_cts.odb || { say FAIL-CTS; wait; exit 1; }
fi
say CTS-DONE
res $K grt m9 || { say FAIL-RESUME; exit 1; }
heavy $K 40 8 grt $D/run_kit_stage1.sh
o=$(ovf $K); say "GRT-M9 overflow=${o:-none}"
if [ -z "$o" ] || [ "$o" -ge 1000 ]; then
  mkdir -p $D/m9_grt_record; cp $K/run/logs/asap7/*/base/5_1_grt*.log $K/run/reports/asap7/*/base/congestion*.rpt $D/m9_grt_record/ 2>/dev/null
  R=$(ls -d $K/run/results/asap7/*/base); for f in $R/5_1_grt*; do mv $f $D/m9_grt_record/; done; rm -f $K/.kwrs_done.*
  cp -p $K/config.mk $D/config.m9; sed -i 's/^export MAX_ROUTING_LAYER = M9$/export MAX_ROUTING_LAYER = M11/' $K/config.mk; touch -r $D/config.m9 $K/config.mk; say "M9 failed: retry at M11"
  res $K grt m11 || { say FAIL-RESUME; exit 1; }
  heavy $K 40 8 grt $D/run_kit_stage1.sh
  o=$(ovf $K); say "GRT-M11 overflow=${o:-none}"
  has 5_1_grt.odb && [ -n "$o" ] && [ "$o" -lt 1000 ] || { say "HOLD: M11 global route also over; needs the larger outline (KV-AREA)"; exec sleep 864000; }
fi
res $K route final || { say FAIL-RESUME; exit 1; }
heavy $K 64 16 route $D/run_kit_stage1.sh; say "ROUTE-CHAIN-ENDED rc=$?"
mkdir -p $K/stage1; cp $K/STACK13_PROVISIONAL.txt $K/stage1/
for l in $K/run/results/asap7/*/base/$t.lef; do [ -f $l ] && python3 -I $W/S13/stack13.py fixlef --kit $K --taps $K/s13_taps.txt $l; done
