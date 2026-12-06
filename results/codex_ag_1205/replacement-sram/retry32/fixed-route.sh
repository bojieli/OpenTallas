#!/bin/bash
set -eu
m=ot_sram_1r1w_32x546_m1
base="$m/work/results/asap7/$m/base"
db="$base/3_5_place_dp.odb"
[[ -e "$db" ]] || { echo "Detailed placement output missing"; exit 2; }
exec docker run --rm --network none --user "$(id -u):$(id -g)" -v "$PWD:/lane" -v "$PWD/../../strict20/out/p:/views:ro" -e "PLACED_DB=/lane/$db" openroad/orfs:asap7lock bash -c 'set -eu; road=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad; "$road" -exit -python /lane/fix_pins.py; PLACED_DB=/lane/fixed.odb "$road" -exit -python /lane/probe.py; "$road" -exit /lane/fixed-route.tcl'
