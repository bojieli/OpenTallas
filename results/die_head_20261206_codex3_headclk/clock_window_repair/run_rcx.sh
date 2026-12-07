#!/bin/bash
set -euo pipefail
O=$PWD
orfs() {
  local corner=$1 slew=$2
  shift 2
  docker run --rm --network none --user "$(id -u):$(id -g)" \
    -e HOME=/out -e CORNER="$corner" -e START_SLEW_PS="$slew" \
    -e LIBDIR=/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM \
    -v "$O:/out" openroad/orfs:asap7lock bash -c \
    'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 8 -exit "$@"' bash "$@"
}
printf '%s  %s\n' 52e2481fb2b54d1a056c5e37673b52fe412e8dea1a2675bb787dcaa029520789 combo_drt.odb | sha256sum -c -
orfs TT 120 -python /out/verify_preserved.py >verify_preserved.log 2>&1
for corner in TT FF; do
  for slew in 30 120 300; do
    orfs "$corner" "$slew" /out/extract_local.tcl >"extract_$corner-$slew.log" 2>&1
    grep -qx OT_DONE "extract_$corner-$slew.log"
    cp -a "arr_$corner.txt" "arr_$corner-$slew.txt"
    python3 -I -B export_local.py kit/clock/tree.json "arr_$corner-$slew.txt" \
      "$corner" "tap_arrivals_$corner-$slew.json"
  done
done
sha256sum kit/clock/tree.json combo_drt.odb combo_{TT,FF}.spef tap_arrivals_*.json >local_extracted.sha256
python3 -I -B summarize.py >summary.log
orfs TT 120 /out/fresh_clock.tcl >fresh_clock.log 2>&1
