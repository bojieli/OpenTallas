#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lane=$(dirname "$PWD")
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
base=asap7/dp_ot_s81sl_leaf__t53__clb66fa5cb/base
while ! grep -Eq '^ot-run: (RAN on|NOT RUN)' reroute.otrun.log; do sleep 30; done
test -s "$PWD/kit/run/results/$base/5_2_route.odb"
while [[ ! -s stage1/manifest.json ]]; do
    if grep -Eq '^ot-run: (RAN on .*exit [1-9][0-9]*|NOT RUN)' stage1.otrun.log 2>/dev/null; then
        exit 1
    fi
    sleep 30
done
submit() {
    local stage=$1 mem=$2 threads=$3
    ot-run --mem "$mem" --threads "$threads" --hosts epyc8 --dir "$PWD" -- \
        env JOB_BASE="$base" KIT="$PWD/kit" THREADS="$threads" \
        bash "$lane/evidence/job.sh" "$stage" > "$stage.otrun.log" 2>&1
}
submit finish 64 12
ot-run --mem 8 --threads 1 --hosts epyc8 --dir "$PWD" -- \
    python3 "$lane/audit_routed_clock.py" "$PWD/kit/run/results/$base/6_final.def" "$PWD/kit/plan_pins.json" > clock_def.otrun.log 2>&1
submit timing 64 8
