#!/bin/bash
set -eu
k=/dev/shm/CODEX-C/hier_tiles
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$k:/work" -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
openroad -no_init -exit /work/manual_floorplan.tcl > /work/manual.log
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8 GLOBAL_PLACEMENT_ARGS="-bin_grid_count 256 -initial_place_max_iter 4" place
'
