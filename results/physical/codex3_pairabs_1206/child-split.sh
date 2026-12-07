#!/bin/bash
# Resume an interrupted child from its immutable, successful GRT checkpoint.
set -euo pipefail
source_arm=$1
out=$2
suffix=$3
step=$4
[[ $step = access || $step = route ]]
[[ $suffix =~ ^e[01256]$ ]]
if [[ $suffix = e0 ]]; then
  abstract_name=e0.reharden.exact.lef
else
  abstract_name=kv3_head_eighth_$suffix.reharden.exact.lef
fi
test -s "$source_arm/5_1_grt.odb"
mkdir -p "$out"
run=(docker run --rm --user "$(id -u):$(id -g)" --cpus 4 -v "$PWD:/work")
image=openroad/orfs:asap7lock-ot6
helper=/srv/opentallas-scratch2/claude/rt/ece943ccc9bd/tools/die_plan/odb_short_scan.py
if [[ ! -r $helper ]]; then
  helper=/srv/opentallas-scratch2/claude/rt/current/tools/die_plan/odb_short_scan.py
fi
if [[ $step = access ]]; then
  "${run[@]}" -e "PAIR_SOURCE=$source_arm" -e "PAIR_OUT=$out" -e "PAIR_STEP=$step" "$image" \
    bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 4 -exit /work/child-split.tcl' >"$out/access.log" 2>&1
  test -s "$out/5_1_pin_access.odb"
  exit 0
fi
test -s "$out/5_1_pin_access.odb"
"${run[@]}" -e "PAIR_SOURCE=$source_arm" -e "PAIR_OUT=$out" -e "PAIR_ABSTRACT=$abstract_name" -e "PAIR_STEP=$step" "$image" \
  bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 4 -metrics "/work/$PAIR_OUT/5_2_route.json" -exit /work/child-split.tcl' >"$out/route.log" 2>&1
printf '%s\n' "read_db /work/$out/5_2_route.odb" \
  "drt::check_drc -output_file /work/$out/fresh_drc.rpt" >"$out/fresh_drc.tcl"
"${run[@]}" -e "PAIR_OUT=$out" "$image" bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 4 -exit "/work/$PAIR_OUT/fresh_drc.tcl"' >"$out/fresh_drc.log" 2>&1
"${run[@]}" -v "$helper:/scan.py:ro" \
  -e "OT_SHORT_SCAN_ARGS=/work/$out/5_2_route.odb --out /work/$out/shorts.json" "$image" \
  bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /scan.py' >"$out/shorts.log" 2>&1
