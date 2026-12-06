#!/bin/bash
set -eu
db=$(echo ../bank_shelf/kit/run/results/*/*/*/2_4_floorplan_pdn.odb)
test -s "$db"
exec docker run --rm --user "$(id -u):$(id -g)" --name codex2-svc-terrain --memory=8g --memory-swap=8g --cpus=2 -v "$(realpath "$db"):/terrain.odb:ro" -v "$PWD/terrain:/out" --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -threads 2 -no_init -exit /out/dump.tcl
