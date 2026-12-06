#!/bin/bash
set -eo pipefail
test "$(id -u)" -ne 0
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
args=(WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 DESIGN_CONFIG=/work/config.mk)
make "${args[@]}" do-5_2_route
make "${args[@]}" do-5_3_fillcell do-5_route do-5_route.sdc
for target in do-6_1_fill do-6_1_fill.sdc do-6_report; do make "${args[@]}" "$target"; done
