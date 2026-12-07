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
python3 -I -B - <<'ODB'
import hashlib
import json
from pathlib import Path

expected = json.loads(Path('obstruction_coverage.json').read_text())['routed_odb_sha256']
with Path('combo_drt.odb').open('rb') as stream:
    if hashlib.file_digest(stream, 'sha256').hexdigest() != expected:
        raise ValueError('Cannot resume RCX on a different clock ODB')
ODB
grep -qx OT_DETAIL_ROUTE_COMPLETE route.log
for corner in TT FF; do
  for slew in 30 120 300; do
    if ! grep -qx OT_DONE "extract_$corner-$slew.log" 2>/dev/null ||
       [ ! -s "arr_$corner-$slew.txt" ] ||
       [ "$(tail -1 "combo_$corner-$slew.spef" 2>/dev/null)" != "*END" ]; then
      orfs "$corner" extract_local.tcl "$slew" >"extract_$corner-$slew.log" 2>&1
      grep -qx OT_DONE "extract_$corner-$slew.log"
      cp -a "arr_$corner.txt" "arr_$corner-$slew.txt"
    fi
    python3 -I -B export_local.py kit/clock/tree.json "arr_$corner-$slew.txt" \
      "$corner" "tap_arrivals_$corner-$slew.json"
  done
done
sha256sum kit/clock/tree.json combo_drt.odb combo_{TT,FF}.spef tap_arrivals_*.json >local_extracted.sha256
python3 -I -B summarize.py >summary.log
