#!/bin/bash
set -euo pipefail
lane=$(dirname "$PWD")
parent="$lane/../MERGED-DRC/rec/s81__ot_s81_kp4_dec_lp_core__54eccc63"
core="$lane/strict20/cores/ot_s81_kp4_dchn__3afdd80f"
export ADMITTED_DOCKER=$(command -v docker)
export PATH="$lane/strict-pinned/bin:$PATH"
zstd -qd -c "$parent/6_final.def.zst" > parent.def
zstd -qd -c "$core/6_final.def.zst" > dchn.def
python3 -c 'import json,sys; json.dump({"ot_s81_kp4_dchn":sys.argv[1]},open("core_map.json","w"))' "$core/6_final.odb"
export OT_MDRC_CORE_ODB_MAP="$PWD/core_map.json"
exec python3 -I "$lane/strict-pinned/tool/merged_gds_drc.py" run --parent-def "$PWD/parent.def" --design ot_s81_kp4_dec_lp_core --core "ot_s81_kp4_dchn=$PWD/dchn.def" --lef "$lane/strict20/out/p/lef/ot_s81_kp4_dchn.lef" --lef "$PWD/lef/ot_sram_1r1w2c_64x546_m1.lef" --lef "$PWD/lef/ot_sram_1r1w_32x546_m1.lef" --out "$PWD/merged" --mem-gb 60
