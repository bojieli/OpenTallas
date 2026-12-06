#!/bin/bash
set -euo pipefail
export OT_MGD_JOBS=4
base=(run/results/asap7/*/base)
args=(run --parent-def "${base[0]}/6_final.def" --design dp_sle_su_l1__cl5ea486db --out merged_full_nodefdup --mem-gb 88 --image openroad/orfs:asap7lock-ot6 --allow-empty '^ot_sram_1r1w2c_128x64_m1$')
for i in 4 5 6 7; do
 master=qfd_qc_su_lane_w_l$i
 child=children/$master.def
 test -s "$child"
 args+=(--lef "macros/$master.lef" --core "$master=$child")
done
sha256sum "${base[0]}/6_final.def" children/*.def children/*.signoff.json macros/*.lef > merged_inputs.sha256
python3 -I tools/merged_gds_drc.py "${args[@]}"
