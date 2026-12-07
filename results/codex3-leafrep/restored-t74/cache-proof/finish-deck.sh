#!/bin/bash
set -euo pipefail
cd /out/merged
klayout -b -r /work/merged_gds_drc_pya.py -rd mode=shorts -rd win_dir=/out/merged/win > win/shorts.log 2>&1
klayout -b -r /tools/inventory_pya.py -rd gds_path=/out/merged/merged.gds     -rd design_name=s81p_ot_s81sl_leaf__t74 -rd policy_path=/out/initial_owner_status.json     -rd count_path=/out/empty_hierarchy.json
python3 -I /tools/judge.py
