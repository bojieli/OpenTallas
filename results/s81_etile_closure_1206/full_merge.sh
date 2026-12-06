#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
base=$root/etile_seed
case "$1" in
  seed) def=$base/run/results/asap7/dp_ot_s81_etile__t1/base/6_final.def ;;
  *) def=$(realpath "$2"); [[ $def = "$root"/* ]] ;;
esac
out=$root/merged_$1
mkdir -p "$out"
lefs=()
cores=()
for lef in "$base"/macros/*.lef; do
  lefs+=(--lef "$lef")
  master=$(basename "$lef" .lef)
  case "$master" in
    ot_rom_4096x72_m8) continue ;;
    ot_v41_rom_elem_q_qxpq_w10_gb_h[ew]) gds=$root/logic/$master.gds ;;
    *) gds=$base/macros/$master.gds ;;
  esac
  test -s "$gds"
  cores+=(--core "$master=$gds")
done
[[ ${#cores[@]} = 10 ]]
python3 - "$out/core_odbs.json" "$root" <<'PY'
import json, pathlib, sys
out, root = map(pathlib.Path,sys.argv[1:])
paths = list((root/"etile_seed/macros").glob("*.odb")) + list((root/"logic").glob("*.odb"))
assert len(paths) == 5
out.write_text(json.dumps({p.stem:str(p) for p in paths},indent=2)+"\n")
PY
export OT_MDRC_CORE_ODB_MAP="$out/core_odbs.json"
sha256sum "$def" "$base"/macros/*.lef "$base"/macros/*.gds "$root"/logic/*.gds > "$out/merge_inputs.sha256"
rc=0
python3 -I source/tools/die_plan/merged_gds_drc.py run --parent-def "$def" --design ot_s81_etile__t1 \
  "${lefs[@]}" "${cores[@]}" --allow-empty 'ot_rom_4096x(72|274)_m8' --out "$out" --mem-gb 40 || rc=$?
sha256sum -c "$out/merge_inputs.sha256"
exit "$rc"
