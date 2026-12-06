#!/bin/bash
set -euo pipefail
cd /out/merged
for role in merged parent_only macros_only; do
    [[ $(find win -maxdepth 1 -name "${role}_*.gds" -type f | wc -l) -eq 25 ]]
    test -s "win/${role}_windows.json"
done
[[ $(find win -maxdepth 1 -name 'macros_only_*.lyrdb' -type f | wc -l) -eq 25 ]]
printf '%s\n' "$PWD"/win/{merged,parent_only}_*.gds |
    xargs -P 3 -I{} bash -c 'f=$1; klayout -b -r /out/merged/beol.lydrc -rd in_gds="$f" -rd report_file="${f%.gds}.lyrdb" > "${f%.gds}.log" 2>&1' _ {}
[[ $(find win -maxdepth 1 -name '*.lyrdb' -type f | wc -l) -eq 75 ]]
klayout -b -r /work/merged_gds_drc_pya.py -rd mode=shorts -rd win_dir=/out/merged/win > win/shorts.log 2>&1
klayout -b -r /tools/inventory_pya.py -rd gds_path=/out/merged/merged.gds -rd design_name=s81p_ot_s81sl_leaf__t74 -rd policy_path=/out/initial_owner_status.json -rd count_path=/out/empty_hierarchy.json
python3 -I /tools/judge.py
