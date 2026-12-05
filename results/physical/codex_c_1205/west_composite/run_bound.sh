#!/bin/bash
set -eu
kit=$(cd "$1" && pwd)
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$kit:/work" -w /OpenROAD-flow-scripts/flow -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
d=/work/run/results/asap7/codex_kv3_west_composite/base
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 "$d/3_2_place_iop.odb"
mv "$d/3_2_place_iop.odb" "$d/3_2_before_joint.odb"
JOINT_RECORD=/work/placed.json ODB="$d/3_2_before_joint.odb" NEW_ODB="$d/3_2_place_iop.odb" openroad -no_init -threads 6 -python -exit /work/joint_place.py
'
bash "$kit/run.sh" "$kit"
