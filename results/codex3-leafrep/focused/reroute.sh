#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
base=asap7/dp_ot_s81sl_leaf__t74/base
image=openroad/orfs:asap7lock
threads=12
common=(docker run --rm --user "$(id -u):$(id -g)" --cpus "$threads" -e HOME=/tmp -v "$PWD/kit:/work" -v "$PWD:/runlane:ro" -w /OpenROAD-flow-scripts/flow)
"${common[@]}" -v "$PWD/original:/seed:ro" -v "$PWD/kit/run/results/$base:/out" "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 12 -no_init -exit /runlane/focus_guides.tcl' > prepare_route.log 2>&1
"${common[@]}" "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12 do-5_2_route' > route.log 2>&1
python3 - "kit/run/logs/$base/5_2_route.json" <<'PY'
import json, sys
r = json.load(open(sys.argv[1]))
print("router DRC", r["detailedroute__route__drc_errors"])
sys.exit(r["detailedroute__route__drc_errors"] != 0)
PY
