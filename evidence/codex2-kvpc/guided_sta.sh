#!/bin/bash
set -eu
root=$(dirname "$PWD")
base="$root/router/run/results/asap7/dp_kv3_pc_v1__cl23f6a148/base"
file=$1
test -s "$base/$file"
img=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e OT_TT_SETUP_MEASURE=1 -e OT_TT_SETUP_RC=grt -e ODB="/route/$file" -e OT_TT_PATH_N=100 -e OT_TT_PATH_DUMP=/out/guided.tsv -v "$root/router:/work:ro" -v "$base:/route:ro" -v "$PWD:/out" "$img" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow; exec openroad -no_init -threads 8 -exit /work/tt_setup_repair.tcl' >guided.log 2>&1
grep 'OT_TT_SETUP_REPAIR measure' guided.log
