#!/bin/bash
set -eu
cd "${1:?kit}"
s=${2:-3_2_place_iop}
p=$(echo run/results/asap7/*/base/"$s".odb)
t=$(cd "$(dirname "$0")" && pwd)
docker run --rm --network none -v "$PWD:/work" -v "$t:/tools:ro" --user "$(id -u):$(id -g)" \
   -e ODB="/work/$p" -e RESULT="/work/inspect_$s.json" openroad/orfs:asap7lock \
   /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 4 -python -exit /tools/inspect.py
