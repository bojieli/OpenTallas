#!/bin/bash
set -euo pipefail
k=$(realpath "$1")
p=$(cd "$(dirname "$0")" && pwd)
docker run --rm --network none --cpus 12 --memory 48g -v "$k:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -lc '
set -e
source /OpenROAD-flow-scripts/env.sh >/dev/null
M=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12)
"${M[@]}" do-3_5_place_dp
"${M[@]}" do-3_place
"${M[@]}" do-cts
OT_VCLK_CORNER=ff "${M[@]}" do-5_1_grt HOLD_SLACK_MARGIN=15'
bash "$p/route_slow.sh" "$k"
