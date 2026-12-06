#!/bin/bash
set -euo pipefail
base=run/results/asap7/dp_hd_lep0N/base
test -s "route_input_receipt/source_5_1_grt.odb"
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$PWD/route_input_receipt/source_5_1_grt.odb:/input.odb:ro" -v "$PWD/kit/$base:/out" \
  -v "$PWD/phase_grid.py:/code/phase_grid.py:ro" openroad/orfs:asap7lock bash -c \
  'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /code/phase_grid.py'
docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/work \
  -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
M=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12)
"${M[@]}" do-5_2_route
"${M[@]}" do-5_3_fillcell do-5_route
"${M[@]}" do-finish
'
