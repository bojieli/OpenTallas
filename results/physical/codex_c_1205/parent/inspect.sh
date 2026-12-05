#!/bin/bash
set -eu
k=$(echo /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/*refloor-1204/items/kv3_hgi/attempt_7/gen/kv3_hgi)
p=$(echo "$k"/run/results/asap7/*/base)
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$p:/in:ro" -v "$PWD:/out" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 2 -python -exit /out/inspect_parent.py
