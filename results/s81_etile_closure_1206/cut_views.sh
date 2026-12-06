#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
work=$PWD/cut_views
mkdir -p "$work/macros"
ln etile_seed/macros/*.lef etile_seed/macros/*.gds logic/*.gds "$work/macros/"
python3 -I source/tools/die_plan/core_cut_keepout.py stage "$work" --select pin
cp "$work/core_cut_keepout.json" "$work/first.json"
python3 -I source/tools/die_plan/core_cut_keepout.py stage "$work" --select pin
python3 - "$work" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])
first=json.loads((p/"first.json").read_text())
second=json.loads((p/"core_cut_keepout.json").read_text())
assert [r["master"] for r in first["rows"] if r["status"]=="no_gds"]==["ot_rom_4096x72_m8"]
assert len(first["rows"])==6 and len(second["rows"])==6
assert all(r["status"]!="changed" for r in second["rows"])
PY
