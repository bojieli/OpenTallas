#!/usr/bin/env python3
"""view_pin_gap.py VIEWDIR [--tech TECH.lef] [--min LAYER=um ...] [--out OUT.json] [--types a,b]

REPORT ONLY (DIE-QC2 12-22, COORD): in the counted block views, two pins of DIFFERENT names whose shapes on one layer are closer than
the layer's minimum spacing (default: SPACING of the LAYER in --tech, else 0.032 um on M7) are a defect of the block's pin
placement that the plan and the block's own routing DRC do not see (QC: 27 M7 tip-to-tip pairs 0.004-0.033 um, block DRC 0).
Only SIGNAL / CLOCK pins are compared (USE POWER / GROUND are skipped).  Exit code is always 0 unless the view cannot be read (2);
the report lists type, layer, pins, gap and both rectangles (type frame, um).
"""
import argparse
import collections
import json
import os
import re
import sys

RECT = re.compile(r"\bRECT\s+(?:MASK\s+\d+\s+)?([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)")
DEFAULT_MIN = {"M7": 0.032}


def tech_spacing(path):
    """{layer: first plain SPACING} of a tech LEF (the line `SPACING x ;` inside LAYER Mn)"""
    out, lay = {}, None
    for ln in open(path):
        s = ln.split()
        if len(s) >= 2 and s[0] == "LAYER":
            lay = s[1]
        elif len(s) >= 3 and s[0] == "SPACING" and lay and lay not in out and s[2] == ";":
            out[lay] = float(s[1])
        elif len(s) >= 2 and s[0] == "END" and s[1] == lay:
            lay = None
    return out


def lef_pins(path):
    """[(pin, layer, x0, y0, x1, y1)] signal / clock pins of the first MACRO (PORT rects, OBS excluded)"""
    pins, cur, use, lay, rows, buf = [], None, None, None, [], []
    for ln in open(path):
        s = ln.split()
        if not s:
            continue
        if s[0] == "OBS":
            break
        if s[0] == "PIN":
            cur, use, lay, buf = s[1], None, None, []
        elif cur and s[0] == "USE":
            use = s[1]
        elif cur and s[0] == "LAYER":
            lay = s[1]
        elif cur and s[0] == "RECT" and lay:
            m = RECT.search(ln)
            if m:
                buf.append((lay, *map(float, m.groups())))
        elif cur and s[0] == "END" and len(s) > 1 and s[1] == cur:
            if use not in ("POWER", "GROUND"):
                rows += [(cur, *b) for b in buf]
            cur = None
    return rows


def gap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0.0)
    dy = max(b[1] - a[3], a[1] - b[3], 0.0)
    return (dx * dx + dy * dy) ** 0.5


def check(rows, mins):
    """pairs of different pins on one layer closer than that layer's minimum: [(pinA, pinB, layer, gap, rectA, rectB)]"""
    out = []
    by = collections.defaultdict(list)
    for p, L, x0, y0, x1, y1 in rows:
        if L in mins:
            by[L].append((x0, y0, x1, y1, p))
    for L, rs in by.items():
        m = mins[L]
        rs.sort()
        for i, a in enumerate(rs):
            for b in rs[i + 1:]:
                if b[0] - a[2] >= m and b[0] > a[0]:
                    # sorted by x0: later rects start even further right only when they are also right of a.x1+m; keep scanning
                    # while x0 - a.x1 < m, break otherwise
                    break
                if a[4] == b[4]:
                    continue
                g = gap(a[:4], b[:4])
                if g < m:
                    out.append((a[4], b[4], L, round(g, 4), [round(c, 4) for c in a[:4]], [round(c, 4) for c in b[:4]]))
    return out


def view_files(viewdir, types):
    for t in sorted(os.listdir(viewdir)):
        d = os.path.join(viewdir, t)
        if types and t not in types:
            continue
        if os.path.isdir(d):
            for f in sorted(os.listdir(d)):
                if f.endswith(".lef"):
                    yield t, os.path.join(d, f)
                    break
        elif t.endswith(".lef"):
            yield t[:-4], d


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("views")
    ap.add_argument("--tech")
    ap.add_argument("--min", action="append", default=[], help="LAYER=um")
    ap.add_argument("--out")
    ap.add_argument("--types", default="")
    a = ap.parse_args(argv)
    mins = dict(DEFAULT_MIN)
    if a.tech:
        mins = {L: v for L, v in tech_spacing(a.tech).items() if L.startswith("M")}
    for kv in a.min:
        k, v = kv.split("=")
        mins[k] = float(v)
    found, n = [], 0
    for t, f in view_files(a.views, set(filter(None, a.types.split(",")))):
        try:
            rows = lef_pins(f)
        except OSError as e:
            print("view_pin_gap: cannot read", f, e, file=sys.stderr)
            return 2
        n += 1
        found += [dict(type=t, pin_a=p, pin_b=q, layer=L, gap_um=g, rect_a=ra, rect_b=rb) for p, q, L, g, ra, rb in check(rows, mins)]
    rec = dict(schema="ot_view_pin_gap/1", report_only=True, min_um=mins, views=n, pairs=len(found),
               types=len({x["type"] for x in found}), detail=found)
    if a.out:
        json.dump(rec, open(a.out, "w"), indent=1)
    print(f"view_pin_gap: {n} views, {len(found)} different-pin pairs under the layer minimum in {rec['types']} types (REPORT ONLY)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
