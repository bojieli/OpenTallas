#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
route=$(realpath "$1")
mode=$2
[[ $route = "$root"/* ]]
out=$route/verify_$mode
mkdir -p "$out"
ora=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
image=openroad/orfs:asap7lock
docker_args=(docker run --rm --network none --user "$(id -u):$(id -g)" -w /out
  -v "$route/5_2_route.odb:/sealed.odb:ro" -v "$out:/out" --entrypoint "$ora")
sha256sum "$route/5_2_route.odb" "$route/5_2_route.json" > "$out/inputs.sha256"
case "$mode" in
  fresh)
    cat > "$out/check.tcl" <<'TCL'
read_db /sealed.odb
if {![design_is_routed]} {error "ODB is not fully routed"}
drt::check_drc -output_file /out/fresh.rpt
puts ROUTE_FRESH_COMPLETE
TCL
    "${docker_args[@]}" "$image" -no_init -threads 8 -exit /out/check.tcl
    awk '/violation type/ {counts[$0]++; n++} END {print "TOTAL",n+0; for(k in counts) print counts[k],k}' "$out/fresh.rpt" > "$out/counts.txt"
    ;;
  shorts)
    "${docker_args[@]}" -v "$root/source/tools/physloop/actions/short_scan.py:/short_scan.py:ro" \
      -e SS_DB=/sealed.odb -e SS_OUT=/out/short_scan.json "$image" -no_init -threads 4 -python -exit /short_scan.py
    test -s "$out/short_scan.json"
    ;;
  *) exit 2 ;;
esac
sha256sum -c "$out/inputs.sha256"
