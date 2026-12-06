#!/bin/bash
set -euo pipefail
d=/srv/opentallas-scratch2/claude/CODEX2-SERDES
def=$(realpath -e "${1:?candidate DEF}")
out=$(realpath -m "${2:?output directory}")
m=$d/combined_kit/macros
if [ "$#" -ne 2 ]; then exit 2; fi
if [ "$def" -ef "$d/merged/input/parent.def" ]; then echo "candidate flow requires edited routed DEF" >&2; exit 2; fi
expected=257218c991a23d0004730cd7180a39fb80645d18716226dffcc7f840572feed5
echo "$expected  $m/ot_s81_kp4_dchn.lef" | sha256sum --check --status
core="$d/merged/pack/ot_s81_kp4_dchn__257218c991a2.gds"
args=()
for f in "$m"/*.lef; do args+=(--lef "$f"); done
export OT_MDRC_CORE_ODB_MAP="$d/merged/input/core_map.json"
exec python3 -I "$d/src/tools/die_plan/merged_gds_drc.py" run --parent-def "$def" --design s81p_serdes__t13 --core "ot_s81_kp4_dchn=$core" "${args[@]}" --allow-empty '^(ot_sram_1r1w2c_64x546_m1|ot_sram_1r1w_32x546_m1|ot_s81_pma_rxm|ot_s81_pma_txm)$' --out "$out" --mem-gb 72

