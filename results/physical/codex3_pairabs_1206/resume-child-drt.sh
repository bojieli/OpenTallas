#!/bin/bash
# Resume an interrupted child from its immutable, successful GRT checkpoint.
set -euo pipefail
source_arm=$1
out=$2
suffix=$3
[[ $suffix =~ ^e[01256]$ ]]
if [[ $suffix = e0 ]]; then
  abstract_name=e0.reharden.exact.lef
else
  abstract_name=kv3_head_eighth_$suffix.reharden.exact.lef
fi
test -s "$source_arm/5_1_grt.odb"
mkdir -p "$out"
run=(docker run --rm --user "$(id -u):$(id -g)" --cpus 8 -v "$PWD:/work")
image=openroad/orfs:asap7lock-ot6
helper=/srv/opentallas-scratch2/claude/rt/ece943ccc9bd/tools/die_plan/odb_short_scan.py
if [[ ! -r $helper ]]; then
  helper=/srv/opentallas-scratch2/claude/rt/8d1ba3ab8fe8/tools/die_plan/odb_short_scan.py
fi
"${run[@]}" -e "PAIR_SOURCE=$source_arm" -e "PAIR_OUT=$out" -e "PAIR_ABSTRACT=$abstract_name" "$image" \
  bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 8 -metrics "/work/$PAIR_OUT/5_2_route.json" -exit /work/resume-child-drt.tcl' >"$out/route.log" 2>&1
printf '%s\n' "read_db /work/$out/5_2_route.odb" \
  "drt::check_drc -output_file /work/$out/fresh_drc.rpt" >"$out/fresh_drc.tcl"
"${run[@]}" -e "PAIR_OUT=$out" "$image" bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 8 -exit "/work/$PAIR_OUT/fresh_drc.tcl"' >"$out/fresh_drc.log" 2>&1
"${run[@]}" -v "$helper:/scan.py:ro" \
  -e "OT_SHORT_SCAN_ARGS=/work/$out/5_2_route.odb --out /work/$out/shorts.json" "$image" \
  bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /scan.py' >"$out/shorts.log" 2>&1
