#!/bin/bash
# Run after the native runner returns so diagnostics survive later stage failures.
set -euo pipefail
route=$(cd "$(dirname "$0")" && pwd)
out=$(realpath "$1"); img=$2; threads=$3
[ -n "${OT_HEAVY_UNIT:-}" ] && [ "$(id -u)" = 1000 ]
[ "$(command -v docker)" = "$route/bin/docker" ]
kit="$out/kit"; base="$kit/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base"
audit="$out/audit"; mkdir -p "$audit"
db=""
for f in 6_final.odb 5_route.odb 5_2_route.odb; do if [[ -s "$base/$f" ]]; then db="$f";break;fi; done
if [[ -n "$db" ]]; then
    bash "$route/audit-geometry.sh" "$out" "$img" "$threads" "$db"
fi
if [[ -s "$kit/merged_gds_drc/merged.gds" ]]; then
    mg=0
    docker run --rm -v "$kit/merged_gds_drc:/merged:ro" -v "$audit:/audit" -v "$route/coverage.py:/coverage.py:ro" "$img" klayout -b -r /coverage.py -rd in_gds=/merged/merged.gds -rd out_file=/audit/coverage.json > "$audit/coverage.log" 2>&1 || mg=$?
    echo "$mg" > "$audit/coverage.rc"
fi
python3 -I "$route/receipt.py" "$out"
