#!/bin/bash
# usage: run_arm.sh <outdir> <type> <kit gen dir> <stage> <arm> [sink] ; run under ot-run (kit mounted read-only)
O=$1; T=$2; K=$3; S=$4; A=$5; SK=${6:-macro}
B=$(cd "$K" && ls -d run/results/asap7/*/base | head -1)
mkdir -p "$O/$T"
docker run --rm --user "$(id -u):$(id -g)" --cpus=8 --memory=48g --memory-swap=48g -v "$K":/work:ro -v "$O":/pc -e HOME=/pc/$T openroad/orfs:asap7lock bash -c \
  "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /pc/$T; ODB=/work/$B/$S.odb SDC=/work/$B/$S.sdc OUT=/pc/$T/$S ARM=$A KVR_SINK=$SK openroad -threads 8 -exit /pc/kv_relay_probe.tcl > /pc/$T/$S.$A.log 2>&1; echo $T $A rc=\$?"
