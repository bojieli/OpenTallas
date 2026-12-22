#!/usr/bin/env python3
"""Plan gate: no two clock taps / landing pins of one partition type closer than MIN_PITCH (0.80 um) along the same face.

Why (DIE-KV 12-22): the KV plan put two edge-clock taps on ONE site (pitch 0.000, e.g. kv3_pc_v1 cland_dn_1/_2 at one x) in 18
types; the built block legalised one pin by 2.176 um, the plan stayed behind (62 leaves of tap_um / landing xy_um to correct), and
a default M7 tap pin is 0.768 um high, so taps closer than 0.80 um touch (19 touching pairs in the hub_C/hub_Wo tile step).

Points checked, per partition type of a die plan (partition_types[t]):
  clock.edge_clocks[]            {port, tap_um:[x,y]}
  clock.landing_contract.pins[]  {name, xy_um:[x,y]}
A name that appears in both lists is ONE point (a mismatch of its two positions is reported as `inconsistent`).
Pins are grouped by the outline face they sit on (centre within FACE_TOL of W/E/S/N); interior points are skipped.
  dup_site   two different names at the same site (|d| < EPS along the face and on the face line)      -> FAIL
  pitch      two different names on one face closer than MIN_PITCH along it                           -> FAIL
  inconsistent  edge_clocks and landing_contract give different positions for one name                -> FAIL
usage: python3 -I tap_pitch_gate.py PLAN.json [--out OUT.json] [--min-pitch UM] [--sources edge_clocks[,landing_contract]]   exit 0 PASS, 1 FAIL, 2 usage/unreadable.
"""
import argparse
import collections
import json
import sys

MIN_PITCH = 0.80
FACE_TOL = 5.0
EPS = 1e-6


def face_of(x, y, w, h):
    d = {"W": abs(x), "E": abs(x - w), "S": abs(y), "N": abs(y - h)}
    f = min(d, key=d.get)
    return f if d[f] <= FACE_TOL else None


def points(ty, sources=("edge_clocks", "landing_contract")):
    clk = ty.get("clock") or {}
    pts = collections.OrderedDict()
    bad = []
    for e in (clk.get("edge_clocks") or []) if "edge_clocks" in sources else []:
        if "tap_um" in e and "port" in e:
            pts.setdefault(e["port"], []).append(("edge_clocks", tuple(e["tap_um"])))
    for p in ((clk.get("landing_contract") or {}).get("pins") or []) if "landing_contract" in sources else []:
        if "xy_um" in p and "name" in p:
            pts.setdefault(p["name"], []).append(("landing_contract", tuple(p["xy_um"])))
    out = {}
    for n, l in pts.items():
        xy0 = l[0][1]
        for src, xy in l[1:]:
            if abs(xy[0] - xy0[0]) > 1e-3 or abs(xy[1] - xy0[1]) > 1e-3:
                bad.append(dict(kind="inconsistent", name=n, a=list(xy0), b=list(xy), src=src))
        out[n] = xy0
    return out, bad


def check_type(t, ty, min_pitch=MIN_PITCH, sources=("edge_clocks", "landing_contract")):
    w, h = ty["outline_um"]
    pts, hits = points(ty, sources)
    for b in hits:
        b["type"] = t
    byface = collections.defaultdict(list)
    for n, (x, y) in pts.items():
        f = face_of(x, y, w, h)
        if f:
            byface[f].append((x if f in "NS" else y, n, (x, y)))
    for f, l in byface.items():
        l.sort()
        for (a, na, pa), (b, nb, pb) in zip(l, l[1:]):
            d = b - a
            if d < min_pitch - EPS:
                k = "dup_site" if d < EPS and abs((pa[1] if f in "WE" else pa[0]) - (pb[1] if f in "WE" else pb[0])) < EPS else "pitch"
                hits.append(dict(kind=k, type=t, face=f, a=na, b=nb, pitch_um=round(d, 4), at_a=list(pa), at_b=list(pb)))
    return hits


def check_plan(plan, min_pitch=MIN_PITCH, sources=("edge_clocks", "landing_contract")):
    hits = []
    for t, ty in sorted((plan.get("partition_types") or {}).items()):
        if "outline_um" in ty:
            hits += check_type(t, ty, min_pitch, sources)
    return hits


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--out")
    ap.add_argument("--min-pitch", type=float, default=MIN_PITCH)
    ap.add_argument("--sources", default="edge_clocks,landing_contract", help="comma list: edge_clocks (clock taps only) and/or landing_contract (all landing pins)")
    a = ap.parse_args(argv)
    try:
        plan = json.load(open(a.plan))
    except (OSError, ValueError) as e:
        print("tap_pitch_gate: cannot read %s: %s" % (a.plan, e), file=sys.stderr)
        return 2
    hits = check_plan(plan, a.min_pitch, tuple(a.sources.split(",")))
    types = collections.Counter(h["type"] for h in hits)
    kinds = collections.Counter(h["kind"] for h in hits)
    res = dict(plan=a.plan, min_pitch_um=a.min_pitch, hits=len(hits), types_with_hits=len(types), kinds=dict(kinds), by_type=dict(types), detail=hits)
    if a.out:
        json.dump(res, open(a.out, "w"), indent=1)
    print("TAP_PITCH_GATE %s: %d hits in %d types %s" % ("FAIL" if hits else "PASS", len(hits), len(types), dict(kinds)))
    for h in hits[:20]:
        print("  ", h)
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
