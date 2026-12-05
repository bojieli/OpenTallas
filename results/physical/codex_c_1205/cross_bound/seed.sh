#!/bin/bash
set -eu
kit=$(cd "${1:?input kit}" && pwd)
out=$(cd "${2:?private out}" && pwd)
src=$(cd "$(dirname "$0")" && pwd)
f=$(cd "$kit"; echo run/results/asap7/*/base/3_2_place_iop.odb)
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$kit:/input:ro" -v "$out:/out" -v "$src:/tools:ro" \
 -e ODB="/input/$f" -e NEW_ODB=/out/3_2_place_iop.odb -e RESULT=/out/seeding.json openroad/orfs:asap7lock \
 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 4 -python -exit /tools/seed_ranks.py
