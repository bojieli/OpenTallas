#!/bin/bash
set -euo pipefail
D=/srv/opentallas-scratch2/claude/CODEX3-HEADCLK
base=run/results/asap7/dp_hd_lep0N/base
source="$D/r_cugr_ff/kit/$base/5_1_grt.odb"
test -s "$source"
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$source:/input.odb:ro" -v "$PWD/kit/$base:/out" \
  -v "$PWD/larger_workers.py:/code/larger_workers.py:ro" openroad/orfs:asap7lock bash -c \
  'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /code/larger_workers.py'
docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/work \
  -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c '
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
M=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=4)
"${M[@]}" do-5_2_route
"${M[@]}" do-5_3_fillcell do-5_route
"${M[@]}" do-finish
'
