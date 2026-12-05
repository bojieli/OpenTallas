#!/bin/bash
set -eu
k=/dev/shm/CODEX-C/hier_early
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$k:/work" -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
r=/work/run/results/asap7/codex_hier_early/base
build() { make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12 "$@"; }
build do-3_3_place_gp
build do-3_4_place_resized
build do-3_5_place_dp
test -e "$r/3_place.odb" || ln "$r/3_5_place_dp.odb" "$r/3_place.odb"
test -e "$r/3_place.sdc" || cp "$r/2_floorplan.sdc" "$r/3_place.sdc"
build do-4_1_cts
test -e "$r/4_cts.odb" || ln "$r/4_1_cts.odb" "$r/4_cts.odb"
test -e "$r/4_cts.sdc" || cp "$r/3_place.sdc" "$r/4_cts.sdc"
build do-5_1_grt
'
