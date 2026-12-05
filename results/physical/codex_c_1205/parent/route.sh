#!/bin/bash
set -eu
k=$(echo /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/*refloor-1204/items/kv3_hgi/attempt_7/gen/kv3_hgi)
s=run/results/asap7/dp_kv3_hgi/base
mkdir -p "$PWD/$s"
test -f "$s/5_1_grt.sdc" || cp "$k/$s/5_1_grt.sdc" "$s/5_1_grt.sdc"
sha256sum "$k/$s/5_1_grt.odb" "$k/$s/5_1_grt.sdc" > source.sha256
image=opentallas/orfs:asap7lock-grtoff
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$k/$s:/in:ro" -v "$PWD:/out" "$image" /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 4 -python -exit /out/fold.py > folding.log 2>&1
docker run --rm --network none -v "$k:/work:ro" -v "$PWD:/out" -w /OpenROAD-flow-scripts/flow -e OT_GRT_TRANSITION_MODE=edge_outline "$image" bash -lc 'source ../env.sh >/dev/null; make DESIGN_CONFIG=/work/config.mk WORK_HOME=/out/run FLOW_VARIANT=base NUM_CORES=24 do-5_2_route && make DESIGN_CONFIG=/work/config.mk WORK_HOME=/out/run FLOW_VARIANT=base NUM_CORES=24 do-5_3_fillcell' > detailed.log 2>&1
