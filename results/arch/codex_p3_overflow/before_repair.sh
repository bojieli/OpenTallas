#!/bin/bash
set -eu
cd /dev/shm/CODEX-X/before-repair
seed=$(cat seed)
docker run --rm --network none --cpus=16 -v "$seed:/source:ro" -v "$PWD/../kit:/preroute:ro" -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock-ot5 bash -lc '
source ../env.sh >/dev/null 2>&1
set -e
openroad -threads 8 -exit /work/prepare.tcl
exec bash /work/grt183_make.sh make WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 DESIGN_CONFIG=/work/config.mk do-5_2_route do-5_3_fillcell do-5_route do-5_route.sdc do-finish
' > route.log 2>&1
