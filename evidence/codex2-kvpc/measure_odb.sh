#!/bin/bash
set -eu
r=$(dirname "$PWD")
img=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -e HOME=/tmp -e ODB="/out/$1" -e OT_TT_SETUP_MEASURE=1 -e OT_TT_PATH_N=100 -e OT_TT_PATH_DUMP=/out/reload.tsv -v "$PWD:/out" -v "$r/kit:/work:ro" "$img" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow; exec openroad -no_init -threads 8 -exit /work/tt_setup_repair.tcl' > reload.log 2>&1
grep 'OT_TT_SETUP_REPAIR measure' reload.log
