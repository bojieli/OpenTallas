#!/bin/bash
set -eu
kit=$(realpath "$1")
audit=$(realpath "$2")
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$audit:/audit" -v "$kit:/work:ro" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 4 -exit /audit/supply.tcl
