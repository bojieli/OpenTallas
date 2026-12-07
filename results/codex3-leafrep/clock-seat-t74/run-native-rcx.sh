#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
arm=$PWD
lane=$(dirname "$PWD")
origin=$lane/clock-seat-t74
base=asap7/dp_ot_s81sl_leaf__t74/base
while [[ ! -s $origin/stage1/manifest.json ]]; do
    if grep -Eq '^ot-run: (NOT RUN|RAN on .*exit [1-9][0-9]*)' "$origin/reroute.otrun.log"; then
        exit 1
    fi
    sleep 30
done
mkdir -p "kit/run/results/$base" "kit/run/logs/$base" evidence stage1
rsync -a --link-dest "$origin/kit" --exclude /run "$origin/kit/" "$PWD/kit/"
for filename in common.sh job.sh docker-nonroot; do ln "$origin/evidence/$filename" evidence/; done
for filename in stage2.py clock_sites.py audit_routed_clock.py; do ln "$origin/$filename" .; done
ln "$origin/stage1/manifest.json" stage1/
ln "$origin/stage1/5_2_route.odb" "kit/run/results/$base/5_2_route.odb"
ln "$origin/stage1/5_2_route.odb" "kit/run/results/$base/6_final.odb"
ln "$origin/stage1/routed.def" "kit/run/results/$base/6_final.def"
ln "$origin/stage1/routed.v" "kit/run/results/$base/6_final.v"
ln "$origin/stage1/constraint.sdc" "kit/run/results/$base/6_final.sdc"
ln "$origin/stage1/5_2_route.json" "kit/run/logs/$base/5_2_route.json"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
ot-run --mem 8 --threads 1 --hosts epyc13 --dir "$arm" --     python3 "$arm/audit_routed_clock.py" "$arm/kit/run/results/$base/6_final.def" "$arm/kit/plan_pins.json" > clock_def.otrun.log 2>&1
ot-run --mem 64 --threads 8 --hosts epyc13 --dir "$arm" -- bash "$arm/extract.sh" > extract.otrun.log 2>&1
rc=0
ot-run --mem 64 --threads 8 --hosts epyc13 --dir "$arm" --     env KIT="$arm/kit" THREADS=8 bash "$arm/evidence/job.sh" timing > timing.otrun.log 2>&1 || rc=$?
[[ $rc -le 1 ]]
ot-run --mem 8 --threads 1 --hosts epyc13 --dir "$arm" --     python3 "$arm/stage2.py" "$arm" > stage2.otrun.log 2>&1
