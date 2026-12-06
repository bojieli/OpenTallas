#!/bin/bash
set -eu
kit=$(cd ../router && pwd)
def="$kit/run/results/asap7/dp_kv3_pc_v1__cl23f6a148/base/6_final.def"
test -s "$def"
image=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
args=()
for lef in "$kit"/macros/*.lef; do args+=(--lef "$lef"); done
for m in qkd_kvs_pcc qkd_kvs_pcf; do
    test -s "$kit/macros/$m.gds"
    args+=(--core "$m=$kit/macros/$m.gds")
done
python3 -I "$kit/merged_gds_drc.py" run --design kv3_pc_v1__cl23f6a148 --parent-def "$def" "${args[@]}" --allow-empty '^ot_rom_' --image "$image" --out "$PWD/strict_merged"
