#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
base=asap7/dp_ot_s81sl_leaf__t74/base
image=openroad/orfs:asap7lock
docker run --rm --user "$(id -u):$(id -g)" --cpus 12 -e HOME=/tmp -v "$PWD/kit:/work" -v "$PWD:/runlane:ro" -w /OpenROAD-flow-scripts/flow "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 12 -no_init -metrics /work/run/logs/asap7/dp_ot_s81sl_leaf__t74/base/5_2_route.json -exit /runlane/direct_drt.tcl' > route.log 2>&1
python3 - "kit/run/logs/$base/5_2_route.json" <<'PY'
import json, sys
r = json.load(open(sys.argv[1]))
print("router DRC", r["detailedroute__route__drc_errors"], "antenna nets", r["detailedroute__antenna__violating__nets"])
sys.exit(bool(r["detailedroute__route__drc_errors"] or r["detailedroute__antenna__violating__nets"]))
PY
