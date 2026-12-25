#!/usr/bin/env python3
"""leg_cross_check.py PLAN.json [--types T,T..] | --selftest

Finds station legs that can only go over a hard core.  A leg is the way between two neighbouring points of a relay chain:
source pin -> stations -> sink pin (internal_stations) or station -> station (ft_slots).  Reported when BOTH L-shaped ways between
the two points run through the outline of a placed hard core (for points on one line both are the same straight way).
Each report names bus, width, core, leg length and the shortest way round with two bends (Z); 'none' = no such way was found.
  LEG-CROSS  a core that does not hold an end point of the leg lies in the way
  LEG-OWN    the only core in the way is the one whose pin the leg starts or ends at (pin on the side facing away)
A LEG-CROSS whose way round is longer than --max-way (350 um, one cycle at the usual leg limit) or missing is marked LONG: it needs
another station or place.  The others can be routed round the core if the router chooses that way.
Why (C1X-B 12-25, c1x t7): a station moved to clear a pin face sent a 1,104-bit bus across u_xr; channel, window and leg length checks passed.
It is geometry only: which layers a core leaves free above it is not looked at, and chains without coordinates are listed as NOT-CHECKED.
Exit 0 no LEG-CROSS, 1 at least one LEG-CROSS, 2 nothing could be checked.
"""
import argparse, json, sys


def boxes(t):
    out, seen = [], set()
    for c in list(t.get("hard_cores") or []) + [c for c in t.get("contents") or [] if c.get("lef")]:
        o, s = c.get("origin_um"), c.get("outline_um")
        if o and s and c.get("inst") not in seen:
            seen.add(c.get("inst"))
            out.append((c.get("inst"), (o[0], o[1], o[0] + s[0], o[1] + s[1])))
    return out


def hits(u, v, bx, e):
    """names of the cores whose outline (shrunk by e) the axis-parallel piece u-v runs through"""
    x0, x1, y0, y1 = min(u[0], v[0]), max(u[0], v[0]), min(u[1], v[1]), max(u[1], v[1])
    return {n for n, r in bx if x0 < r[2] - e and x1 > r[0] + e and y0 < r[3] - e and y1 > r[1] + e}


def path(pts, bx, e):
    s = set()
    for a, b in zip(pts, pts[1:]):
        s |= hits(a, b, bx, e)
    return s


def zway(p, q, bx, e, W, H, m=3.0):
    """shortest free way with two bends, None = none"""
    best = None
    for ax, lim in ((0, W), (1, H)):
        for c in {r[k] + d for _, r in bx for k, d in ((ax, -m), (ax + 2, m))}:
            if not 0 < c < lim:
                continue
            w = [p, (c, p[1]), (c, q[1]), q] if ax == 0 else [p, (p[0], c), (q[0], c), q]
            if path(w, bx, e):
                continue
            l = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(w, w[1:]))
            if best is None or l < best:
                best = l
    return best


def chains(t):
    for e in t.get("internal_stations") or []:
        r = [tuple(p) for p in e.get("regs_um") or []]
        pts = ([tuple(e["from_um"])] if e.get("from_um") else []) + r + ([tuple(e["to_um"])] if e.get("to_um") else [])
        lab = (["source"] if e.get("from_um") else []) + ["station %d" % i for i in range(len(r))] + (["sink"] if e.get("to_um") else [])
        yield e.get("conn", "?").split(":")[-1], pts, lab
    for e in t.get("ft_slots") or []:
        r = [tuple(p) for p in e.get("regs_um") or []]
        yield str(e.get("name") or e.get("conn") or "ft"), r, ["station %d" % i for i in range(len(r))]


