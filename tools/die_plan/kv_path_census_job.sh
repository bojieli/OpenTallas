#!/bin/bash
# usage: kv_path_census_job.sh <outdir> <type> <kit gen dir> <stage 4_cts|3_place>   (run under ot-run; kit dir mounted read-only)
O=$1; T=$2; K=$3; S=$4
B=$(cd "$K" && ls -d run/results/asap7/*/base | head -1)
mkdir -p "$O/$T"
exec docker run --rm --name "pathcensus-$T-$$" --user "$(id -u):$(id -g)" --cpus=8 --memory=32g --memory-swap=32g \
  -v "$K":/work:ro -v "$O":/pc -e HOME=/pc/$T openroad/orfs:asap7lock bash -c \
  "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /pc/$T; ODB=/work/$B/$S.odb SDC=/work/$B/$S.sdc OUT=/pc/$T/$S openroad -threads 8 -exit /pc/kv_path_census.tcl > /pc/$T/$S.log 2>&1; echo $T rc=\$?"
