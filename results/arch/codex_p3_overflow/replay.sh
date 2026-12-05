#!/usr/bin/env bash
set -eu
cd /dev/shm/CODEX-X
seed=$(cat seed)
docker run --rm --network none --cpus=16 -v "$seed:/source:ro" -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock-ot5 bash -lc '
source ../env.sh >/dev/null 2>&1
set -e
args=(WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16)
bash /work/grt183_make.sh make "${args[@]}" DESIGN_CONFIG=/work/macro_ff_repair.mk do-grt
bash /work/grt183_make.sh make "${args[@]}" DESIGN_CONFIG=/work/config.mk do-5_2_route do-5_3_fillcell do-5_route do-5_route.sdc do-finish
' > route.log 2>&1
