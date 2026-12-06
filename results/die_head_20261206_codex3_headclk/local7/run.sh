#!/bin/bash
set -euo pipefail
D=$PWD
O=$D/local7
K=$D/kit
orfs() {
  local corner=$1 script=$2 slew=${3:-120}
  local options=(-no_init -threads 8 -exit)
  if [[ "$script" = *.py ]]; then options+=(-python); fi
  docker run --rm --network none --user "$(id -u):$(id -g)" \
    -e HOME=/out -e CORNER="$corner" -e START_SLEW_PS="$slew" \
    -e LIBDIR=/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM \
    -v "$K:/work:ro" -v "$O:/out" -v "$O/source.odb:/source.odb:ro" \
    openroad/orfs:asap7lock bash -c \
    'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad "$@"' bash "${options[@]}" "/out/$script"
}
orfs TT cut_local.py >"$O/cut.log" 2>&1
test -s "$O/region.odb"
orfs TT obstructions.py >"$O/obstructions.log" 2>&1
orfs TT route.tcl >"$O/route.log" 2>&1
test -s "$O/combo_drt.odb"
orfs TT obstructions.py >"$O/coverage.log" 2>&1
test -s "$O/obstruction_coverage.json"
for corner in TT FF; do
  for slew in 30 120 300; do
    orfs "$corner" extract_local.tcl "$slew" >"$O/extract_$corner-$slew.log" 2>&1
    grep -qx OT_DONE "$O/extract_$corner-$slew.log"
    cp -a "$O/arr_$corner.txt" "$O/arr_$corner-$slew.txt"
    python3 -I -B local7/export_local.py "$K/clock/tree.json" "$O/arr_$corner-$slew.txt" \
      "$corner" "$O/tap_arrivals_$corner-$slew.json"
  done
done
sha256sum "$K/clock/tree.json" "$O/combo_drt.odb" "$O"/combo_{TT,FF}.spef \
  "$O"/tap_arrivals_*.json >"$O/local_extracted.sha256"
