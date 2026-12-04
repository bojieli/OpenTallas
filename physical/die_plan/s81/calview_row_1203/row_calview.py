#!/usr/bin/env python3
"""S81-CALVIEW row (PREPARED, not ROW-READY): bind the two-flop ot_s81_sstn_base566 timing view of the signed core db f13e2df9.
Carries the view directory and the netlist-depth sidecars; ops = pointer_ops.json (plan_ops.v1 replace, old checked).
row_gate.py gate ... --row script:<this file>"""
import hashlib, json, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
C = "physical/die_plan/s81/cores/views"
src, out, report = sys.argv[1:4]
# base566 is a new view directory (all files); payload536 / rstg already exist in the tree with the same libs (their MANIFEST.json
# differs between trees), so only the netlist depth sidecar is added there -- it binds the tree's lib bytes by sha256
for name, only in (("ot_s81_sstn_base566", None), ("ot_s81_sstn_payload536", "station_depth.json"), ("dsfd_rstg", "station_depth.json")):
    dst = Path.cwd() / C / name
    dst.mkdir(parents=True, exist_ok=True)
    for f in sorted((HERE / "views" / name).iterdir()):
        if only and f.name != only:
            continue
        if (dst / f.name).exists():
            assert (dst / f.name).read_bytes() == f.read_bytes(), ("tree holds other bytes", str(dst / f.name))
        else:
            shutil.copyfile(f, dst / f.name)
    side = json.loads((dst / "station_depth.json").read_text())
    for n, s in side["view_lib_sha256"].items():
        assert hashlib.sha256((dst / n).read_bytes()).hexdigest() == s, ("sidecar does not cover the tree lib", name, n)
dst = Path.cwd() / C / "dsfd_qbank_S_prov_1101"
side = json.loads((HERE / "qbank_S_station_depth.json").read_text())
for n, s in side["view_lib_sha256"].items():
    assert hashlib.sha256((dst / n).read_bytes()).hexdigest() == s, ("sidecar does not cover the tree lib", "dsfd_qbank_S", n)
if not (dst / "station_depth.json").exists():
    shutil.copyfile(HERE / "qbank_S_station_depth.json", dst / "station_depth.json")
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
