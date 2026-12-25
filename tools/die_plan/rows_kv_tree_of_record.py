#!/usr/bin/env python3
"""rows_kv_tree_of_record.py IN OUT REPORT [RECORD [DIE_DIR]] : bind the die clock tree of record
(clock.spine.tree_of_record) from DIE-TIMING's TREE_OF_RECORD.json after checking the three files' sha12 under the die
directory of the gated tree.  Die clock rows only, no type input."""
import hashlib, json, sys
from pathlib import Path

src, out, report = map(Path, sys.argv[1:4])
die = Path(sys.argv[5] if len(sys.argv) > 5 else "physical/die_plan/qwen_kvsys")
record = json.loads(Path(sys.argv[4] if len(sys.argv) > 4 else die / "plan_of_record/clock_tor_c0d7/TREE_OF_RECORD.json").read_text())
value = record["row"]["value"]
assert record["die"] == "qwen_kvsys" and record["row"]["path"] == "clock.spine.tree_of_record"
for key in ("tree_json", "ctree_v", "spef_tt"):
    got = hashlib.sha256((die / value[key]["path"]).read_bytes()).hexdigest()
    if not got.startswith(value[key]["sha12"]):
        raise SystemExit(f"{key}: sha {got[:12]} is not {value[key]['sha12']}")
plan = json.loads(src.read_text())
spine = plan["clock"]["spine"]
before = spine.get("tree_of_record")
spine["tree_of_record"] = value
out.write_text(json.dumps(plan, indent=1) + "\n")
report.write_text(json.dumps({"row": "tree_of_record", "before": before, "after": value}, indent=1) + "\n")
print("TREE_OF_RECORD bound")
