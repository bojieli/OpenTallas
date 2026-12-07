#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
base=asap7/dp_ot_s81sl_leaf__t74/base
sha256sum "kit/run/results/$base/"5_1_grt.{odb,sdc} > retry-input.sha256
docker run --rm --user "$(id -u):$(id -g)" --cpus 8 -e HOME=/tmp -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8 do-5_2_route' > route.log 2>&1
test -s "kit/run/results/$base/5_2_route.odb"
test -s "kit/run/logs/$base/5_2_route.json"
