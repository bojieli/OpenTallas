#!/bin/bash
set -euo pipefail
for type in hg pv; do
  docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/work" -e PAIR_DB="/work/input/$type.odb" openroad/orfs:asap7lock-ot6 bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 2 -exit /work/inventory.tcl" >"input/$type.inventory.log" 2>&1
done
