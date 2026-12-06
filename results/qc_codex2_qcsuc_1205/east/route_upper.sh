#!/usr/bin/env bash
set -euo pipefail
test -s repaired.odb
test -s run/results/asap7/dp_sle_su_c/base/4_cts.sdc
image=openroad/orfs:asap7lock-ot6
common=(--rm --user "$(id -u):$(id -g)" -e HOME=/tmp --workdir /work -v "$PWD:/work")
docker run "${common[@]}" "$image" bash -c 'set -e; cd /OpenROAD-flow-scripts/flow; mkdir -p /work/flow_scripts; cp -r scripts/. /work/flow_scripts/; chmod -R u+w /work/flow_scripts; source ../env.sh >/dev/null 2>&1; export ODB=/work/repaired.odb OT_CTS_MULTISCENE=0; exec openroad -no_init -exit -threads 12 /work/promote.tcl' > promotion.log 2>&1
docker run "${common[@]}" -v "$PWD/flow_scripts:/OpenROAD-flow-scripts/flow/scripts" -e OT_GRT_TRANSITION_MODE=edge_outline -e OT_DRT_TOP_WRONGWAY=1 "$image" bash /work/stages.sh > upper_route.log 2>&1
