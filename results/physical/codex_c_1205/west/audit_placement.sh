#!/bin/bash
set -eu
kit=$1
odb=$2
repo=$3
w=$repo/results/physical/codex_c_1205
docker run --rm --user "$(id -u):$(id -g)" --network none -e ODB="/in/$odb" -v "$kit:/in:ro" -v "$w:/ref:ro" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 2 -python -exit /ref/west/audit_placement.py
