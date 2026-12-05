#!/bin/bash
set -eu
kit=$(cd "${1:?kit}" && pwd)
stage=${2:?stage}
src=$(cd "$(dirname "$0")" && pwd)
cd "$kit"
r=$(echo run/results/asap7/*/base/"$stage".odb)
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$kit:/work" -v "$src:/tools:ro" \
    -e READBACK=1 -e ODB="/work/$r" -e RESULT="/work/ranks_$stage.json" openroad/orfs:asap7lock \
    /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 2 -python -exit /tools/seed_ranks.py
