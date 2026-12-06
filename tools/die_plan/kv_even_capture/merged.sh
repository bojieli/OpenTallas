#!/usr/bin/env bash
set -euo pipefail
rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)
tool=$rt/tools/die_plan/merged_gds_drc.py
sha256sum "$tool" > merged.tool.sha256
python3 - "$tool" <<'PY'
import importlib.util
import json
from pathlib import Path
import sys
p = Path(sys.argv[1])
sys.path.insert(0, str(p.parent))
spec = importlib.util.spec_from_file_location("merged_gate", p)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)
plan = gate.kit_plan(Path.cwd())
Path("merged.inputs.json").write_text(json.dumps(plan, indent=2, default=str)+"\n")
views = plan["corridor_views"]
expected = {"kv3_head_eighth_e0", "kv3_head_eighth_e2", "kv3_head_eighth_e6"}
if (set(views) != expected or plan["allow_empty"] or plan["no_core_gds"]
        or any(v["verdict"] != "PASS" or v["empty_cells"] != [] for v in views.values())):
    raise SystemExit("Missing filled and gated head-eighth layout")
PY
exec python3 "$tool" kit --kit "$PWD" --out "$PWD/merged_gds_drc" --mem-gb 56
