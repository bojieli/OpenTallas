#!/bin/bash
set -eu
k=$1
r=$2
c=$3
p=$(echo "$k"/run/results/asap7/*/base)
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$PWD:/out" -v "$p:/db:ro"   -v "$r:/in:ro" -v "$c:/col:ro" -e ODB=/db/3_2_place_iop.odb openroad/orfs:asap7lock   /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 2 -python -exit /in/west_composite/audit.py
