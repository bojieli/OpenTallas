#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
arm=$PWD
base=asap7/dp_ot_s81sl_leaf__t74/base
until grep -Eq '^ot-run: (RAN on|NOT RUN|OT-RUN-CANCEL)' reroute.otrun.log; do sleep 35; done
test -s "kit/run/results/$base/5_2_route.odb"
test -s "kit/run/logs/$base/5_2_route.json"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
ot-run --mem 16 --threads 2 --hosts epyc8 --dir "$arm" -- bash "$arm/verify-fixed-after.sh" > fixed-after.otrun.log 2>&1
