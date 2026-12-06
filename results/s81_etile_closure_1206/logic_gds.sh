#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
master=ot_v41_rom_elem_q_qxpq_w10_gb_$1
sha256sum "logic/$master.odb" "etile_seed/macros/$master.lef" > "logic/$master.inputs.sha256"
python3 -I source/tools/die_plan/merged_gds_drc.py core-gds \
  --db "logic/$master.odb" --master "$master" --lef logic/ot_rom_4096x274_m8.lef \
  --view-lef "etile_seed/macros/$master.lef" --out "logic/$master.gds" --mem-gb 24
sha256sum -c "logic/$master.inputs.sha256"
