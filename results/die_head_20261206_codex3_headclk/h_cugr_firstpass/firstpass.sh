#!/bin/bash
set -euo pipefail
sha256sum --quiet -c input.sha256
run_orfs() {
  docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/work \
    -e OT_VCLK_CORNER=ff -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
exec make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=20 "$@"
' bash "$@"
}
run_orfs do-5_2_route DETAILED_ROUTE_END_ITERATION=0 SKIP_ANTENNA_REPAIR_POST_DRT=1
run_orfs do-5_3_fillcell do-5_route
run_orfs do-finish
