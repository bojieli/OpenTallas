#!/bin/bash
set -eu
kit=$(realpath "$1")
result=$2
mode=$3
d=$(echo "$kit"/run/results/asap7/*/base)
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$PWD:/tool" -v "$d:/db:ro" -e ODB=/db/1_synth.odb -e RESULT="/tool/$result" -e EXPECT_ALL="$mode" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 3 -python -exit /tool/cone_check.py
