#!/bin/bash
set -euo pipefail
cd "$1"
base=$2
r="$PWD/kit/run/results/$base"
j="$PWD/kit/run/logs/$base/5_2_route.json"
parent=$(cd "$(dirname "$0")" && pwd)
while ! grep -Eq '^ot-run: (RAN on|NOT RUN)' reroute.otrun.log; do sleep 30; done
test -s "$r/5_2_route.odb"
test -s "$j"
python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["detailedroute__route__drc_errors"])' "$j"
out="$PWD/stage1"
mkdir "$out"
ln "$r/5_2_route.odb" "$j" "$out"
for file in "$r/5_2_route.sdc" "$r/5_1_grt.sdc" kit/constraint.sdc; do
    if [[ -s $file ]]; then ln "$file" "$out"; fi
done
ln reroute.otrun.log "$out"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
ot-run --mem 16 --threads 2 --hosts "$3" --dir "$PWD" -- bash "$parent/write_views.sh" "$parent" "$out" > stage1.otrun.log 2>&1
