#!/bin/bash
# kvrun.sh TYPE HOSTALIAS : one PV copy: synth..cts, global route, WAIT for $W/ROUTE_OK (PV example ROUTED), then detail route + export.
# The process stays alive while waiting, so the kit dir is held (owner rule 16).
t=$1; host=$2; W=/srv/opentallas-scratch2/claude/KV-PV; D=$W/s14c/$t; K=$D/$t; S=$W/S14c; export OT_LANE=KV-PV
rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current); runner=$D/run_kit.sh; cd $D
say() { echo "KVRUN $(date -Is) $t: $*"; }
otw() { # MEM THREADS GOAL RUNNER : heavy step; a fleet hold answers NOT RUN: wait and retry
  local mem=$1 th=$2 goal=$3 run=$4 o=$K/otw.out rc
  while :; do
    if [ $host = epyc14 ]; then /usr/local/bin/ot-heavy --mem $mem -- env OT_STAGE=1 OT_LAYOUT_RENDER=0 bash $run $K $goal $mem $th 2>&1 | tee $o; rc=${PIPESTATUS[0]}
    else python3 -I $rt/tools/fleet/ot-run --mem $mem --threads $th --dir $K --hosts $host --no-spill -- env OT_STAGE=1 OT_LAYOUT_RENDER=0 bash $run $K $goal $mem $th 2>&1 | tee $o; rc=${PIPESTATUS[0]}; fi
    grep -aqE "NOT RUN: every requested host|NOT-RUN every requested host" $o || return $rc
    sleep 600
  done; }
resume_from() { # grt | route
  python3 -I $rt/tools/autopilot/stage1_resume.py $K --from $1 --runner $runner --mem 64 --threads 16 || return 1
  python3 -I - $K/resume.json $1 <<'PY'
import json, sys
from pathlib import Path
p = Path(sys.argv[1]); s = sys.argv[2]; r = json.loads(p.read_text())
r.update(start=s, reused_steps=["synth", "floorplan", "place", "cts"] + (["grt"] if s == "route" else []), why="stack14 copy: %s resume" % s)
t = p.with_suffix(".tmp"); t.write_text(json.dumps(r) + "\n"); t.replace(p)
PY
}
has() { ls $K/run/results/asap7/*/base/$1 >/dev/null 2>&1; }
if ! has 5_1_grt.odb; then
  if ! has 4_cts.odb; then rm -f $K/resume.json; otw 24 4 cts $runner; has 4_cts.odb || { say "FAIL synth..cts"; echo FAIL-CTS > $K/KV_STATE; exit 1; }; fi
  say "4_cts.odb written"; echo CTS-DONE > $K/KV_STATE
  resume_from grt || { say "FAIL resume grt"; echo FAIL-RESUME > $K/KV_STATE; exit 1; }
  otw 40 8 grt $D/run_kit_stage1.sh; has 5_1_grt.odb || { say "FAIL global route"; echo FAIL-GRT > $K/KV_STATE; exit 1; }
fi
say "global route done"; echo GRT-DONE > $K/KV_STATE
until [ -f $W/ROUTE_OK ]; do sleep 300; done
echo ROUTING > $K/KV_STATE
resume_from route || { say "FAIL resume route"; echo FAIL-RESUME > $K/KV_STATE; exit 1; }
otw 64 16 route $D/run_kit_stage1.sh; say "route chain ended rc=$?"; echo ROUTE-ENDED > $K/KV_STATE
mkdir -p $K/stage1; cp $K/STACK14_PG_PROVISIONAL.txt $K/stage1/
for l in $K/run/results/asap7/*/base/$t.lef; do [ -f $l ] && python3 -I $S/stack14.py fixlef --kit $K --taps $K/s14_taps.txt $l; done
