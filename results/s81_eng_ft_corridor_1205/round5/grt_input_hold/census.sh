#!/bin/bash
set -eu
k=$(cd "$(dirname "$0")" && pwd)
docker run --rm --user "$(id -u):$(id -g)" -v "$k:/work" -e OT_POSTCTS_GRT=1 -e OT_CORNER=FF -e ODB=/work/input.odb -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads 8 -exit -no_splash /work/ports.tcl > "$k/census.log" 2>&1
grep -q CODEX_GRT_NEG_HOLD "$k/census.log"
