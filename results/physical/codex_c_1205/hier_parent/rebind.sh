#!/bin/bash
set -eu
k=/dev/shm/CODEX-C/hier_bound
old=/dev/shm/CODEX-C/hier_parent/run/results/asap7/codex_hier_parent/base
mode=$1
case "$mode" in
    probe) stage=3_2_place_iop.odb ;;
    cts) stage=3_place.odb ;;
    *) exit 3 ;;
esac
target=$k/run/results/asap7/codex_hier_bound/base
mkdir -p "$target"
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$k:/work" -v "$old:/source:ro" -e HIER_IN="/source/$stage" -e HIER_OUT="/work/$mode.odb" -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
openroad -no_init -exit /work/bind.tcl > /work/'"$mode"'.rebind.log
'
if [ "$mode" = probe ]; then exit 0; fi
if [ ! -e "$target/3_place.odb" ]; then ln "$k/cts.odb" "$target/3_place.odb"; fi
cp "$k/constraint.sdc" "$target/3_place.sdc"
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$k:/work" -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 do-4_1_cts
'