def check_type(t, e=1.0):
    W, H = t["outline_um"]
    bx = boxes(t)
    wd = {b["name"]: b.get("width") for b in t.get("buses") or []}
    rep, n, skip = [], 0, []
    for bus, pts, lab in chains(t):
        if len(pts) < 2:
            skip.append(bus)
            continue
        for i, (p, q) in enumerate(zip(pts, pts[1:])):
            n += 1
            a, b = path([p, (p[0], q[1]), q], bx, e), path([p, (q[0], p[1]), q], bx, e)
            if not (a and b):
                continue
            own = {k for k, r in bx if any(r[0] - e <= z[0] <= r[2] + e and r[1] - e <= z[1] <= r[3] + e for z, l in ((p, lab[i]), (q, lab[i + 1]))
                                           if l in ("source", "sink"))}
            s = a if len(a) <= len(b) else b
            kind = "LEG-OWN" if a <= own or b <= own else "LEG-CROSS"
            rep.append(dict(kind=kind, bus=bus, width=wd.get(bus), leg="%s -> %s" % (lab[i], lab[i + 1]), frm=p, to=q, cores=sorted(s),
                            length=abs(p[0] - q[0]) + abs(p[1] - q[1]), z=zway(p, q, bx, e, W, H)))
    return rep, n, skip, len(bx)


def selftest():
    core = {"inst": "u_core", "origin_um": [100, 100], "outline_um": [200, 150]}
    mk = lambda regs, frm, to: {"outline_um": [1000, 1000], "hard_cores": [core], "buses": [{"name": "b", "width": 1104}],
                                "internal_stations": [{"conn": "bus:b", "from_um": frm, "regs_um": regs, "to_um": to}]}
    k = lambda t: [r["kind"] for r in check_type(t)[0]]
    want = [("straight over the core", mk([[200, 50], [200, 300]], [200, 20], [200, 400]), ["LEG-CROSS"]),
            ("both L over the core", mk([[50, 160], [350, 200]], [40, 160], [360, 200]), ["LEG-CROSS"]),
            ("one L free", mk([[200, 50], [350, 300]], [200, 20], [350, 400]), []),
            ("past the core", mk([[310, 50], [310, 300]], [310, 20], [310, 400]), []),
            ("pin on the far side", mk([[200, 50]], [200, 250], [200, 20]), ["LEG-OWN"]),
            ("pin on the near side", mk([[200, 50]], [200, 100], [200, 20]), [])]
    bad = [n for n, t, w in want if k(t) != w]
    print("SELFTEST", "FAIL " + str(bad) if bad else "PASS %d cases" % len(want))
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan", nargs="?")
    ap.add_argument("--types")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--max-way", type=float, default=350.0)
    a = ap.parse_args()
    if a.selftest or not a.plan:
        return selftest()
    P = json.load(open(a.plan))["partition_types"]
    T = a.types.split(",") if a.types else sorted(P)
    miss = [x for x in T if x not in P]
    if miss:
        print("NOT IN PLAN", miss)
        return 2
    bad = legs = lng = 0
    for x in T:
        if not P[x].get("outline_um"):
            continue
        rep, n, skip, nb = check_type(P[x])
        legs += n
        c = [r for r in rep if r["kind"] == "LEG-CROSS"]
        bad += len(c)
        L = [r for r in c if r["z"] is None or r["z"] > a.max_way]
        lng += len(L)
        if a.types or rep:
            print("%s: legs %d, cores %d, LEG-CROSS %d (LONG %d), LEG-OWN %d%s" % (x, n, nb, len(c), len(L), len(rep) - len(c), ", NOT-CHECKED (no coordinates) %d: %s" % (len(skip), skip[:6]) if skip else ""))
        for r in sorted(rep, key=lambda r: (r["kind"], -(r["width"] or 0))):
            print("  %s%s %s width %s %s (%.0f,%.0f) -> (%.0f,%.0f) over %s, leg %.0f um, way round %s" % (
                r["kind"], " LONG" if r in L else "", r["bus"], r["width"], r["leg"], *r["frm"], *r["to"], ",".join(r["cores"]), r["length"], "%.0f um" % r["z"] if r["z"] else "none"))
    print("RESULT", "FAIL %d LEG-CROSS, %d of them LONG" % (bad, lng) if bad else "PASS" if legs else "NOTHING CHECKED", "in %d legs" % legs)
    return 1 if bad else 0 if legs else 2


if __name__ == "__main__":
    sys.exit(main())
