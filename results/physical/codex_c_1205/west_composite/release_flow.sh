#!/bin/bash
set -eu
kit=$(cd "$1" && pwd)
r=$(echo "$kit"/run/results/asap7/*/base)
old=3_4_place_resized
if ! [ -e "$r/$old.firm.odb" ]; then cp -p --reflink=auto "$r/$old.odb" "$r/$old.firm.odb"; fi
t=$(cd "$(dirname "$0")" && pwd)
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$r:/stage" -v "$t:/tools:ro" -e ODB="/stage/$old.firm.odb" -e NEW_ODB="/stage/$old.legalize.odb" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 4 -python -exit /tools/release_stations.py
mv "$r/$old.legalize.odb" "$r/$old.odb"
bash "$kit/run.sh" "$kit"
