#!/usr/bin/env python3
"""station_gate_wire.py KITDIR TYPE -- add the blocking placed-db station gate to an existing kit (before CTS).  File times of
pre_cts.tcl are kept, so make re-runs nothing earlier.  Refuses a kit already wired."""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import station_gate_rules as R  # noqa: E402

FILES = ("station_gate_db.py", "station_gate_rules.py", "station_gate_routed.txt", "station_gate_released.txt")


def wire(kit, tn):
    pre = Path(kit) / "pre_cts.tcl"
    text = pre.read_text()
    if "STATION-GATE" in text:
        raise SystemExit(f"{pre}: already wired")
    st = pre.stat()
    for f in FILES:
        shutil.copyfile(HERE / f, Path(kit) / f)
    pre.write_text(R.db_hook(tn) + text)
    os.utime(pre, (st.st_atime, st.st_mtime))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__); sys.exit(2)
    wire(sys.argv[1], sys.argv[2])
    print("station gate wired", sys.argv[1], sys.argv[2])
