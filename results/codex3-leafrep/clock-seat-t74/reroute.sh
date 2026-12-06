#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
base=asap7/dp_ot_s81sl_leaf__t74/base
src=$(dirname "$PWD")/frozen-t74
kit=$PWD/kit
image=openroad/orfs:asap7lock
if [[ ! -d "$kit" ]]; then
    mkdir -p "$kit/run/results/$base" "$kit/run/logs/$base"
    rsync -a --exclude /run --link-dest "$src/kit" "$src/kit/" "$kit/"
    ln "$src/kit/run/results/$base/5_1_grt.sdc" "$kit/run/results/$base/"
fi
if [[ ! -d original ]]; then
    mkdir original
    ln "$src/kit/run/results/$base/5_2_route.odb" original/
fi
threads=12
common=(docker run --rm --user "$(id -u):$(id -g)" --cpus "$threads" -e HOME=/tmp -v "$kit:/work" -v "$PWD:/runlane:ro" -w /OpenROAD-flow-scripts/flow)
"${common[@]}" -v "$PWD/original:/seed:ro" -v "$kit/run/results/$base:/out" "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 12 -no_init -exit /runlane/seat.tcl' > prepare_route.log 2>&1
"${common[@]}" "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12 do-5_2_route' > route.log 2>&1
python3 - "$kit/run/logs/$base/5_2_route.json" <<'PY'
import json
import sys
with open(sys.argv[1]) as f:
    r=json.load(f)
print("router DRC",r["detailedroute__route__drc_errors"])
print("antenna nets",r["detailedroute__antenna__violating__nets"])
PY
