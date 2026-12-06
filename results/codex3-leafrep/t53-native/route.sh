#!/bin/bash
set -euo pipefail
base=asap7/dp_ot_s81sl_leaf__t53__clb66fa5cb/base
sha256sum "$PWD/kit/run/results/$base"/5_1_grt.{odb,sdc} > seed.sha256
docker run --rm --user "$(id -u):$(id -g)" --cpus 12 -e HOME=/tmp -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12 do-5_2_route' > route.log 2>&1
