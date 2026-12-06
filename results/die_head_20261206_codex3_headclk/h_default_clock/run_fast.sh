#!/bin/bash
set -euo pipefail
K=$PWD/kit
mkdir -p orfs-scripts
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$PWD/orfs-scripts:/out" openroad/orfs:asap7lock \
  cp -R /OpenROAD-flow-scripts/flow/scripts/. /out/
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -e HOME=/work -e OT_VCLK_CORNER=ff -v "$K:/work" \
  -v "$PWD/orfs-scripts:/OpenROAD-flow-scripts/flow/scripts:ro" \
  -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
M=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=10)
"${M[@]}" do-5_1_grt DESIGN_CONFIG=/work/macro_ff_repair.mk CORNER=BC CORNERS=bc \
  SKIP_INCREMENTAL_REPAIR=1 GLOBAL_ROUTE_USE_CUGR=0
"${M[@]}" do-5_2_route
"${M[@]}" do-5_3_fillcell do-5_route
"${M[@]}" do-finish
'
