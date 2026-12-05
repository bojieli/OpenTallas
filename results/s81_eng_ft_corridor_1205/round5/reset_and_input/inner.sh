#!/bin/bash
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
M=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8)
PLIBS=$("${M[@]}" print-BC_LIB_FILES |sed -n 's/^BC_LIB_FILES *[:=] *//p')
TLIBS=$("${M[@]}" print-TC_LIB_FILES |sed -n 's/^TC_LIB_FILES *[:=] *//p')
test -n "$PLIBS"
test -n "$TLIBS"
export PLIBS TLIBS
for key in OT_VCLK_TT OT_VCLK_FF OT_HOLD_IN_MIN OT_HOLD_OUT_MIN OT_TAP_WINDOW OT_PREGRT_HOLD_GUARD OT_PREGRT_HOLD_R2R_MARGIN LAYER_PARASITICS_FILE; do
 value=$(sed -n "s/^export $key = //p" /work/config.mk)
 test -n "$value"
 export "$key=$value"
done
export OT_PREGRT_HOLD_PORTS=vclk OT_PREGRT_OPEN_BEFORE=1
export ODB=/work/input.odb SDC=/work/input.sdc PLATFORM_DIR=/OpenROAD-flow-scripts/flow/platforms/asap7
openroad -threads 8 -no_splash -exit /work/tune.tcl > /work/tune.log 2>&1
test -s /work/tuned.odb
export ODB=/work/tuned.odb
openroad -threads 8 -no_splash -exit /work/pregrt_ff_hold.tcl > /work/port-repair.log 2>&1
