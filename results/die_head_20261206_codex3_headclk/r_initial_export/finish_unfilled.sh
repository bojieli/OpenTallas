#!/bin/bash
set -euo pipefail
path=kit/run/results/asap7/dp_hd_lep0N/base/5_route.odb
expected=$(awk '$2 == "routed.odb" { print $1 }' routed_input.sha256)
printf '%s  %s\n' "$expected" "$path" | sha256sum -c -
docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/work \
  -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
exec make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12 do-finish
'
