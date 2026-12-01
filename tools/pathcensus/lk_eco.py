#!/usr/bin/env python3
"""lk_eco.py CENSUS_OUT_DIR [DB]: run lk_eco.tcl (TT, FF) in the kit session of a path_census output dir."""
import json, os, shlex, subprocess, sys
from pathlib import Path

out = Path(sys.argv[1]).resolve()
meta = json.loads((out / "meta.json").read_text())
base = (out / "session.tcl").read_text().split("\nsource /pc/path_census.tcl")[0]
db = sys.argv[2] if len(sys.argv) > 2 else ""
pads = os.environ.get("ECO_PADS", "0")
for corner in ("TT", "FF"):
    (out / f"eco{pads}_{corner}.tcl").write_text(base + "\nestimate_parasitics -placement\nsource /pc/lk_eco.tcl\neco_run\nexit\n")
    cmd = [x.replace("OT_CORNER=TT", f"OT_CORNER={corner}") for x in shlex.split(meta["cmd"])]
    cmd = [("ODB=" + str(Path(x[4:]).parent / db)) if db and x.startswith("ODB=") else x for x in cmd]
    i = cmd.index("-e")
    cmd[i:i] = ["-e", f"ECO_PADS={pads}"]
    cmd[-1] = f"/out/eco{pads}_{corner}.tcl"
    with open(out / f"eco{pads}_{corner}.log", "w") as log:
        rc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT).returncode
    print("ECO", corner, "rc", rc)
    for line in open(out / f"eco{pads}_{corner}.log", errors="replace"):
        if line.startswith("ECO "):
            print(line.rstrip())
