#!/usr/bin/env python3
"""S81-CALVIEW row (PREPARED, not ROW-READY): bind the two-flop ot_s81_sstn_base566 timing view of the signed core db f13e2df9.
Carries the view directory and the netlist-depth sidecars; ops = pointer_ops.json (plan_ops.v1 replace, old checked).
row_gate.py gate ... --row script:<this file>"""
import hashlib, json, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "physical/die_plan/s81/cores/views"
src, out, report = sys.argv[1:4]
for name in ("ot_s81_sstn_base566", "ot_s81_sstn_payload536", "dsfd_rstg"):
    dst = Path.cwd() / C / name
    dst.mkdir(parents=True, exist_ok=True)
    for f in sorted((HERE / "views" / name).iterdir()):
        if (dst / f.name).exists():
            assert (dst / f.name).read_bytes() == f.read_bytes(), ("tree holds other bytes", str(dst / f.name))
        else:
            shutil.copyfile(f, dst / f.name)
man = json.loads((HERE / "views/ot_s81_sstn_base566/MANIFEST.json").read_text())
for n, s in man["files"].items():
    assert hashlib.sha256((Path.cwd() / C / "ot_s81_sstn_base566" / n).read_bytes()).hexdigest() == s, n
raw = json.loads(Path(src).read_text())
ops = json.loads((HERE / "pointer_ops.json").read_text())["ops"]
for op in ops:
    parts = [p.replace("~1", "/").replace("~0", "~") for p in op["path"].split("/")[1:]]
    t = raw
    for p in parts[:-1]:
        t = t[int(p)] if isinstance(t, list) else t[p]
    k = int(parts[-1]) if isinstance(t, list) else parts[-1]
    assert t[k] == op["old"], ("stale", op["path"], t[k])
    t[k] = op["value"]
assert len(ops) == 660, len(ops)
Path(out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
Path(report).write_text(json.dumps(dict(row="S81-CALVIEW-BASE566-VIEW", applied=len(ops), intended_drops=[])) + "\n")
print("S81_CALVIEW_ROW applied", len(ops))
