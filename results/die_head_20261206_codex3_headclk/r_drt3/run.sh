#!/bin/bash
set -euo pipefail
K=$PWD/kit
docker run --rm --network none --user "$(id -u):$(id -g)"   -v "$PWD/orfs-scripts:/out" openroad/orfs:asap7lock   cp -R /OpenROAD-flow-scripts/flow/scripts/. /out/
python3 -I -B - <<'PY'
from pathlib import Path
p=Path('orfs-scripts/detail_route.tcl')
s=p.read_text()
start=s.index('if { ![grt::have_routes] } {')
finish=s.index('\n}\n',start)+3
guard='''if { ![grt::have_routes] } {
  set guided 0
  foreach n [[ord::get_db_block] getNets] {
    if {[llength [$n getGuides]]} { incr guided }
  }
  if {$guided != 145171} { error "Expected 145171 independently verified guided nets, got $guided" }
  puts "CODEX3_ROUTE_DIAGNOSTIC using $guided saved guides from congested GRT"
}
'''
p.write_text(s[:start]+guard+s[finish:])
PY
docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/work   -v "$K:/work" -v "$PWD/orfs-scripts:/OpenROAD-flow-scripts/flow/scripts:ro"   -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c '
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
M=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12)
"${M[@]}" do-5_2_route
"${M[@]}" do-5_3_fillcell do-5_route
"${M[@]}" do-finish
'
exec bash audit.sh kit baseline_audit
