#!/bin/bash
set -euo pipefail
k=$(realpath "$1")
docker run --rm --cpus 12 --memory 48g --network none -v "$k:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -lc '
set -e
source /OpenROAD-flow-scripts/env.sh >/dev/null
M=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12)
for goal in do-5_2_route do-5_3_fillcell do-5_route do-5_route.sdc do-finish do-generate_abstract; do
    "${M[@]}" "$goal"
done'
R=$(echo "$k"/run/results/asap7/*/base)
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$k:/work" -e ODB="/work/${R#"$k/"}"/6_final.odb -e PINS=/work/pins.json -e OUT=/work/pin_audit.json openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -exit /work/pin_audit_core.py
python3 -I "$k/signoff.py" run --run-dir "$k/run" --kit "$k" --out "$k/signoff" --image openroad/orfs:asap7lock
