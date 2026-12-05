#!/bin/bash
# Run under ot-run on epyc7. Usage: bash merge_parent.sh KIT FINAL_DEF OUTPUT_DIR
set -euo pipefail
kit=$(realpath "${1:?supply parent kit}")
parent=$(realpath "${2:?supply routed DEF}")
out=${3:?supply private output directory}
base=/dev/shm/CODEX-C/hier_gds
test -s "$parent"
test -s "$base/odb_map.json"
export OT_CORE_GDS_PACK="$base"
export OT_MDRC_CORE_ODB_MAP="$base/odb_map.json"
(cd "$kit/macros"; sha256sum --check "$base/epyc9.sha" >/dev/null)
args=()
for lef in "$kit"/macros/*.lef; do
    name=$(basename "$lef" .lef)
    gds="$base/$name.gds"
    test -s "$gds" && test -s "$gds.json"
    args+=(--lef "$lef" --core "$name=$gds")
done
exec python3 -I /srv/opentallas-scratch3/claude/CODEX-C/repo/tools/die_plan/merged_gds_drc.py run --parent-def "$parent" --design kv3_hgi_part "${args[@]}" --out "$out" --mem-gb 128
