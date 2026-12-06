#!/bin/bash
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
cd /OpenROAD-flow-scripts/flow
r=/work/run/results/asap7/dp_kv3_pv_v2/base
l=/work/run/logs/asap7/dp_kv3_pv_v2/base
for f in /out/views/*/*.lef; do python3 -I /work/view_eol_rule.py check "$f"; done
openroad -no_init -threads 8 -exit -python /out/rebind.py
cp -r scripts /tmp/kvpv-flow-scripts
python3 -I /work/orfs_hold_mm.py /tmp/kvpv-flow-scripts --metrics-only
export OT_VCLK_CORNER=ff
if make DESIGN_CONFIG=/out/full.mk WORK_HOME=/work/run SCRIPTS_DIR=/tmp/kvpv-flow-scripts FLOW_VARIANT=base NUM_CORES=16 do-grt CORNER=BC CORNERS=bc HOLD_SLACK_MARGIN=20; then
 :
else
 rc=$?
 for glog in "$l/5_1_grt.log" "$l/5_1_grt.tmp.log"; do
  if [ -r "$glog" ]; then
   python3 -I /out/failed_signal.py "$glog" > /out/failed_signal.json || true
   break
  fi
 done
 exit "$rc"
fi
python3 -I /out/source/full_signal.py "$l/5_1_grt.log" > /out/full_signal.json
test -s /out/full_signal_ranges.json
test -s "$r/5_1_grt.odb"
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run SCRIPTS_DIR=/tmp/kvpv-flow-scripts FLOW_VARIANT=base NUM_CORES=16 do-route
test -s "$l/5_2_route.json"
