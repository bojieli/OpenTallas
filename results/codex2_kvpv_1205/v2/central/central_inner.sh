#!/bin/bash
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
cd /OpenROAD-flow-scripts/flow
r=/work/run/results/asap7/dp_kv3_pv_v2/base
l=/work/run/logs/asap7/dp_kv3_pv_v2/base
mkdir -p "$l" /work/run/reports/asap7/dp_kv3_pv_v2/base /work/run/objects/asap7/dp_kv3_pv_v2/base
cp -r scripts /tmp/kvpv-central-scripts
python3 -I /work/orfs_hold_mm.py /tmp/kvpv-central-scripts --metrics-only
export OT_VCLK_CORNER=ff
if make DESIGN_CONFIG=/out/central_ff.mk WORK_HOME=/work/run SCRIPTS_DIR=/tmp/kvpv-central-scripts FLOW_VARIANT=base NUM_CORES=16 do-grt CORNER=BC CORNERS=bc HOLD_SLACK_MARGIN=20; then
 :
else
 rc=$?
 for f in "$l/5_1_grt.log" "$l/5_1_grt.tmp.log"; do
  if test -r "$f"; then python3 -I /out/failed_signal.py "$f" > /out/failed_signal.json || true; break; fi
 done
 exit "$rc"
fi
python3 -I /out/source/full_signal.py "$l/5_1_grt.log" > /out/full_signal.json
test -s "$r/5_1_grt.odb"
INPUT_ODB="$r/5_1_grt.odb" STAGE_NAME=central_grt openroad -no_init -threads 4 -exit /out/pg_census.tcl
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run SCRIPTS_DIR=/tmp/kvpv-central-scripts FLOW_VARIANT=base NUM_CORES=16 do-route
test -s "$l/5_2_route.json"
INPUT_ODB="$r/5_2_route.odb" STAGE_NAME=central_route openroad -no_init -threads 4 -exit /out/pg_census.tcl
