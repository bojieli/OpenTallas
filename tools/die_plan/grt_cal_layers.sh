#!/bin/bash
# grt_cal_layers.sh GRT_ODB FINAL_ODB OUT_PREFIX   -> OUT.guides.tsv OUT.wires.tsv (docker asap7lock, ot-run)
set -eo pipefail
G=$1; F=$2; OUT=$3; HERE=$(cd "$(dirname "$0")" && pwd)
docker run --rm --user "$(id -u):$(id -g)" --memory=44g -e HOME=/tmp -v "$HERE:/tools:ro" -v "$(dirname "$G"):/g:ro" -v "$(dirname "$F"):/f:ro" -v "$(dirname "$OUT"):/out" -w /tmp openroad/orfs:asap7lock bash -lc "
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
openroad -python -exit /tools/grt_cal_layers.py guides /g/$(basename "$G") /out/$(basename "$OUT").guides.tsv
openroad -python -exit /tools/grt_cal_layers.py wires /f/$(basename "$F") /out/$(basename "$OUT").wires.tsv"
