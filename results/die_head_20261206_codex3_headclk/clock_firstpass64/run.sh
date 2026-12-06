#!/bin/bash
set -euo pipefail
O=$PWD
threads=8
orfs() {
  local corner=$1 script=$2 slew=${3:-120}
  local options=(-no_init -threads "$threads" -exit)
  if [[ "$script" = *.py ]]; then options+=(-python); fi
  docker run --rm --network none --user "$(id -u):$(id -g)" \
    -e HOME=/out -e CORNER="$corner" -e START_SLEW_PS="$slew" \
    -e LIBDIR=/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM \
    -v "$O:/out" openroad/orfs:asap7lock bash -c \
    'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad "$@"' bash "${options[@]}" "/out/$script"
}
sha256sum --quiet -c input.sha256
orfs TT route.tcl >route.log 2>&1
grep -qx OT_DETAIL_ROUTE_COMPLETE route.log
orfs TT obstructions.py >coverage.log 2>&1
for corner in TT FF; do
  for slew in 30 120 300; do
    orfs "$corner" extract_local.tcl "$slew" >"extract_$corner-$slew.log" 2>&1
    grep -qx OT_DONE "extract_$corner-$slew.log"
    cp -a "arr_$corner.txt" "arr_$corner-$slew.txt"
    python3 -I -B export_local.py kit/clock/tree.json "arr_$corner-$slew.txt" \
      "$corner" "tap_arrivals_$corner-$slew.json"
  done
done
sha256sum kit/clock/tree.json combo_drt.odb combo_{TT,FF}.spef tap_arrivals_*.json >local_extracted.sha256
python3 -I -B summarize.py >summary.log
