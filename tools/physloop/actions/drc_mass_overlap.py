#!/usr/bin/env python3
"""drc_mass_overlap.py -- where a DRC-MASS marker pile sits relative to the SAME kit's GRT overflow map (a measurement, no
verdict): share of markers inside / near overflow gcells against the area share of those gcells.
usage: drc_mass_overlap.py congestion.rpt drc.rpt [out.json]"""
import json
import re
import sys

BOX = re.compile(r"bbox = \(\s*([-\d.]+),\s*([-\d.]+)\s*\) - \(\s*([-\d.]+),\s*([-\d.]+)\s*\)")


def boxes(path):
    with open(path, errors="replace") as f:
        return [tuple(float(v) for v in m.groups()) for m in map(BOX.search, f) if m]


def overlap(cong, marks, near=(0.0, 3.0, 10.0), cell=0.57):
    """Rasterise on a `cell` um grid: grid cells within `r` um of an overflow gcell."""
    res = {"overflow_gcells": len(cong), "markers": len(marks), "within": {}}
    if not cong or not marks:
        return res
    key = lambda x, y: (int(x // cell), int(y // cell))
    xs = [v for b in cong + marks for v in (b[0], b[2])]
    ys = [v for b in cong + marks for v in (b[1], b[3])]
    total = max(1, int((max(xs) - min(xs)) / cell + 1) * int((max(ys) - min(ys)) / cell + 1))
    for r in near:
        k = int(round(r / cell))
        hot = set()
        for x0, y0, x1, y1 in cong:
            ix, iy = key((x0 + x1) / 2, (y0 + y1) / 2)
            hot.update((ix + dx, iy + dy) for dx in range(-k, k + 1) for dy in range(-k, k + 1))
        n = sum(1 for x0, y0, x1, y1 in marks if key((x0 + x1) / 2, (y0 + y1) / 2) in hot)
        share = n / len(marks)
        area = min(1.0, len(hot) / total)
        res["within"]["%gum" % r] = {"markers": n, "marker_share": round(share, 4), "area_share_of_extent": round(area, 5),
                                     "enrichment": round(share / area, 1) if area else None}
    mx = sorted((b[0] + b[2]) / 2 for b in marks)
    my = sorted((b[1] + b[3]) / 2 for b in marks)
    q = lambda v, f: round(v[int(f * (len(v) - 1))], 2)
    res["marker_bbox_p01_p99_um"] = [q(mx, .01), q(my, .01), q(mx, .99), q(my, .99)]
    return res


if __name__ == "__main__":
    out = overlap(boxes(sys.argv[1]), boxes(sys.argv[2]))
    out["congestion_rpt"], out["drc_rpt"] = sys.argv[1], sys.argv[2]
    print(json.dumps(out))
    if len(sys.argv) > 3:
        json.dump(out, open(sys.argv[3], "w"), indent=1)
