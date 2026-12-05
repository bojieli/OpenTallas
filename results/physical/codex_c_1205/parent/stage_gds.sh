#!/bin/bash
set -eu
k=$(echo /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/*refloor-1204/items/kv3_hgi/attempt_7/gen/kv3_hgi)
for key in kv_cland_w1057_ew_94a44__3b7aecc7 kv_cland_w1560_ew_0433f__963f7cb7; do
    master=${key%__*}
    dir="$PWD/cores/$key"
    cmp "$dir/signoff.json" "$k/macros/landing/$master/signoff.json"
    sha=$(sha256sum "$dir/6_final.odb" | cut -d' ' -f1)
    test "${sha:0:8}" = "${key##*__}"
    python3 -I "$k/merged_gds_drc.py" core-gds --db "$dir/6_final.odb" --master "$master" --view-lef "$k/macros/$master.lef" --out "$dir/$master.gds" --mem-gb 24
done
python3 -I verify_gds.py "$k"
