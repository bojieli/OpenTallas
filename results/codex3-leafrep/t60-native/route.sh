#!/bin/bash
set -euo pipefail
base=asap7/dp_ot_s81sl_leaf__t60/base
sha1sum "$PWD/kit/run/results/$base"/5_1_grt.{odb,sdc} > seed.sha1
read -r odb ignored < seed.sha1
sdc=$(awk 'NR==2 {print $1}' seed.sha1)
[[ $odb == 1d5a31f29f927159c65c* && $sdc == b8dce4c3ea7b11d680db* ]]
sha256sum "$PWD/kit/run/results/$base"/5_1_grt.{odb,sdc} > seed.sha256
docker run --rm --user "$(id -u):$(id -g)" --cpus 12 -e HOME=/tmp -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12 do-5_2_route' > route.log 2>&1
