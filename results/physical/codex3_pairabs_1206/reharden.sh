#!/bin/bash
set -euo pipefail
out=hg-reharden
mkdir -p "$out"
run=(docker run --rm --user "$(id -u):$(id -g)" --cpus 8 -v "$PWD:/work")
image=openroad/orfs:asap7lock-ot6
helper=/srv/opentallas-scratch2/claude/rt/ece943ccc9bd/tools/die_plan/odb_short_scan.py
if [[ ! -r $helper ]]; then
  helper=/srv/opentallas-scratch2/claude/rt/8d1ba3ab8fe8/tools/die_plan/odb_short_scan.py
fi
"${run[@]}" "$image" bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 8 -metrics /work/hg-reharden/5_2_route.json -exit /work/reharden.tcl' >"$out/route.log" 2>&1
printf '%s\n' 'read_db /work/hg-reharden/5_2_route.odb'   'drt::check_drc -output_file /work/hg-reharden/fresh_drc.rpt' >"$out/fresh_drc.tcl"
"${run[@]}" "$image" bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 8 -exit /work/hg-reharden/fresh_drc.tcl' >"$out/fresh_drc.log" 2>&1
"${run[@]}" -v "$helper:/scan.py:ro"   -e "OT_SHORT_SCAN_ARGS=/work/$out/5_2_route.odb --out /work/$out/shorts.json" "$image"   bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /scan.py' >"$out/shorts.log" 2>&1
