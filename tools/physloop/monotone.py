#!/usr/bin/env python3
"""monotone.py (PHYSLOOP/CORE): a congestion rung may only ADD space.  Compare old vs new placement and list everything that
got smaller: outline width / height, a macro halo side, the gap between two macros facing each other, a macro-to-outline
margin, a macro added inside the old outline, a macro that disappeared (cannot be checked).

    monotone.py OLD NEW [--json]      OLD / NEW = a kit directory (kitgeom.load) or a JSON {"die":[x0,y0,x1,y1],
                                      "macros":[{"name":"","bbox":[x0,y0,x1,y1],"halo":[l,b,r,t]}]}
Exit 0 nothing shrank, 3 violations (an adapter then answers REFUSED / TAKES-SPACE), 2 unreadable.  Adapters import check().
Knobs that are not geometry (cell padding, density cap, layer adjust, pin spreading) are not judged here.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitgeom as KG  # noqa: E402

EPS = 0.0015      # um: below the 1 nm database unit


def load(path):
    if os.path.isdir(path):
        g = KG.load(path)
    else:
        with open(path) as f:
            g = json.load(f)
    if not g.get("die"):
        raise ValueError("%s: no outline" % path)
    return g


def _gap(a, b, k):
    """gap along axis k of two boxes that face each other (overlap on the other axis) -> (gap, lower name first?) or None"""
    j = 1 - k
    if min(a[j + 2], b[j + 2]) - max(a[j], b[j]) <= EPS:
        return None
    return max(b[k] - a[k + 2], a[k] - b[k + 2])


def check(old, new):
    """-> [{"what", "where", "old", "new"}], empty = nothing got smaller"""
    out = []

    def bad(what, where, o, n):
        out.append({"what": what, "where": where, "old": round(o, 4) if o is not None else None, "new": round(n, 4) if n is not None else None})

    od, nd = old["die"], new["die"]
    for k, name in ((0, "width"), (1, "height")):
        o, n = od[k + 2] - od[k], nd[k + 2] - nd[k]
        if n < o - EPS:
            bad("outline-" + name, "(outline)", o, n)
    om = {m["name"]: m for m in old["macros"]}
    nm = {m["name"]: m for m in new["macros"]}
    for name in sorted(set(om) - set(nm)):
        bad("macro-missing", name, None, None)
    common = sorted(set(om) & set(nm))
    for name in common:
        oh, nh = om[name].get("halo") or (0, 0, 0, 0), nm[name].get("halo") or (0, 0, 0, 0)
        for i, side in enumerate(("left", "bottom", "right", "top")):
            if nh[i] < oh[i] - EPS:
                bad("halo-" + side, name, oh[i], nh[i])
        a, b = om[name]["bbox"], nm[name]["bbox"]
        for k, ax in ((0, "x"), (1, "y")):
            j = 1 - k
            facing = [om[q]["bbox"] for q in om if q != name and min(om[q]["bbox"][j + 2], a[j + 2]) - max(om[q]["bbox"][j], a[j]) > EPS]
            for what, o, n, between in (("margin-" + ax + "-lo", a[k] - od[k], b[k] - nd[k], any(c[k + 2] <= a[k] + EPS for c in facing)),
                                        ("margin-" + ax + "-hi", od[k + 2] - a[k + 2], nd[k + 2] - b[k + 2], any(c[k] >= a[k + 2] - EPS for c in facing))):
                if not between and n < o - EPS:      # only a macro that faces the outline has a margin
                    bad(what, name, o, n)
    for i, p in enumerate(common):
        for q in common[i + 1:]:
            for k, ax in ((0, "x"), (1, "y")):
                o = _gap(om[p]["bbox"], om[q]["bbox"], k)
                if o is None or o < -EPS:
                    continue
                n = _gap(nm[p]["bbox"], nm[q]["bbox"], k)
                if n is not None and n < o - EPS:
                    bad("channel-" + ax, "%s | %s" % (p, q), o, n)
    # a new macro (split, re-sited under another name) takes space unless it stands entirely in area the outline did not have
    for name in sorted(set(nm) - set(om)):
        b = nm[name]["bbox"]
        w, h = min(b[2], od[2]) - max(b[0], od[0]), min(b[3], od[3]) - max(b[1], od[1])
        if w > EPS and h > EPS:
            bad("macro-added", name, 0.0, w * h)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        old, new = load(a.old), load(a.new)
    except (OSError, ValueError, KeyError) as e:
        print("monotone: %s" % e, file=sys.stderr)
        return 2
    v = check(old, new)
    if a.json:
        print(json.dumps(v, indent=1))
    else:
        for x in v[:40]:
            print("SHRANK\t%(what)s\t%(where)s\t%(old)s -> %(new)s" % x)
        print("monotone: %d violation(s), %d macros compared" % (len(v), len({m["name"] for m in old["macros"]} & {m["name"] for m in new["macros"]})))
    return 3 if v else 0


if __name__ == "__main__":
    sys.exit(main())
