#!/bin/bash
set -euo pipefail
D=$PWD
O=$D/regional5
K=$D/kit
S=$D/out
orfs() {
  docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/out -e CORNER="$1"     -e LIBDIR=/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM     -v "$K:/work:ro" -v "$O:/out"     openroad/orfs:asap7lock bash -c     'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 6 -exit "$1"'     bash "/out/$2"
}
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$O:/out" openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /out/obstructions.py' >"$O/obstructions.log" 2>&1
orfs TT route.tcl >"$O/route.log" 2>&1
test -s "$O/combo_drt.odb"
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$O:/out" openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /out/obstructions.py' >"$O/coverage.log" 2>&1
cp -al "$S/extract.tcl" "$O/extract.tcl"
for corner in TT FF; do
  orfs "$corner" extract.tcl >"$O/extract_$corner.log" 2>&1
  test -s "$O/combo_$corner.spef"
  test -s "$O/arr_$corner.txt"
  grep -qx OT_DONE "$O/extract_$corner.log"
  python3 -I -B regional5/export_region.py "$K/clock/tree.json" "$O/arr_$corner.txt" "$corner" "$O/tap_arrivals_$corner.json"
done
for f in combo_drt.odb combo_TT.spef combo_FF.spef tap_arrivals_TT.json tap_arrivals_FF.json; do
  ln "$O/$f" "$S/$f"
done
sha256sum "$K/clock/tree.json" "$S"/combo_drt.odb "$S"/*.spef "$S"/tap_arrivals_*.json > "$S/extracted.sha256.inprogress"
mv "$S/extracted.sha256.inprogress" "$S/extracted.sha256"
