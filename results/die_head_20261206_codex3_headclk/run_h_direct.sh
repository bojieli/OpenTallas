#!/bin/bash
set -euo pipefail
K=$PWD/kit
mkdir -p orfs-scripts
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$PWD/orfs-scripts:/out" openroad/orfs:asap7lock \
  cp -R /OpenROAD-flow-scripts/flow/scripts/. /out/
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -e HOME=/work -e OT_VCLK_CORNER=ff -v "$K:/work" \
  -v "$PWD/orfs-scripts:/OpenROAD-flow-scripts/flow/scripts:ro" \
  -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
M=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12)
MF=("${M[@]}" DESIGN_CONFIG=/work/macro_ff_repair.mk)
margin=$("${MF[@]}" -s print-OT_HOLD_FF_MARGIN | sed -nE "s/^OT_HOLD_FF_MARGIN[[:space:]]*[:=][[:space:]]*//p")
test -n "$margin"
"${MF[@]}" do-5_1_grt CORNER=BC CORNERS=bc HOLD_SLACK_MARGIN="$margin"
"${M[@]}" do-5_2_route
"${M[@]}" do-5_3_fillcell do-5_route
"${M[@]}" do-finish
'
exec bash audit.sh kit baseline_audit
