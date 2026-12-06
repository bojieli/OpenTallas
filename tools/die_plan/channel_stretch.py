#!/usr/bin/env python3
"""channel_stretch.py PLAN_IN PLAN_OUT --types REGEX [--gap-um 100] [--seam-gap-um G2 --seam-re RE] [--grid-um 8.64] [--report R.json]   (COL-PLAN2 2026-12-06)

RADICAL channel arm: every pair of hard cores that face each other (overlapping projection on the other axis) is pushed
apart to at least --gap-um (seam pairs matching --seam-re on either instance name: --seam-gap-um).  One sequence of
monotone threshold shifts ("everything at or beyond coordinate P moves by d") is found on the cores, then applied to EVERY
coordinate the type carries: hard core origins, clock taps / added taps / tap_um, relay_sites, relay_polylines,
relay_rank_sites, internal_stations, bus window_um (along its face), and outline_um (grows by the sum of the shifts).
NOT recomputed: derived rows that depend on path length (relay_depth path_um / stages, relay_branch path_um,
sink_bins_file, reset trees); G0 / PRE / strict bind report what no longer holds."""
import argparse, json, math, re, sys

EPS = 1e-6


def box(c):
    o = c.get("track_offset_um") or [0.0, 0.0]
    x, y = c["origin_um"][0] + o[0], c["origin_um"][1] + o[1]
    w, h = c["outline_um"]
    if c.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
        w, h = h, w
    return [x, y, x + w, y + h]


def ceil_grid(v, g):
    return math.ceil(v / g - 1e-9) * g


def find_ops(cores, gap, seam_gap, seam_re, grid):
    """-> [(axis, pos, d)] applied sequentially; cores' origin_um edited in place"""
    ops = []
    rx = re.compile(seam_re) if seam_re else None
    for _ in range(4000):
        bx = [box(c) for c in cores]
        worst = None
        for i, a in enumerate(bx):
            for j, b in enumerate(bx):
                if i == j:
                    continue
                g = seam_gap if rx and (rx.search(cores[i]["inst"]) or rx.search(cores[j]["inst"])) else gap
                for ax in (0, 1):
                    o = 1 - ax
                    ov = min(a[o + 2], b[o + 2]) - max(a[o], b[o])
                    sep = b[ax] - a[ax + 2]               # b right of a
                    if ov > EPS and -EPS <= sep < g - EPS:
                        need = g - sep
                        if worst is None or need > worst[0]:
                            worst = (need, ax, b[ax])
        if worst is None:
            return ops
        need, ax, pos = worst
        d = ceil_grid(need, grid)
        for c, b in zip(cores, bx):
            if b[ax] >= pos - EPS:
                c["origin_um"][ax] = round(c["origin_um"][ax] + d, 4)
        ops.append((ax, pos, d))
    raise SystemExit("channel_stretch: no fixed point")


def mp(ops, ax, v):
    for a, pos, d in ops:
        if a == ax and v >= pos - EPS:
            v += d
    return round(v, 4)


def mpt(ops, p):
    return [mp(ops, 0, p[0]), mp(ops, 1, p[1])]


def stretch_type(t, gap, seam_gap, seam_re, grid):
    cores = t["hard_cores"]
    ops = find_ops(cores, gap, seam_gap, seam_re, grid)
    W, H = t["outline_um"]
    t["outline_um"] = [round(W + sum(d for a, p, d in ops if a == 0), 4), round(H + sum(d for a, p, d in ops if a == 1), 4)]
    ck = t.get("clock") or {}
    for key in ("taps", "added_taps"):
        for e in ck.get(key) or []:
            if "xy" in e:
                e["xy"] = mpt(ops, e["xy"])
    if isinstance(ck.get("tap_um"), list) and len(ck["tap_um"]) == 2:
        ck["tap_um"] = mpt(ops, ck["tap_um"])
    rs = t.get("relay_sites")
    if isinstance(rs, dict):
        for k, v in rs.items():
            if isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) for x in v):
                rs[k] = mpt(ops, v)
    for pl in t.get("relay_polylines") or []:
        pl["polyline_um"] = [mpt(ops, p) for p in pl["polyline_um"]]
    for r in (t.get("relay_rank_sites") or {}).values():
        r["line_um"] = [mpt(ops, p) for p in r["line_um"]]
    for st in t.get("internal_stations") or []:
        for k in ("from_um", "to_um"):
            if isinstance(st.get(k), list) and len(st[k]) == 2:
                st[k] = mpt(ops, st[k])
    for b in t.get("buses") or []:
        if b.get("window_um") and b.get("face") in ("N", "S", "E", "W"):
            ax = 0 if b["face"] in ("N", "S") else 1
            b["window_um"] = [mp(ops, ax, b["window_um"][0]), mp(ops, ax, b["window_um"][1])]
    return ops


def apply(plan, types_re, gap, seam_gap, seam_re, grid):
    rep = {}
    rx = re.compile(types_re)
    for tn, t in sorted((plan.get("partition_types") or {}).items()):
        if rx.search(tn) and t.get("hard_cores"):
            ops = stretch_type(t, gap, seam_gap, seam_re, grid)
            rep[tn] = {"ops": len(ops), "outline_um": t["outline_um"], "dx": sum(d for a, p, d in ops if a == 0), "dy": sum(d for a, p, d in ops if a == 1)}
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("out")
    ap.add_argument("--types", required=True)
    ap.add_argument("--gap-um", type=float, default=100.0)
    ap.add_argument("--seam-gap-um", type=float, default=None)
    ap.add_argument("--seam-re", default=None)
    ap.add_argument("--grid-um", type=float, default=8.64)
    ap.add_argument("--report")
    a = ap.parse_args(argv)
    plan = json.load(open(a.plan))
    rep = apply(plan, a.types, a.gap_um, a.seam_gap_um or a.gap_um, a.seam_re, a.grid_um)
    if not rep:
        sys.exit("no type matched")
    with open(a.out, "x") as f:
        json.dump(plan, f, separators=(",", ":")); f.write("\n")
    if a.report:
        json.dump(rep, open(a.report, "w"), indent=1)
    print(json.dumps(rep))


if __name__ == "__main__":
    main()
