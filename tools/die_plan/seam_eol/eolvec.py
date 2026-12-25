#!/usr/bin/env python3
"""eolvec.py: vector emulation of drt's Lef58EolKeepOut (FlexGC_eol.cpp checkMetalEOLkeepout_main/_helper) on dumped shapes.
EOL edge = edge of a merged polygon (union of one net's rects; a polygon = a gc 'pin') shorter than eolW, both end corners convex.
Box = edge +- side along its length, back inward, fwd outward.  CORNERONLY: violation iff a vertex of a polygon of ANOTHER pin
(a different polygon, even of the same net) lies STRICTLY inside the box (boundary = legal).  Obstructions and cell pins are other pins.
usage: eolvec.py DUMP.json LAYER 'BOXES_JSON'   (dump windows w0.. in the same order as the boxes)"""
import json, sys
from shapely.geometry import box as sbox
from shapely.geometry.polygon import LinearRing
from shapely.ops import unary_union

RULE = {"M1": (18, 0, 0, 31), "M2": (25, 0, 13, 31), "M3": (25, 0, 13, 31), "M4": (25, 48, 24, 48),
        "M5": (25, 48, 24, 48), "M6": (50, 48, 32, 48), "M7": (50, 48, 32, 48)}   # eolW, back, side, fwd (db values)


def polys(shapes):
    by = {}
    for n, k, x0, y0, x1, y1 in shapes:
        if x1 > x0 and y1 > y0:
            by.setdefault(n if n != "-" else "-obs", []).append(sbox(x0, y0, x1, y1))
    out = []
    for n, rs in by.items():
        if n == "-obs":
            for r in rs:
                out.append((n, r))
            continue
        u = unary_union(rs)
        for g in (u.geoms if hasattr(u, "geoms") else [u]):
            out.append((n, g))
    return out


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])


def analyse(shapes, L, marker, pad=130):
    eolw, back, side, fwd = RULE[L]
    pl = polys(shapes)
    out = []
    for ni, (n, g) in enumerate(pl):
        if n == "-obs":
            continue
        rings = [(list(g.exterior.coords), True)] + [(list(r.coords), False) for r in g.interiors]
        for coords, is_ext in rings:
            lr = LinearRing(coords)
            if is_ext != lr.is_ccw:        # exterior ccw, holes cw: interior always on the left
                coords = coords[::-1]
            pts = coords[:-1]
            m_ = len(pts)
            for i in range(m_):
                pm, p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % m_], pts[(i + 2) % m_]
                c0 = cross(pm, p0, p1) > 0
                c1 = cross(p0, p1, p2) > 0
                dx, dy = p1[0] - p0[0], p1[1] - p0[1]
                ln = abs(dx) + abs(dy)
                if ln == 0 or ln >= eolw or not (c0 and c1):
                    continue
                if dx == 0:
                    nx, ny = (1, 0) if dy > 0 else (-1, 0)     # interior on the left of travel -> outward is the right
                else:
                    nx, ny = (0, -1) if dx > 0 else (0, 1)
                xs = sorted([p0[0], p1[0]])
                ys = sorted([p0[1], p1[1]])
                if nx != 0:
                    xe = p0[0]
                    x0, x1 = (xe - back, xe + fwd) if nx > 0 else (xe - fwd, xe + back)
                    bx = (x0, ys[0] - side, x1, ys[1] + side)
                else:
                    ye = p0[1]
                    y0, y1 = (ye - back, ye + fwd) if ny > 0 else (ye - fwd, ye + back)
                    bx = (xs[0] - side, y0, xs[1] + side, y1)
                if not (bx[0] - pad <= marker[2] and marker[0] <= bx[2] + pad and bx[1] - pad <= marker[3] and marker[1] <= bx[3] + pad):
                    continue
                inside = []
                for nj, (n2, g2) in enumerate(pl):
                    if nj == ni:
                        continue
                    for c2 in [g2.exterior.coords] + [r.coords for r in g2.interiors]:
                        for v in list(c2)[:-1]:
                            if bx[0] < v[0] < bx[2] and bx[1] < v[1] < bx[3]:
                                inside.append((n2, v))
                out.append(dict(net=n, edge=(p0, p1), box=bx, inside=inside))
    return out


EOL_RULE = "Lef58EolKeepOut"


def check_rules(rules, n):
    """Refuse (return message) unless every row names the rule Lef58EolKeepOut."""
    if rules is None or len(rules) != n:
        return "rule names missing: pass argv[4] = JSON list of drc_truth rule names, one per box"
    bad = [r for r in rules if r != EOL_RULE]
    if bad:
        return "non-line-end rows refused (stay OPEN): %s" % sorted(set(bad))
    return None


def main():
    d = json.load(open(sys.argv[1]))
    L = sys.argv[2]
    boxes = json.loads(sys.argv[3])
    rules = json.loads(sys.argv[4]) if len(sys.argv) > 4 else None
    msg = check_rules(rules, len(boxes))
    if msg:
        print("REFUSED:", msg, file=sys.stderr)
        sys.exit(2)
    for k, b in enumerate(boxes):
        sh = [tuple(s) for s in d["shapes"]["w%d" % k]]
        res = analyse(sh, L, b)
        bad = [r for r in res if r["inside"]]
        print(L, b, "EOL edges reaching marker:", len(res), "| foreign vertex STRICTLY inside:", len(bad), "->",
              "REAL" if bad else "legal", [(r["net"][-18:], r["edge"], r["inside"][:2]) for r in bad][:2], flush=True)


if __name__ == "__main__":
    main()
