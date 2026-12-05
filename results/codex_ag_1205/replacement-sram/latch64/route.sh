#!/bin/bash
set -eu
m=ot_sram_1r1w2c_64x546_m1
file="$m/work/results/asap7/$m/base/3_5_place_dp.odb"
[[ -s "$file" ]]
exec docker run --rm --network none --user "$(id -u):$(id -g)" -v "$PWD:/lane" -v "$PWD:/views:ro" -e "PLACED_DB=/lane/$file" openroad/orfs:asap7lock bash -c 'set -eu; road=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad; "$road" -threads 4 -exit -python /lane/fix_pins.py; PLACED_DB=/lane/fixed.odb "$road" -threads 4 -exit -python /lane/probe.py; "$road" -threads 4 -exit -python /lane/supply.py; "$road" -threads 4 -exit /lane/retry-route.tcl'
