#!/bin/bash
set -eu
kit=$(realpath "$1")
gds=/dev/shm/CODEX-C/hier_gds
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$kit:/work" -v "$gds:/hard:ro" -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
inputs=(/hard/*.gds)
test "${#inputs[@]}" = 7
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 "ADDITIONAL_GDS=${inputs[*]}" do-finish
'
r=$(echo "$kit"/run/results/asap7/*/base)
for f in 6_final.odb 6_final.def 6_final.spef; do test -s "$r/$f"; done
