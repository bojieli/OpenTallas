#!/usr/bin/env python3
"""S81-NNCORE row: dsfd_node_LLd view of the repaired d85 core."""
import hashlib, json, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
NEW = "physical/die_plan/s81/pin_eol_fix_views_1203/dsfd_node_LLd_8875ae76"
src, out, report = sys.argv[1:4]
dst = Path.cwd() / NEW
dst.mkdir(parents=True, exist_ok=True)
for f in (HERE / "view").iterdir():
    if not (dst / f.name).exists():
        shutil.copyfile(f, dst / f.name)
assert hashlib.sha256((dst / "dsfd_node_LLd.lef").read_bytes()).hexdigest() == "8875ae76ba1044bef09eaebff60f94f28c6d051070815b2485f4933d05fb32fd"
raw = json.loads(Path(src).read_text())
ops = json.loads((HERE / "view/pointer_ops.json").read_text())["ops"]
n = 0
for op in ops:
    parts = [p.replace("~1", "/").replace("~0", "~") for p in op["path"].split("/")[1:]]
    t = raw
    for p in parts[:-1]:
        t = t[int(p)] if isinstance(t, list) else t[p]
    k = int(parts[-1]) if isinstance(t, list) else parts[-1]
    assert t[k] == op["old"], ("stale", op["path"], t[k])
    t[k] = op["value"]
    n += 1
assert n == 144
Path(out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
Path(report).write_text(json.dumps(dict(row="S81-NNCORE-LLD", applied=n, intended_drops=[])) + "\n")
print("NNCORE_LLD_ROW applied", n)
