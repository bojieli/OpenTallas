#!/bin/bash
set -eu
p=$PWD/postkit
args=()
for m in "$p"/macros/*.lef; do
    master=$(basename "$m" .lef)
    g=$(python3 -c 'import json,sys; print(json.load(open("core_inventory.json"))[sys.argv[1]]["gds"])' "$master")
    args+=(--lef "$m" --core "$master=$g")
done
python3 -I "$p/merged_gds_drc.py" run --parent-def "$PWD/run/results/asap7/dp_kv3_hgi/base/6_final.def" --design kv3_hgi_part "${args[@]}" --out "$PWD/merged" --mem-gb 128
