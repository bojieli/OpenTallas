#!/bin/bash
set -euo pipefail
docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/work \
  -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
M=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12)
"${M[@]}" do-5_2_route PRE_DETAIL_ROUTE_TCL=/work/phase_m1_pre_detail.tcl
"${M[@]}" do-5_3_fillcell do-5_route
"${M[@]}" do-finish
'
