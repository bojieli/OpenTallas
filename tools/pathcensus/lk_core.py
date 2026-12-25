#!/usr/bin/env python3
"""lk_core.py KIT OUT [cts|place]  (KV-LOCKUP 11-30): path_census session of the kit, then lk_core.tcl TT (setup) and FF (hold):
every latch that drives a hard-core input is removed in memory and the same pins are re-timed.  Read-only on the kit.
LK_MODE=coretap additionally moves the flop that fed each removed latch to the core's clock net."""
import json, shlex, subprocess, sys
from pathlib import Path
me = Path(__file__).resolve().parent
import os
mode = os.environ.get("LK_MODE", "")
kit, out = sys.argv[1], Path(sys.argv[2]).resolve()
stage = sys.argv[3] if len(sys.argv) > 3 else "cts"
out.mkdir(parents=True, exist_ok=True)
r = subprocess.run([sys.executable, "-I", str(me / "path_census.py"), "--kit", kit, "--out", str(out), "--stage", stage, "--paths", "1"])
meta = json.loads((out / "meta.json").read_text())
text = (out / "session.tcl").read_text()
base = text.split("\nsource /pc/path_census.tcl")[0]
for corner in ("TT", "FF"):
    (out / f"lk_{corner}.tcl").write_text(base + f"\nestimate_parasitics -placement\nsource /pc/lk_core.tcl\nlk_run /out/lk_{corner}.tsv\nexit\n")
    cmd = [x.replace("OT_CORNER=TT", f"OT_CORNER={corner}") for x in shlex.split(meta["cmd"])]
    cmd[-1] = f"/out/lk_{corner}.tcl"
    if mode:
        i = cmd.index("-e"); cmd[i:i] = ["-e", f"LK_MODE={mode}"]
    with open(out / f"lk_{corner}.log", "w") as log:
        rc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT).returncode
    print("LK", out.name, corner, "rc", rc, "stage", meta["stage"], meta["odb"])
    for line in open(out / f"lk_{corner}.log", errors="replace"):
        if line.startswith(("LK", "Error")):
            print(line.rstrip())
    sys.stdout.flush()
