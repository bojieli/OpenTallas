#!/bin/bash
set -eu
kit=$(cd "${1:?kit}" && pwd)
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$kit:/work" -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 route
'
