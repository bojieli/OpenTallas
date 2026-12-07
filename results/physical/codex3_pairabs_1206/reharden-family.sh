#!/bin/bash
set -euo pipefail
master=$1
[[ $master =~ ^kv3_head_eighth_e[1256]$ ]]
inputFiles=(input/"$master"__*.odb)
[[ ${#inputFiles[@]} = 1 && -s ${inputFiles[0]} ]]
out="hg-reharden-${master##*_}"
mkdir -p "$out"
sed "s@input/kv3_head_eighth_e0__77bf22569002.odb@${inputFiles[0]}@; s@/work/hg-reharden@/work/$out@g; s@e0.reharden@$master.reharden@g" reharden.tcl >"$out/driver.tcl"
run=(docker run --rm --user "$(id -u):$(id -g)" --cpus 8 -v "$PWD:/work")
image=openroad/orfs:asap7lock-ot6
helper=/srv/opentallas-scratch2/claude/rt/ece943ccc9bd/tools/die_plan/odb_short_scan.py
if [[ ! -r $helper ]]; then
  helper=/srv/opentallas-scratch2/claude/rt/8d1ba3ab8fe8/tools/die_plan/odb_short_scan.py
fi
"${run[@]}" -e "ARM=$out" "$image" bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 8 -metrics "/work/$ARM/5_2_route.json" -exit "/work/$ARM/driver.tcl"' >"$out/route.log" 2>&1
printf '%s\n' "read_db /work/$out/5_2_route.odb"   "drt::check_drc -output_file /work/$out/fresh_drc.rpt" >"$out/fresh_drc.tcl"
"${run[@]}" -e "ARM=$out" "$image" bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 8 -exit "/work/$ARM/fresh_drc.tcl"' >"$out/fresh_drc.log" 2>&1
"${run[@]}" -v "$helper:/scan.py:ro"   -e "OT_SHORT_SCAN_ARGS=/work/$out/5_2_route.odb --out /work/$out/shorts.json" "$image"   bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /scan.py' >"$out/shorts.log" 2>&1
