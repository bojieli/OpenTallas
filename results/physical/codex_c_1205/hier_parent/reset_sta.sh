#!/bin/bash
set -eu
k=/dev/shm/CODEX-C/hier_reset
b=/dev/shm/CODEX-C/hier_bound
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$k:/work" -v "$b:/base:ro" -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
std=$(find /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM -name "*_RVT_TT_*lib*" | sort | xargs)
libs="$std $(echo /base/macros/*_tt.lib)"
for tag in before after; do
    db=/base/probe.odb
    if [ "$tag" = after ]; then db=/work/restored.odb; fi
    LIBS="$libs" TAG="$tag" INPUT_DB="$db" openroad -no_init -threads 2 -exit /work/reset_sta.tcl > /work/reset_sta_"$tag".log
    awk "/FT6_RAW_BEGIN/{f=1} f&&/slack \\(/{print; exit}" /work/reset_sta_"$tag".log
done
'
