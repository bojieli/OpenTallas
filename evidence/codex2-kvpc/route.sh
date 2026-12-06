#!/bin/bash
set -eu
image=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD:/work" -v "$PWD/../wt/evidence/codex2-kvpc:/scripts:ro" "$image" bash -c '
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -eu
cd /OpenROAD-flow-scripts/flow
for target in do-5_1_grt do-5_2_route do-5_3_fillcell do-5_route do-5_route.sdc do-finish; do
    make --no-print-directory DESIGN_CONFIG=/scripts/route.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 "$target"
done'
