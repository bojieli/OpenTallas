#!/bin/bash
set -euo pipefail
kit=$(realpath "$1")
result=("$kit"/run/results/asap7/*/base/5_2_route.odb)
metrics=("$kit"/run/logs/asap7/*/base/5_2_route.json)
out=$(realpath -m "$2")
test -s "${result[0]}"
mkdir -p "$out"
ln "${result[0]}" "$out/routed.odb"
printf '%s\n' 'read_db /out/routed.odb' 'write_def /out/routed.def' >"$out/export.tcl"
orfs() {
  docker run --rm --network none --user "$(id -u):$(id -g)" \
    -v "$out:/out" -v "$PWD/odb_short_scan.py:/code/odb_short_scan.py:ro" \
    -e OT_SHORT_SCAN_ARGS='/out/routed.odb --out /out/short_scan.json --max-list 200' \
    openroad/orfs:asap7lock bash -c \
    'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 6 -exit "$@"' \
    bash "$@"
}
orfs /out/export.tcl >"$out/export.log" 2>&1
test -s "$out/routed.def"
(
  cd "$out"
  sha256sum routed.odb routed.def > routed.sha256.pending
  mv routed.sha256.pending routed.sha256
)
# Keep the route receipt independently of router metrics and the two DRC audits.
if [ -s "${metrics[0]}" ]; then
  ln "${metrics[0]}" "$out/5_2_route.json"
fi
printf '%s\n' 'read_db /out/routed.odb' 'drt::check_drc -output_file /out/fresh_drt.rpt' 'puts CODEX3_FRESH_DRT_DONE' >"$out/drc.tcl"
orfs /out/drc.tcl >"$out/fresh_drt.log" 2>&1 || printf '%s\n' 'Fresh DRC command failed. See fresh_drt.log' >&2
orfs -python /code/odb_short_scan.py >"$out/short_scan.log" 2>&1
