#!/bin/bash
set -eu
k=/dev/shm/CODEX-C/hier_parent
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$k:/work" -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 place
'
