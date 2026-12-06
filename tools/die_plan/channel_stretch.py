#!/usr/bin/env python3
"""channel_stretch.py PLAN_IN PLAN_OUT --types REGEX [--gap-um 100] [--seam-gap-um G2 --seam-re RE] [--grid-um 8.64] [--report R.json]   (COL-PLAN2 2026-12-06)

RADICAL channel arm: every pair of hard cores that face each other (overlapping projection on the other axis) is pushed
apart to at least --gap-um (seam pairs matching --seam-re on either instance name: --seam-gap-um).  One sequence of
monotone threshold shifts ("everything at or beyond coordinate P moves by d") is found on the cores, then applied to EVERY
coordinate the type carries: hard core origins, clock taps / added taps / tap_um, relay_sites, relay_polylines,
relay_rank_sites, internal_stations, bus window_um (along its face), and outline_um (grows by the sum of the shifts).
Clock taps (grid+explicit) are re-derived: the R4 grid follows the outline, added taps are renamed behind it, and every tap name /
index the type names (rst_n_t<i>, rr_t<i>, reset bank_taps) follows the nearest new tap.  NOT recomputed: path-length rows
(relay_depth path_um / stages, relay_branch path_um, sink_bins_file); G0 / PRE / strict bind report what no longer holds."""
import argparse, copy, json, math, re, sys
from pathlib import Path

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


TAPREF = re.compile(r"\b(clk_t|rst_n_t|rr_t)(\d+)\b")


def _subst(o, idx_map):
    """rewrite tap names clk_t<i> / rst_n_t<i> / rr_t<i> (string values) and integer 'tap' keys through idx_map (old index -> new index)"""
    if isinstance(o, str):
        return TAPREF.sub(lambda m: m.group(1) + str(idx_map.get(int(m.group(2)), int(m.group(2)))), o)
    if isinstance(o, list):
        return [_subst(x, idx_map) for x in o]
    if isinstance(o, dict):
        return {(_subst(k, idx_map) if isinstance(k, str) else k): (idx_map.get(v, v) if k == "tap" and isinstance(v, int) else _subst(v, idx_map))
                for k, v in o.items()}
    return o


def rederive_taps(old_plan, new_plan, tn, ops, plan_path, mpt_fn=None):
    """grid+explicit clock taps after a stretch: the R4 grid is derived from the outline, so its tap count (and every added tap
    name clk_t<n_grid + i>) changes.  Added taps are renamed behind the new grid; every old tap (grid + added) is mapped to the nearest
    new tap by site (Manhattan, ties lower index) and each clk_t<i> / rst_n_t<i> / rr_t<i> name and 'tap' index of the type follows.
    -> report"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import schema as S
    t_old, t_new = old_plan["partition_types"][tn], new_plan["partition_types"][tn]
    ck = t_new.get("clock") or {}
    if ck.get("tap_mode") != "grid+explicit":
        return {"skipped": "tap_mode %s" % ck.get("tap_mode")}
    Po, Pn = S.Plan(old_plan, plan_path), S.Plan(new_plan, plan_path)
    if mpt_fn is None:
        mpt_fn = lambda q: mpt(ops, q)
    go = [(n,) + tuple(mpt_fn([x, y])[:2]) for n, x, y in S._grid_taps(Po, tn)]      # mpt_fn: die_frame_stretch.py passes the die map
    ao = [(e["name"], e["xy"][0], e["xy"][1]) for e in (t_new.get("clock") or {}).get("added_taps") or []]    # already stretched
    old_all = go + ao
    gn = S._grid_taps(Pn, tn)
    for i, e in enumerate(ck.get("added_taps") or []):
        e["name"] = "clk_t%d" % (len(gn) + i)
    new_all = [(n, x, y) for n, x, y in gn] + [(e["name"], e["xy"][0], e["xy"][1]) for e in ck.get("added_taps") or []]
    num = lambda n: 0 if n == "clk" else int(n[5:])
    idx = {}
    for n, x, y in old_all:
        best = min(new_all, key=lambda q: (abs(q[1] - x) + abs(q[2] - y), num(q[0])))
        idx[num(n)] = num(best[0])
    # the added taps already carry their new names: substitute only the OTHER rows, never the table itself
    keep = ck.pop("added_taps", None)
    for k in list(t_new):
        t_new[k] = _subst(t_new[k], idx)
    if keep is not None:
        t_new["clock"]["added_taps"] = keep
    return {"grid_old": len(go), "grid_new": len(gn), "added": len(ao), "renumbered": sum(1 for a, b in idx.items() if a != b)}


def apply(plan, types_re, gap, seam_gap, seam_re, grid, plan_path=None):
    rep = {}
    old_plan = copy.deepcopy(plan)
    rx = re.compile(types_re)
    ops_by = {}
    for tn, t in sorted((plan.get("partition_types") or {}).items()):
        if rx.search(tn) and t.get("hard_cores"):
            ops = ops_by[tn] = stretch_type(t, gap, seam_gap, seam_re, grid)
            rep[tn] = {"ops": len(ops), "outline_um": t["outline_um"], "dx": sum(d for a, p, d in ops if a == 0), "dy": sum(d for a, p, d in ops if a == 1)}
    if plan_path:
        for tn, ops in ops_by.items():
            rep[tn]["taps"] = rederive_taps(old_plan, plan, tn, ops, plan_path)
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
    rep = apply(plan, a.types, a.gap_um, a.seam_gap_um or a.gap_um, a.seam_re, a.grid_um, plan_path=a.plan)
    if not rep:
        sys.exit("no type matched")
    with open(a.out, "x") as f:
        json.dump(plan, f, separators=(",", ":")); f.write("\n")
    if a.report:
        json.dump(rep, open(a.report, "w"), indent=1)
    print(json.dumps(rep))


if __name__ == "__main__":
    main()
