#!/bin/bash
set -eu
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$PWD:/audit" -v /dev/shm/CODEX-C/west_bound:/kit:ro openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 2 -exit /audit/power.tcl
