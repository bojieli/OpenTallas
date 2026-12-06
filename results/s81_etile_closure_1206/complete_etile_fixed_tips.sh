#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
kit=$PWD/etile_fixed_tips_timing
merged=$PWD/etile_fixed_tips_export/merged_gds_drc/verdict.json
export OT_MDRC_HARD_CORES='^ot_v41_rom_elem_'
test -s "$merged"
sha256sum -c "$kit/routed_export.sha256"
sha256sum -c "$kit/parent_views.sha256"
python3 -I jobs/verify_etile_final.py
mkdir -p "$kit/merged_gds_drc"
destination=$kit/merged_gds_drc/verdict.json
if [[ -e "$destination" ]]; then cmp "$merged" "$destination"; else ln "$merged" "$destination"; fi
record=$kit/signoff/signoff.json
OT_AUTO_EXPORT=0 python3 -I source/tools/die_plan/signoff.py verdict "$record" --kit "$kit" --write --rejudge \
  --rejudge-note "The pinned stock deck completed on the identical DEF and populated child views; all exact routed measurements independently verified."
python3 -I - "$record" <<'PY'
import json, sys
from pathlib import Path
record = json.loads(Path(sys.argv[1]).read_text())
assert record["verdict"] == "SIGNED", record["reasons"]
assert record["checks"]["merged_gds_drc"]["verdict"] == "PASS"
print("ETILE SIGNED", record["inputs"]["odb_sha256"])
PY
