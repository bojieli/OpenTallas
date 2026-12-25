#!/bin/bash
set -eu
exec docker run --rm --network none --user "$(id -u):$(id -g)" -v "$PWD:/lane" -v "$PWD:/views:ro" -e PLACED_DB=/lane/placed.odb openroad/orfs:asap7lock bash -c 'set -eu; r=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad; "$r" -threads 6 -exit /lane/lean.tcl; "$r" -threads 6 -exit -python /lane/fix_pins.py; PLACED_DB=/lane/fixed.odb "$r" -threads 6 -exit -python /lane/probe.py; "$r" -threads 6 -exit -python /lane/supply.py; "$r" -threads 6 -exit /lane/retry-route.tcl'
