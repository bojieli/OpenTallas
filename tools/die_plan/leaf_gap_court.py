#!/usr/bin/env python3
"""leaf_gap_court.py -- leaf_resite court with a lane-to-macro gap that also holds for the lanes the court does not move.

  PSL_OBS_GAP=30.24 leaf_gap_court.py court PLAN OUT REPORT --types RE [--anywhere --add-stage --reach ...]   (any leaf_resite args)
  leaf_gap_court.py gap PLAN TYPE_RE [--min UM]       static gap check: min lane-to-macro (um) of each matching type; exit 1 under --min

Why (PLACE-S81-LEAF 12-10, measured): the court moves only the lanes that intrude the vn court and seats those at leaf_regrid.OBS_GAP; every
other lane keeps its base gap (t72 lane 11 stayed 14.04 um from the SRAM bank u_b0 while the arm asked for 23.76 um).  Routing demand of a lane
channel facing vn_a / vn_b is 22-23 um (pins on the facing face 883-916 / 52 tracks x 1.25, PD-LINT).  Here a lane closer than the gap to ANY
non-lane macro (SRAM banks, vn, vq ...) is an intruder as well, so it is re-seated at the gap or the court refuses (no slot = outline growth)."""
import math
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1])]

OLD = '''def intruders(t, rect):
    return sorted((n for n, h in lanes_of(t).items() if hit(lbox_of(h), rect, -0.01)),'''
NEW = '''def intruders(t, rect):
    _oth = [b[1:] for b in H.boxes(t) if not H.LN.search(b[0])]
    return sorted((n for n, h in lanes_of(t).items() if hit(lbox_of(h), rect, -0.01) or any(hit(lbox_of(h), o, LR.OBS_GAP - 1e-6) for o in _oth)),'''


def patched_source(src):
    if OLD not in src:
        raise ValueError("leaf_gap_court: leaf_resite.intruders changed; patch needs a refresh")
    return src.replace(OLD, NEW, 1)


def _gap(a, b):
    dx, dy = max(a[0] - b[2], b[0] - a[2], 0.0), max(a[1] - b[3], b[1] - a[3], 0.0)
    return math.hypot(dx, dy) if dx > 0 and dy > 0 else max(dx, dy)


def min_lane_gap(t):
    """-> (min um, (lane number, macro name)) of lane box to any non-lane box of type dict t"""
    import leaf_resite as X
    H = X.H
    lanes = {n: X.lbox_of(h) for n, h in X.lanes_of(t).items()}
    oth = {b[0]: b[1:] for b in H.boxes(t) if not H.LN.search(b[0])}
    best = (1e9, None)
    for n, b in lanes.items():
        for m, o in oth.items():
            g = _gap(b, o)
            if g < best[0]:
                best = (g, (n, m))
    return best


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "gap":
        import json
        import re
        plan, rex = argv[1], argv[2]
        lim = float(argv[argv.index("--min") + 1]) if "--min" in argv else None
        P = json.load(open(plan))["partition_types"]
        bad = 0
        for name, t in sorted(P.items()):
            if re.search(rex, name) and t.get("hard_cores"):
                g, who = min_lane_gap(t)
                print("%s min lane-to-macro %.2f um %s" % (name, g, who))
                bad += lim is not None and g < lim - 1e-6
        return 1 if bad else 0
    import leaf_regrid as LR
    LR.OBS_GAP = float(os.environ["PSL_OBS_GAP"])
    path = str(HERE / "leaf_resite.py")
    src = patched_source(Path(path).read_text())
    sys.argv = [path] + argv
    exec(compile(src, path, "exec"), {"__name__": "__main__", "__file__": path})
    return 0


if __name__ == "__main__":
    sys.exit(main())
