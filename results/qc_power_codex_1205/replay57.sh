#!/bin/bash
set -eu
c=$1
kit=$2
db=$3
work=$PWD/cbf57
out=$work/$c
# Use the stock session through the STD timing report, including its clock model.
sed "/^so_timing STD$/q" "$kit/signoff/$c/session.tcl" > "$out/session.tcl"
grep -qx "so_timing STD" "$out/session.tcl"
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$kit:/work:ro" -v "$kit/signoff/$c/sdcdir:/sdc:ro" -v "$work/base:/base:ro" -v "$db:/base/6_final.odb:ro" -v "$out:/out" -v "$kit/nomcap:/nomcap:ro" -e OT_NOMCAP_DIR=/nomcap --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:latest -threads 6 -no_init -exit /out/session.tcl > "$out/replay.log" 2>&1
grep "^SO STD_" "$out/replay.log"
