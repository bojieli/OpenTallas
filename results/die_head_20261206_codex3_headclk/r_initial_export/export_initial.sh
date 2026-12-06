#!/bin/bash
set -euo pipefail
D=/srv/opentallas-scratch2/claude/CODEX3-HEADCLK
base=run/results/asap7/dp_hd_lep0N/base
src=$D/r_large_worker/route_input_receipt/5_1_grt.odb
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$src:/input.odb:ro" -v "$PWD/kit/$base:/out" \
  -v "$PWD/restore_native.py:/code/restore_native.py:ro" openroad/orfs:asap7lock bash -c \
  'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /code/restore_native.py'
run_orfs() {
  docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/work \
    -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
exec make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12 "$@"
' bash "$@"
}
run_orfs do-5_2_route DETAILED_ROUTE_END_ITERATION=0 SKIP_ANTENNA_REPAIR_POST_DRT=1
bash stage1.sh kit routed_export
run_orfs do-5_3_fillcell do-5_route
run_orfs do-finish
