#!/usr/bin/env python3
"""station_spread_install.py -- put STATION-SPREAD (station_spread.tcl, POST_GLOBAL_PLACE hook) into an EXISTING kit before placement.

New kits get it from gen_phys.station_spread_lines (default on).  For a kit generated before that:

  station_spread_install.py KITDIR [--min-bits N] [--span-um U] [--bits-per-um B] [--reach-um R] [--re REGEX] [--dry-run]

Copies station_spread.tcl (from this file's directory) into KITDIR, and appends to KITDIR/config.mk the same lines the generator
writes: the kit's effective POST_GLOBAL_PLACE_TCL (last assignment; an override export wins) becomes OT_STSPREAD_PREV_POST_GPL
and still runs first, then POST_GLOBAL_PLACE_TCL = /work/station_spread.tcl.  config.mk keeps its mtime (make must not redo synth
/ floorplan); the old copy is kept as config.mk.pre_stspread.  Refuses a kit that already has the hook (exit 2).  Must run before
3_3 global placement starts; a kit already past 3_3 needs placement re-run from 3_3 for the hook to act.
Exit 0 = installed (or dry run), 2 = usage / input error.
"""
import os
import re
import shutil
import sys
from pathlib import Path

HOOK = "/work/station_spread.tcl"
RX = re.compile(r"(override\s+)?export\s+POST_GLOBAL_PLACE_TCL\s*[:?]?=\s*(.*?)\s*$")
OPTS = {"--min-bits": "OT_STSPREAD_MIN_BITS", "--span-um": "OT_STSPREAD_SPAN_UM", "--bits-per-um": "OT_STSPREAD_BITS_PER_UM",
        "--min-um": "OT_STSPREAD_MIN_UM", "--reach-um": "OT_STSPREAD_REACH_UM", "--re": "OT_STSPREAD_RE"}


def prev_hook(lines):
    """effective POST_GLOBAL_PLACE_TCL of a config.mk: (value, override?)"""
    prev, ovr = "", False
    for line in lines:
        m = RX.match(line)
        if m and (m.group(1) or not ovr):
            prev, ovr = m.group(2), bool(m.group(1)) or ovr
    return prev, ovr


def install_lines(lines, knobs):
    prev, ovr = prev_hook(lines)
    if prev == HOOK or any(ln.startswith("export OT_STSPREAD_PREV_POST_GPL") for ln in lines):
        return None
    out = ["# STATION-SPREAD (station_spread_install.py, STATION-FIX-TOOL 12-26): wide station / landing-pad ranks on lines across their hop after GPL"]
    out += [f"export {k} = {v}" for k, v in knobs.items()]
    return out + [f"export OT_STSPREAD_PREV_POST_GPL = {prev}", ("override " if ovr else "") + f"export POST_GLOBAL_PLACE_TCL = {HOOK}"]


def main(argv):
    args = list(argv)
    knobs = {}
    for o, k in OPTS.items():
        if o in args:
            i = args.index(o)
            if i + 1 >= len(args):
                print(f"{o} needs a value", file=sys.stderr)
                return 2
            knobs[k] = args[i + 1]
            del args[i:i + 2]
    dry = "--dry-run" in args
    args = [a for a in args if a != "--dry-run"]
    if len(args) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    kd = Path(args[0])
    cfgp = kd / "config.mk"
    src = Path(__file__).resolve().with_name("station_spread.tcl")
    if not cfgp.is_file() or not src.is_file():
        print(f"station_spread_install: missing {cfgp if not cfgp.is_file() else src}", file=sys.stderr)
        return 2
    text = cfgp.read_text()
    add = install_lines(text.splitlines(), knobs)
    if add is None:
        print("station_spread_install: config.mk already runs station_spread.tcl", file=sys.stderr)
        return 2
    print("\n".join(add))
    if dry:
        return 0
    st = cfgp.stat()
    bak = kd / "config.mk.pre_stspread"
    if not bak.exists():
        shutil.copy2(cfgp, bak)
    shutil.copyfile(src, kd / "station_spread.tcl")
    cfgp.write_text(text + ("" if text.endswith("\n") or not text else "\n") + "\n".join(add) + "\n")
    os.utime(cfgp, (st.st_atime, st.st_mtime))
    print(f"station_spread_install: {kd}: installed (prev POST_GLOBAL_PLACE_TCL {prev_hook(text.splitlines())[0] or '-'})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
