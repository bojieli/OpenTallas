#!/usr/bin/env python3
"""lk_whatif.py (PATHCENSUS 11-29): run lk_whatif.tcl TT + FF on a path_census session of one kit (same DB, same kit session).
    lk_whatif.py CENSUS_OUT_DIR      (a directory path_census.py wrote: session.tcl + meta.json)"""
import json, shlex, subprocess, sys
from pathlib import Path

out = Path(sys.argv[1]).resolve()
meta = json.loads((out / "meta.json").read_text())
base = (out / "session.tcl").read_text().split("\nsource /pc/path_census.tcl")[0]
db = sys.argv[2] if len(sys.argv) > 2 else ""  # e.g. 4_cts.odb when the census db is gone
for corner in ("TT", "FF"):
    (out / f"lk_{corner}.tcl").write_text(base + f"\nsource /pc/lk_whatif.tcl\nlk_run /out/lk_{corner}.tsv\nexit\n")
    cmd = [x.replace("OT_CORNER=TT", f"OT_CORNER={corner}") for x in shlex.split(meta["cmd"])]
    if db:
        cmd = [("ODB=" + str(Path(x[4:]).parent / db)) if x.startswith("ODB=") else x for x in cmd]
    cmd[-1] = f"/out/lk_{corner}.tcl"
    with open(out / f"lk_{corner}.log", "w") as log:
        rc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT).returncode
    print("LK", corner, "rc", rc)
tt = {l.split("\t")[2]: l.split("\t") for l in open(out / "lk_TT.tsv") if l.startswith("K")}
ff = {l.split("\t")[2]: l.split("\t") for l in open(out / "lk_FF.tsv") if l.startswith("K")}
import collections, re
c = collections.defaultdict(list)
for pin, t in tt.items():
    if pin not in ff:
        continue
    port = re.sub(r"\[\d+\]", "", pin.rsplit("/", 1)[1])
    c[port].append((float(t[5]), float(ff[pin][5]), float(t[6]), float(ff[pin][6])))
print("port pins | setup_now_min hold_now_min | setup_if_wire_min hold_if_wire_min | wire: setup>=-42 hold>=0 both")
for port, v in sorted(c.items()):
    print(port, len(v), "|", min(x[2] for x in v), min(x[3] for x in v), "|", min(x[0] for x in v), min(x[1] for x in v), "|",
          sum(x[0] >= -42 for x in v), sum(x[1] >= 0 for x in v), sum(x[0] >= -42 and x[1] >= 0 for x in v))
