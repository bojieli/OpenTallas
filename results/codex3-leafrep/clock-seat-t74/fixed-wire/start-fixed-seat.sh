#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
ot-run --mem 12 --threads 2 --hosts epyc8 --dir "$PWD" -- bash "$PWD/stage-fixed-seat.sh" > stage-fixed-seat.otrun.log 2>&1
: > reroute.otrun.log
nohup bash "$PWD/continue.sh" > continue.log 2>&1 </dev/null &
exec ot-run --mem 112 --threads 8 --hosts epyc8 --dir "$PWD" -- bash "$PWD/run-fixed-seat-native-drt.sh" > reroute.otrun.log 2>&1
