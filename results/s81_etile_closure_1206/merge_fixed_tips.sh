#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
kit=$root/etile_fixed_tips_export
out=$kit/merged_gds_drc
mkdir -p "$out"
test -f "$kit/native_binding_complete"
python3 -I - "$root" "$kit" "$out" <<'PY'
import json, sys
from pathlib import Path
root, kit, out = map(Path, sys.argv[1:])
sys.path.insert(0, str(root / "source/tools/die_plan"))
import merged_gds_drc as checker
plan = checker.kit_plan(kit)
expected = {
    "dsfd_qbank_N", "dsfd_qbank_S", "ot_s81_cfg7_seq",
    "ot_v41_rom_elem_q_qxpq_w10_gb_he", "ot_v41_rom_elem_q_qxpq_w10_gb_hw",
}
assert plan["required"] and not plan["no_core_gds"]
assert {m for m, _ in plan["cores"]} == expected
assert plan["allow_empty"] == "ot_rom_4096x72_m8|ot_rom_4096x274_m8"
dbs = {p.stem: str(p) for d in (root/"etile_seed/macros", root/"logic") for p in d.glob("*.odb")}
assert dbs.keys() == expected
(out/"core_odbs.json").write_text(json.dumps(dbs, indent=2)+"\n")
(out/"kit_plan.json").write_text(json.dumps(plan, indent=2)+"\n")
PY
export OT_MDRC_CORE_ODB_MAP="$out/core_odbs.json"
export OT_MDRC_HARD_CORES='^ot_v41_rom_elem_'
base=$kit/run/results/asap7/dp_ot_s81_etile__t1/base
sha256sum "$base/6_final.def" "$kit/macros/"*.{lef,gds} > "$out/inputs.sha256"
rc=0
python3 -I source/tools/die_plan/merged_gds_drc.py kit --kit "$kit" --out "$out" --mem-gb 40 || rc=$?
sha256sum -c "$out/inputs.sha256"
exit "$rc"
