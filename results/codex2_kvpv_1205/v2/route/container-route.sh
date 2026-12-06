#!/bin/bash
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
cd /OpenROAD-flow-scripts/flow
r=/work/run/results/asap7/dp_kv3_pv_v2/base
l=/work/run/logs/asap7/dp_kv3_pv_v2/base
mkdir -p "$l" /work/run/reports/asap7/dp_kv3_pv_v2/base /work/run/objects/asap7/dp_kv3_pv_v2/base
for f in /out/views/*/*.lef; do python3 -I /work/view_eol_rule.py check "$f"; done
openroad -no_init -threads 8 -exit -python /out/rebind.py
for f in /out/views/*/*.lef; do cp "$f" "/work/macros/$(basename "$f").new"; mv "/work/macros/$(basename "$f").new" "/work/macros/$(basename "$f")"; done
cp -r scripts /tmp/kvpv-flow-scripts
python3 -I /work/orfs_hold_mm.py /tmp/kvpv-flow-scripts --metrics-only
export OT_VCLK_CORNER=ff
make DESIGN_CONFIG=/work/exact_ff.mk WORK_HOME=/work/run SCRIPTS_DIR=/tmp/kvpv-flow-scripts FLOW_VARIANT=base NUM_CORES=16 do-grt CORNER=BC CORNERS=bc HOLD_SLACK_MARGIN=20
python3 -I - "$l/5_1_grt.log" <<'PY'
import re,sys
lines=open(sys.argv[1]).read().splitlines()
tables=[s for s in lines if re.match(r'^Total\s+\d+\s+\d+\s+[.\d]+%\s+\d+\s*/\s*\d+\s*/\s*\d+\s*$',s)]
assert len(tables)>=2 and any('OT_GRT_CLOCK_FIRST done' in s for s in lines), tables
assert int(tables[1].rsplit('/',1)[1])==0,tables[1]
PY
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run SCRIPTS_DIR=/tmp/kvpv-flow-scripts FLOW_VARIANT=base NUM_CORES=16 do-route
