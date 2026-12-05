#!/bin/bash
set -eu
kit=$(realpath "$1")
out=$(realpath "$2")
stage=${3:-3_5_place_dp}
d=$(echo "$kit"/run/results/asap7/*/base)
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$out:/out" -v "$d:/db:ro" -e ODB="/db/$stage.odb" -e OUT="/out/${stage}_hops.json" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 2 -python -exit /out/placed_hops.py
