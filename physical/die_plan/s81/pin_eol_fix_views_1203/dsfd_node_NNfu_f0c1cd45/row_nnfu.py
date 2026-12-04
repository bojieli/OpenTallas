#!/usr/bin/env python3
"""COL-TIPFIX row: dsfd_node_NNfu view of the tip-repaired bound d85 core (run from the repo root; this dir is physical/die_plan/s81/pin_eol_fix_views_1203/...)."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
NEW = "physical/die_plan/s81/pin_eol_fix_views_1203/dsfd_node_NNfu_f0c1cd45"
src, out, report = sys.argv[1:4]
assert (Path.cwd() / NEW / "dsfd_node_NNfu.lef").is_file(), "view dir missing in cwd"
raw = json.loads(Path(src).read_text())
ops = json.loads((HERE / "pointer_ops.json").read_text())["ops"]
n = 0
for op in ops:
    parts = [p.replace("~1", "/").replace("~0", "~") for p in op["path"].split("/")[1:]]
    t = raw
    for p in parts[:-1]:
        t = t[int(p)] if isinstance(t, list) else t[p]
    kk = int(parts[-1]) if isinstance(t, list) else parts[-1]
    assert t[kk] == op["old"], ("stale", op["path"], t[kk])
    assert (Path.cwd() / op["value"]).is_file(), op["value"]
    t[kk] = op["value"]
    n += 1
assert n == 1008
Path(out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
Path(report).write_text(json.dumps(dict(row="COL-TIPFIX-NNFU", applied=n, intended_drops=[])) + "\n")
print("COL_TIPFIX_NNFU_ROW applied", n)
