#!/bin/bash
set -eu
d=/srv/opentallas-scratch2/claude/COREGDS-PACK
k=$(echo /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/*refloor-1204/items/kv3_hgi/attempt_7/gen/kv3_hgi)
name=kv3_head_eighth_e2
old=$(echo "$d/${name}__04a8f2f4c0a8.gds")
odb=$(echo "$d/odb/${name}__2818b490504c.odb")
python3 -I "$k/merged_gds_drc.py" core-gds --db "$odb" --master "$name" --view-lef "$k/macros/$name.lef" --out "$PWD/reexport.gds" --mem-gb 32
python3 -I normalized_gds.py "$old" reexport.gds > normalized.json
