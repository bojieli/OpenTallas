#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
while ! grep -Eq '^ot-run: (RAN on|NOT RUN)' reroute.otrun.log; do sleep 30; done
grep -Eq '^ot-run: RAN on .*exit 0$' reroute.otrun.log
base=asap7/dp_ot_s81sl_leaf__t74/base
mkdir connection-audit
ot-run --mem 16 --threads 2 --hosts epyc10 --dir "$PWD" -- docker run --rm --user "$(id -u):$(id -g)" --cpus 2 -v "$PWD/original:/seed:ro" -v "$PWD/kit/run/results/$base:/results:ro" -v "$PWD:/job:ro" -v "$PWD/connection-audit:/out" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 2 -python -exit /job/clock_connections.py > clock_connections.otrun.log 2>&1
exec bash deliver_per_arm.sh
