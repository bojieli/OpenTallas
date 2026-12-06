#!/usr/bin/env bash
set -euo pipefail

image=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock-ot6)
printf 'Patched ORFS image %s\n' "$image"
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -e OT_DRT_TOP_WRONGWAY=1 \
    -v "$PWD:/work" "$image" bash -c '
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -eu
cd /OpenROAD-flow-scripts/flow
for target in do-5_2_route do-5_3_fillcell do-5_route do-5_route.sdc do-finish; do
    make --no-print-directory DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 "$target"
done'
