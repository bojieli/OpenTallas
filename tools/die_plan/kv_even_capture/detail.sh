#!/usr/bin/env bash
set -euo pipefail
docker run --rm -i --user "$(id -u):$(id -g)" --cpus=12 -e HOME=/tmp \
  -v "$PWD:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -s <<'CONTAINER'
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -u
results=/work/run/results/asap7/hc_kv3_hgcol_ea__319_68x1520_64/base
flow=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12)
"${flow[@]}" do-5_2_route do-5_3_fillcell do-5_route do-5_route.sdc
"${flow[@]}" do-finish
export FINAL_DB="$results/6_final.odb"
test -s "$FINAL_DB"
openroad -threads 12 -exit /work/fresh.tcl > /work/fresh.log 2>&1
"${flow[@]}" -o "$results/6_final.def" -o "$FINAL_DB" "$results/6_final.gds" do-generate_abstract
CONTAINER
