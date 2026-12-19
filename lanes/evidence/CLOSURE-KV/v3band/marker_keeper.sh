#!/bin/bash
# CLOSURE-KV (form of KV-PV-REBUILD marker_keeper.sh): keep LAYER_PROBE (until GRT starts) and DO_NOT_COUNT (until the run ends) in the kit dir; gen wipes both.
# usage: marker_keeper.sh WORKDIR        (WORKDIR holds DO_NOT_COUNT and LAYER_PROBE; kit dir = WORKDIR/gen/kv3_pv_v3)
W=${1:?work dir}; g=$W/gen/kv3_pv_v3
for i in $(seq 1 25920); do
  grt=0; ls $g/run/logs/asap7/*/base/5_1_grt*.log >/dev/null 2>&1 && grt=1
  [ -d $g ] && [ $grt = 0 ] && [ ! -e $g/LAYER_PROBE ] && cp $W/LAYER_PROBE $g/LAYER_PROBE && echo "$(date -u +%FT%TZ) re-placed LAYER_PROBE"
  [ -d $g ] && [ ! -e $g/DO_NOT_COUNT ] && cp $W/DO_NOT_COUNT $g/DO_NOT_COUNT && echo "$(date -u +%FT%TZ) re-placed DO_NOT_COUNT"
  { [ -e $g/route_done ] || ls $g/FAIL_* >/dev/null 2>&1 || [ -e $g/NEXT_ITERATION.json ]; } && [ -e $g/DO_NOT_COUNT ] && { echo "$(date -u +%FT%TZ) run ended; DO_NOT_COUNT in place; exit"; exit 0; }
  sleep 10
done
