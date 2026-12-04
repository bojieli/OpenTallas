#!/usr/bin/env python3
"""Add-only check for the congestion rungs: nothing is taken from any channel, region, outline or halo.

check(old, new): old/new = {"outline": [W, H], "macros": {inst: {"origin": [x, y], "size": [w, h], "halo": h}}}.
For every macro pair that faces each other (projections overlap) in the OLD floorplan, the gap in that axis must not shrink;
every macro-to-outline gap on all four sides must not shrink; outline, sizes (equal) and halos must not shrink."""
import json
import sys

EPS = 1e-6


def _gaps(a, b):
    """(axis, gap) for two rects that face each other, else nothing."""
    out = []
    for ax, o in ((0, 1), (1, 0)):
        if a[o] < b[o + 2] - EPS and b[o] < a[o + 2] - EPS:
            lo, hi = (a, b) if a[ax] <= b[ax] else (b, a)
            out.append(("xy"[ax], hi[ax] - lo[ax + 2]))
    return out


def _rect(m):
    (x, y), (w, h) = m["origin"], m["size"]
    return [x, y, x + w, y + h]


def check(old, new):
    v = []
    for k in (0, 1):
        if new["outline"][k] < old["outline"][k] - EPS:
            v.append("outline %s %.3f -> %.3f" % ("WH"[k], old["outline"][k], new["outline"][k]))
    names = sorted(old["macros"])
    if names != sorted(new["macros"]):
        return v + ["macro set changed"]
    for n in names:
        o, w = old["macros"][n], new["macros"][n]
        if any(abs(o["size"][k] - w["size"][k]) > EPS for k in (0, 1)):
            v.append("%s size changed" % n)
        if w.get("halo", 0) < o.get("halo", 0) - EPS:
            v.append("%s halo %s -> %s" % (n, o.get("halo"), w.get("halo")))
        a, b = _rect(o), _rect(w)
        sides = (("W", a[0], b[0]), ("S", a[1], b[1]), ("E", old["outline"][0] - a[2], new["outline"][0] - b[2]),
                 ("N", old["outline"][1] - a[3], new["outline"][1] - b[3]))
        for s, g0, g1 in sides:
            if g1 < g0 - EPS:
                v.append("%s edge gap %s %.3f -> %.3f" % (n, s, g0, g1))
    for i, p in enumerate(names):
        for q in names[i + 1:]:
            for ax, g0 in _gaps(_rect(old["macros"][p]), _rect(old["macros"][q])):
                a, b = _rect(new["macros"][p]), _rect(new["macros"][q])
                k = "xy".index(ax)
                if (_rect(old["macros"][p])[k] <= _rect(old["macros"][q])[k]):
                    g1 = b[k] - a[k + 2]
                else:
                    g1 = a[k] - b[k + 2]
                if g1 < g0 - EPS:
                    v.append("gap %s %s|%s %.3f -> %.3f" % (ax, p, q, g0, g1))
    return v


def from_plan_type(t):
    return {"outline": list(t["outline_um"]),
            "macros": {m["inst"]: {"origin": list(m["origin_um"]), "size": list(m["outline_um"]), "halo": m.get("halo_um", 0)}
                       for m in t.get("hard_cores", [])}}


if __name__ == "__main__":
    a, b, typ = sys.argv[1:4]
    ta, tb = (json.load(open(p))["partition_types"][typ] for p in (a, b))
    viol = check(from_plan_type(ta), from_plan_type(tb))
    print(json.dumps({"checked": True, "violations": viol}, indent=1))
    sys.exit(3 if viol else 0)
