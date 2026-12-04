#!/usr/bin/env python3
"""Widen a channel of ONE partition type of a die plan by outline growth (private copy of the plan, never published).

stretch(type, axis, cut, d): every object of the type whose coordinate on `axis` is beyond `cut` moves by +d and the
outline grows by d, so no channel, edge strip or open region gets narrower (cong_monotone.check proves it for the macros).
Objects: hard_cores origins, contents, bus windows on the two faces that run along the axis, relay_sites,
internal_stations, clock taps, reset consumer sites, count straps.  A macro that straddles the cut stays (its low edge is
below the cut), which can only widen what is to its right.  Neighbour partitions are NOT moved: the die-level row is the
plan owner's (tools/die_plan/rigid_refloor.py); this output is for a private kit probe and the hand-over only.

    cong_widen_plan.py PLAN TYPE --axis x --cut UM --add UM --out OUT_PLAN"""
import argparse
import copy
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cong_monotone  # noqa: E402


def stretch(t, axis, cut, d):
    t = copy.deepcopy(t)
    k = "xy".index(axis)
    n = {}

    def mv(p, what):
        if p[k] > cut:
            p[k] = round(p[k] + d, 4)
            n[what] = n.get(what, 0) + 1

    for m in t.get("hard_cores", []):
        mv(m["origin_um"], "hard_cores")
    faces = ("N", "S") if axis == "x" else ("E", "W")
    for key in ("buses", "ft_slots"):
        for b in t.get(key, []):
            w = b.get("window_um")
            if w and b.get("face") in faces and (w[0] + w[1]) / 2 > cut:
                b["window_um"] = [round(w[0] + d, 4), round(w[1] + d, 4)]
                n[key] = n.get(key, 0) + 1
    for p in t.get("relay_sites", {}).values():
        mv(p, "relay_sites")
    for s in t.get("internal_stations", []):
        for key in ("from_um", "to_um"):
            if key in s:
                mv(s[key], "internal_stations")
        for p in s.get("regs_um", []):
            mv(p, "internal_stations")
    for tap in t.get("clock", {}).get("taps", []):
        if "xy" in tap:
            mv(tap["xy"], "clock_taps")
    for c in t.get("reset", {}).get("consumer_sites_um", []):
        if c[1 + k] > cut:
            c[1 + k] = round(c[1 + k] + d, 4)
            n["reset_sites"] = n.get("reset_sites", 0) + 1
    for s in t.get("count_straps", []):
        for p in s.get("sites_um", []):
            mv(p, "count_straps")
    t["outline_um"][k] = round(t["outline_um"][k] + d, 4)
    return t, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("type")
    ap.add_argument("--axis", choices="xy", default="x")
    ap.add_argument("--cut", type=float, required=True)
    ap.add_argument("--add", type=float, required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.add <= 0:
        print("REFUSED TAKES-SPACE: --add must be positive")
        return 3
    plan = json.load(open(a.plan))
    old = plan["partition_types"][a.type]
    new, n = stretch(old, a.axis, a.cut, a.add)
    viol = cong_monotone.check(cong_monotone.from_plan_type(old), cong_monotone.from_plan_type(new))
    if viol:
        print("REFUSED TAKES-SPACE", viol[:10])
        return 3
    plan["partition_types"][a.type] = new
    with open(a.out, "w") as f:
        json.dump(plan, f)
    print(json.dumps({"moved": n, "outline_um": [old["outline_um"], new["outline_um"]], "monotone_violations": viol}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
