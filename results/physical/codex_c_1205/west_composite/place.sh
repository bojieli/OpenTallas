#!/bin/bash
set -eu
base=$1
out=$2
src=$(cd "$(dirname "$0")" && pwd)
odb=$(cd "$base"; echo run/results/asap7/*/base/3_2_place_iop.odb)
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$base:/base:ro" -v "$out:/out" -v "$src:/src:ro" -e ODB="/base/$odb" -e NEW_ODB="/out/$odb" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 4 -python -exit /src/joint_place.py
# FIRM stations are now in the ODB. No original single-macro hook may overwrite the joint placement.
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$out:/work" -w /OpenROAD-flow-scripts/flow -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
m=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 PRE_GLOBAL_PLACE_TCL=)
for goal in do-3_3_place_gp do-3_4_place_resized do-3_5_place_dp; do "${m[@]}" "$goal"; done
'
bash "$out/run.sh" "$out"
