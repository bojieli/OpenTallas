#!/usr/bin/env python3
"""Widen a channel of ONE partition type of a die plan by outline growth (private copy of the plan, never published).

stretch(type, axis, cut, d): every object of the type whose coordinate on `axis` is beyond `cut` moves by +d and the
outline grows by d, so no channel, edge strip or open region gets narrower (monotone.check proves it for the macros).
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
import monotone  # noqa: E402  (PHYSLOOP/CORE: the one add-only rule)


def as_floorplan(t):
    """plan partition type -> the floorplan dict monotone.check compares."""
    W, H = t["outline_um"]
    out = []
    for m in t.get("hard_cores", []):
        (x, y), (w, h), halo = m["origin_um"], m["outline_um"], m.get("halo_um", 0)
        out.append({"name": m["inst"], "bbox": [x, y, x + w, y + h], "halo": [halo] * 4})
    return {"die": [0.0, 0.0, W, H], "macros": out}


def violations(old, new):
    return monotone.check(as_floorplan(old), as_floorplan(new))


def stretch(t, axis, cut, d, keep_pins=False, pin_band=60.0, keep_reset=False):
    t = copy.deepcopy(t)
    k = "xy".index(axis)
    n = {}
    o = 1 - k
    far = t["outline_um"][o] - pin_band

    def anchored(p):
        # keep_pins: the die pins stay (abutted neighbours unchanged), so what sits in the pin bands of those faces stays too
        return keep_pins and (p[o] < pin_band or p[o] > far)

    def mv(p, what):
        if p[k] > cut and not anchored(p):
            p[k] = round(p[k] + d, 4)
            n[what] = n.get(what, 0) + 1

    for m in t.get("hard_cores", []):      # macros always move with their side (they ARE the channel walls)
        if m["origin_um"][k] > cut:
            m["origin_um"][k] = round(m["origin_um"][k] + d, 4)
            n["hard_cores"] = n.get("hard_cores", 0) + 1
    faces = ("N", "S") if axis == "x" else ("E", "W")
    for key in () if keep_pins else ("buses", "ft_slots"):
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
    # keep_reset: a captured (bound) reset collector tree must keep its IDs / coordinates (gen.py refuses otherwise)
    for c in [] if keep_reset else t.get("reset", {}).get("consumer_sites_um", []):
        if c[1 + k] > cut and not anchored(c[1:3]):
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
    ap.add_argument("--keep-reset", action="store_true", help="leave reset consumer sites (bound collector tree identity)")
    ap.add_argument("--keep-pins", action="store_true", help="leave bus windows (die pins) where they are; refused if the grown face has pins")
    a = ap.parse_args()
    if a.add <= 0:
        print("REFUSED TAKES-SPACE: --add must be positive")
        return 3
    plan = json.load(open(a.plan))
    old = plan["partition_types"][a.type]
    grown = "E" if a.axis == "x" else "N"
    if a.keep_pins and any(b.get("face") == grown for b in old.get("buses", [])):
        print("REFUSED NEEDS-PLAN-ROW: the %s face carries pins; growing it moves them" % grown)
        return 3
    new, n = stretch(old, a.axis, a.cut, a.add, a.keep_pins, keep_reset=a.keep_reset)
    viol = violations(old, new)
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
