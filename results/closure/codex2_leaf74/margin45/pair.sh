#!/bin/bash
set -eu
cd "$(dirname "$0")"
k=$PWD/gen/ot_s81sl_leaf__t74
for corner in TT FF; do
  docker run --rm -u "$(id -u):$(id -g)" --cpus=8 -v "$k:/work" -e "OT_CORNER=$corner" -e OT_POSTCTS_GRT=1 -e ODB=/work/run/results/asap7/dp_ot_s81sl_leaf__t74/base/5_1_grt.odb openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 8 -exit /work/postcts_gate.tcl' > "$corner.log" 2>&1
done
