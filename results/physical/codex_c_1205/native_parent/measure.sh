#!/bin/bash
set -eu
kit=$(realpath "$1")
out=$(realpath "$2")
tools=$(cd "$(dirname "$0")" && pwd)
stage=$3
sdc=${4:-/work/constraint.sdc}
for corner in tt ff; do
    docker run --rm --network none -u "$(id -u):$(id -g)" -v "$kit:/work:ro" -v "$kit/nomcap_libs:/nomcap:ro" -v "$tools:/tools:ro" -v "$out:/out" -e KV_SDC="$sdc" -e KV_STAGE="$stage" -e OT_VCLK_TT=250 -e OT_VCLK_FF=202.5 -e OT_VCLK_CORNER="$corner" openroad/orfs:asap7lock bash -c '
set -eu
sha256sum -c /tools/$OT_VCLK_CORNER.sha256
/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 8 -exit /tools/measure.tcl
' > "$out/${stage}_${corner}.log" 2>&1
    grep KV_RESULT "$out/${stage}_${corner}.log"
done
