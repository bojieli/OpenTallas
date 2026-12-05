#!/bin/bash
set -eu
k=$1 out=$2
cd "$out"
res=$(echo "$k"/run/results/asap7/*/base)
libs=$(echo /srv/opentallas-scratch2/claude/KV-GRID/kit_w6b/kv3*/signoff)
for c in tt ff; do
    l=$(python3 - "$libs/$c/libraries.json" <<'PY'
import json,sys
from pathlib import Path
print(" ".join(x["path"] for x in json.loads(Path(sys.argv[1]).read_text())["libraries"]))
PY
)
    for per in 833 1666; do
        sed -e "s/833.0000/$per.0000/g" -e "s/166.6000/$(awk -v t="$per" 'BEGIN{print t/5}')/g" "$k/constraint.sdc" > "$c.$per.sdc"
        cat > "$c.$per.tcl" <<'TCL'
foreach lib $::env(OT_LIBS) {read_liberty $lib}
read_db /in/5_1_grt.odb
read_sdc /out/$::env(C).$::env(P).sdc
set_clock_latency -source [expr {$::env(C) eq "ff" ? 202.5 : 250.0}] [get_clocks vclk]
set_propagated_clock [all_clocks]
source /work/setRC_rcx.tcl
estimate_parasitics -global_routing
puts [format "PERIOD %s %s setup_ws_ps %.3f raw_hold_ws_ps %.3f" $::env(C) $::env(P) [worst_slack -max] [worst_slack -min]]
report_checks -path_delay max -group_path_count 5 -format full_clock_expanded > /out/$::env(C).$::env(P).max.rpt
report_checks -path_delay min -group_path_count 5 -format full_clock_expanded > /out/$::env(C).$::env(P).min.rpt
TCL
        docker run --rm --network none --user "$(id -u):$(id -g)" -v "$k:/work:ro" -v "$res:/in:ro" -v "$k/nomcap_libs:/nomcap:ro" -v "$out:/out" -e OT_LIBS="$l" -e C="$c" -e P="$per" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 4 -exit "/out/$c.$per.tcl" > "$c.$per.log"
        grep "^PERIOD " "$c.$per.log"
    done
done
