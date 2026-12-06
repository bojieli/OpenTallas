#!/bin/bash
set -eu
root=$(dirname "$PWD")
scripts=$(cd "$(dirname "$0")" && pwd)
base="$root/router/run/results/asap7/dp_kv3_pc_v1__cl23f6a148/base"
record="$root/router/run/logs/asap7/dp_kv3_pc_v1__cl23f6a148/base/5_2_route.json"
image=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
case "$1" in
  drc)
    test -s "$record"
    python3 -c 'import json, sys; print("router DRC", json.load(open(sys.argv[1]))["detailedroute__route__drc_errors"])' "$record"
    sha256sum "$base/5_2_route.odb" "$record" > "$PWD/drc.inputs"
    echo 'read_db /in/5_2_route.odb
drt::check_drc -output_file /out/fresh.rpt' > "$PWD/drc.tcl"
    "$scripts/nonroot-docker" run --rm -v "$PWD:/out" -v "$base:/in:ro" "$image" /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 8 -exit /out/drc.tcl
    awk '/^violation type:/{n++} END {print "fresh DRC", n+0}' fresh.rpt;;
  shorts)
    "$scripts/nonroot-docker" run --rm -e SS_DB=/in/5_2_route.odb -e SS_OUT=/out/shorts.json -v "$PWD:/out" -v "$base:/in:ro" "$image" /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -exit /out/short_scan.py;;
  sta)
    test -s "$base/6_final.spef"
    python3 "$root/router/signoff.py" run --base "$base" --kit "$root/router" --sdc "$root/router/constraint.sdc" --corners tt,ff --name kv3_pc_v1 --image "$image" --docker "$scripts/nonroot-docker" --out "$PWD/signoff";;
esac
