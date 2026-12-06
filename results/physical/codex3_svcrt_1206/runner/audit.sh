#!/bin/bash
# Run after the native runner returns so diagnostics survive later stage failures.
set -euo pipefail
route=$(cd "$(dirname "$0")" && pwd)
out=$(realpath "$1"); img=$2; threads=$3
[ -n "${OT_HEAVY_UNIT:-}" ] && [ "$(id -u)" = 1000 ]
[ "$(command -v docker)" = "$route/bin/docker" ]
kit="$out/kit"; base="$kit/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base"
audit="$out/audit"; mkdir "$audit"
db=""
for f in 6_final.odb 5_route.odb 5_2_route.odb; do if [[ -s "$base/$f" ]]; then db="$f";break;fi; done
if [[ -n "$db" ]]; then
    echo "$db" > "$audit/database"
    ord=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
    mounts=(-v "$base:/db:ro" -v "$audit:/audit" -v "$route/fresh.tcl:/fresh.tcl:ro" -v "$route/short_scan.py:/short_scan.py:ro")
    dr=0
    docker run --rm "${mounts[@]}" -e SVC_ROUTE_DB="/db/$db" "$img" "$ord" -threads "$threads" -no_init -exit /fresh.tcl > "$audit/fresh.log" 2>&1 || dr=$?
    ss=0
    docker run --rm "${mounts[@]}" -e SS_DB="/db/$db" -e SS_OUT=/audit/short_scan.json "$img" "$ord" -threads "$threads" -python -exit /short_scan.py > "$audit/short_scan.log" 2>&1 || ss=$?
    printf '%s\n' "$dr" > "$audit/fresh.rc";printf '%s\n' "$ss" > "$audit/short_scan.rc"
fi
if [[ -s "$kit/merged_gds_drc/merged.gds" ]]; then
    mg=0
    docker run --rm -v "$kit/merged_gds_drc:/merged:ro" -v "$audit:/audit" -v "$route/coverage.py:/coverage.py:ro" "$img" klayout -b -r /coverage.py -rd in_gds=/merged/merged.gds -rd out_file=/audit/coverage.json > "$audit/coverage.log" 2>&1 || mg=$?
    echo "$mg" > "$audit/coverage.rc"
fi
python3 -I "$route/receipt.py" "$out"
