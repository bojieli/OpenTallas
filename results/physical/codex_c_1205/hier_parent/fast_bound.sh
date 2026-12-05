#!/bin/bash
set -eu
k=/dev/shm/CODEX-C/hier_fast
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$k:/work" -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
for stage in do-3_3_place_gp do-3_4_place_resized do-3_5_place_dp do-4_1_cts; do
  make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8 "$stage"
done
'
