#!/bin/bash
set -euo pipefail
lane=$(dirname "$PWD")
parent="$lane/../MERGED-DRC/rec/s81__ot_s81_kp4_dec_lp_core_front3__ad1d5624"
export ADMITTED_DOCKER=$(command -v docker)
export PATH="$lane/strict-pinned/bin:$PATH"
export OT_MDRC_CORE_ODB_MAP="$lane/strict-regenerated/core_map.json"
zstd -qd -c "$parent/6_final.def.zst" > parent.def
exec python3 -I "$lane/strict-pinned/tool/merged_gds_drc.py" run --parent-def "$PWD/parent.def" --design ot_s81_kp4_dec_lp_core_front3 --core "ot_s81_kp4_dchn=$lane/strict-regenerated/merged/core_ot_s81_kp4_dchn.gds" --lef "$lane/strict-pinned/out-front3/p/lef/ot_s81_kp4_dchn.lef" --lef "$lane/strict-regenerated/lef/ot_sram_1r1w2c_64x546_m1.lef" --lef "$lane/strict-regenerated/lef/ot_sram_1r1w_32x546_m1.lef" --out "$PWD/merged" --mem-gb 60
