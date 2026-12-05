#!/bin/bash
set -eu
k=$(echo /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/*refloor-1204/items/kv3_hgi/attempt_7/gen/kv3_hgi)
dir=/srv/opentallas-scratch2/claude/COREGDS-PACK
for m in kv3_head_eighth_e1 kv3_head_eighth_e5; do
    meta=$(echo "$dir/${m}__"*.gds.json)
    f=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["db"])' "$meta")
    h=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["db_sha256"])' "$meta")
    sha256sum -c <<< "$h  $f"
    python3 -I "$k/merged_gds_drc.py" core-gds --db "$f" --master "$m" --view-lef "$k/macros/$m.lef" --out "$PWD/$m.gds" --mem-gb 32
done
