#!/bin/bash
set -eu
src=$(echo /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/*refloor-1204/items/kv3_hgi/attempt_7/gen/kv3_hgi)
r=$PWD/run
b=results/asap7/dp_kv3_hgi/base
p=$PWD/postkit
test -s "$r/$b/5_3_fillcell.odb"
mkdir -p "$p"
# Immutable strip-down of the existing kit's contract and input views for the finishing tools.
rsync -a --exclude /run --exclude /grt_policy --exclude /hat_snap --exclude /__pycache__ --exclude '/FAIL_*' --exclude '/lec_async.*' --exclude '*.odb' --exclude '*.log' --exclude '*.previous.*' --exclude '/signoff' --exclude '/merged_gds_drc' "$src/" "$p/"
test -e "$r/$b/1_2_yosys.v" || cp "$src/run/$b/1_2_yosys.v" "$r/$b/"
docker run --rm --network none -v "$p:/work" -v "$r:/work/run" -w /OpenROAD-flow-scripts/flow opentallas/orfs:asap7lock-grtoff bash -lc '
set -e
source ../env.sh >/dev/null
M=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16)
"${M[@]}" do-5_route do-5_route.sdc
"${M[@]}" do-finish
"${M[@]}" do-generate_abstract "CORNERS=tc bc"
' > finish.log 2>&1
test -s "$r/$b/6_final.odb"
