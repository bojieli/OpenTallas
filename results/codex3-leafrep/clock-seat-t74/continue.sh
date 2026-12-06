#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
arm=$PWD
base=asap7/dp_ot_s81sl_leaf__t74/base
stage() {
    local name=$1 memory=$2 threads=$3
    ot-run --mem "$memory" --threads "$threads" --hosts epyc10 --dir "$arm" --         env KIT="$arm/kit" THREADS="$threads" bash "$arm/evidence/job.sh" "$name" > "$name.otrun.log" 2>&1
}
while ! grep -Eq '^ot-run: (RAN on|NOT RUN)' reroute.otrun.log; do sleep 20; done
grep -q '^ot-run: RAN on .*exit 0$' reroute.otrun.log
bash "$arm/stage1-tools/export.sh" "$arm" "$base" epyc10 > stage1.watch.log 2>&1
stage finish 64 12
ot-run --mem 8 --threads 1 --hosts epyc10 --dir "$arm" --     python3 "$arm/audit_routed_clock.py" "$arm/kit/run/results/$base/6_final.def" "$arm/kit/plan_pins.json" > clock_def.otrun.log 2>&1
stage fresh 48 8 &
ot-run --mem 32 --threads 4 --hosts epyc10 --dir "$arm" --     bash "$arm/evidence/packed_scan.sh" > short.otrun.log 2>&1 &
stage abstract 48 8 &
status=0
stage timing 64 8 || status=$?
if [[ $status -le 1 ]]; then
    ot-run --mem 8 --threads 1 --hosts epyc10 --dir "$arm" --         python3 "$arm/stage2.py" "$arm" > stage2.otrun.log 2>&1
    stage merged 64 8
fi
wait
