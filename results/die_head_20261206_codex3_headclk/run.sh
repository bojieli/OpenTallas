#!/bin/bash
set -euo pipefail
K=$PWD/kit
O=$PWD/out
test -s "$K/clock/tree.json"
mkdir -p "$O/clk"
cp -al "$K/clock/ctree.v" "$K/clock/tree.json" "$O/clk/"
ln "$K/clock/ctree.tcl" "$O/clk/ctree_ck89.tcl"
OT_DIE_PLAN_TOOLS=$PWD/tools CORNER=TT ADJ=0.75 ADJ7=0 python3 -I -B tools/mk_combo_kv.py "$K" "$O/clk" "$O" >"$O/mk.log" 2>&1
python3 -I -B route_extract.py
orfs() {
  docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/out -e CORNER="$1" -e LIBDIR=/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM -v "$K:/work:ro" -v "$O:/out" openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 12 -exit "$1"' bash "/out/$2"
}
orfs TT route.tcl >"$O/route.log" 2>&1
test -s "$O/combo_drt.odb"
for corner in TT FF; do
  orfs "$corner" extract.tcl >"$O/extract_$corner.log" 2>&1
  test -s "$O/combo_$corner.spef"
  test -s "$O/arr_$corner.txt"
  grep -qx OT_DONE "$O/extract_$corner.log"
  python3 -I -B export_taps.py "$K/clock/tree.json" "$O/arr_$corner.txt" "$corner" "$O/tap_arrivals_$corner.json"
done
sha256sum "$K/clock/tree.json" "$O"/combo_drt.odb "$O"/*.spef "$O"/tap_arrivals_*.json > "$O/extracted.sha256.inprogress"
mv "$O/extracted.sha256.inprogress" "$O/extracted.sha256"
