#!/bin/bash
set -euo pipefail
D=$PWD
O=$D/regional6
K=$D/kit
S=$D/out
orfs() {
  docker run --rm --network none --user "$(id -u):$(id -g)" \
    -e HOME=/out -e CORNER="$1" -e LIBDIR=/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM \
    -v "$K:/work:ro" -v "$O:/out" openroad/orfs:asap7lock bash -c \
    'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 6 -exit "$1"' \
    bash "/out/$2"
}
test -s "$O/region_scoped.odb"
orfs TT route.tcl >"$O/route.log" 2>&1
test -s "$O/combo_drt.odb"
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$O:/out" \
  openroad/orfs:asap7lock bash -c \
  'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /out/obstructions.py' \
  >"$O/coverage.log" 2>&1
test -s "$O/obstruction_coverage.json"
ln "$S/extract.tcl" "$O/extract.tcl"
for corner in TT FF; do
  orfs "$corner" extract.tcl >"$O/extract_$corner.log" 2>&1
  test -s "$O/combo_$corner.spef"
  test -s "$O/arr_$corner.txt"
  grep -qx OT_DONE "$O/extract_$corner.log"
  python3 -I -B regional6/export_region.py "$K/clock/tree.json" "$O/arr_$corner.txt" "$corner" "$O/tap_arrivals_$corner.json"
done
mkdir -p "$D/regional5"
ln "$O/obstruction_coverage.json" "$D/regional5/obstruction_coverage.json"
for file in combo_drt.odb combo_TT.spef combo_FF.spef tap_arrivals_TT.json tap_arrivals_FF.json; do
  ln "$O/$file" "$S/$file"
done
sha256sum "$K/clock/tree.json" "$S/combo_drt.odb" "$S"/combo_{TT,FF}.spef "$S"/tap_arrivals_{TT,FF}.json >"$S/extracted.sha256.pending"
mv "$S/extracted.sha256.pending" "$S/extracted.sha256"
