#!/usr/bin/env python3
"""S81-NNCORE row: dsfd_node_NNfd view of core 4bcf0ec3.  Accepts a plan with or without the S81-NNFD-R3 row (guarded on every pointer)."""
import hashlib, json, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
NEW = "physical/die_plan/s81/pin_eol_fix_views_1203/dsfd_node_NNfd_63602bf2"
src, out, report = sys.argv[1:4]
dst = Path.cwd() / NEW
dst.mkdir(parents=True, exist_ok=True)
for f in (HERE / "view").iterdir():
    if not (dst / f.name).exists():
        shutil.copyfile(f, dst / f.name)
assert hashlib.sha256((dst / "dsfd_node_NNfd.lef").read_bytes()).hexdigest() == "63602bf265033b87a7a88971e37689bca2cbd778e583f6e037aeaf0009153ae0"
raw = json.loads(Path(src).read_text())
A = json.loads((HERE / "view/pointer_ops_from1b30415d.json").read_text())["ops"]
B = json.loads((HERE / "view/pointer_ops_from78f50193.json").read_text())["ops"]
n = 0
for a, b in zip(A, B):
    assert a["path"] == b["path"] and a["value"] == b["value"]
    parts = [p.replace("~1", "/").replace("~0", "~") for p in a["path"].split("/")[1:]]
    t = raw
    for p in parts[:-1]:
        t = t[int(p)] if isinstance(t, list) else t[p]
    k = int(parts[-1]) if isinstance(t, list) else parts[-1]
    assert t[k] in (a["old"], b["old"]), ("stale", a["path"], t[k])
    t[k] = a["value"]
    n += 1
assert n == len(A) == 1032
Path(out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
Path(report).write_text(json.dumps(dict(row="S81-NNCORE", applied=n, intended_drops=[])) + "\n")
print("NNCORE_ROW applied", n)
