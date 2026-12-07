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


def tap_index_map(old_grid, new_grid, n_added):
    """THE old -> new tap index map of a geometry change (STRETCH 12-06; used by every widening tool through rederive_taps).
    old_grid: [(name, x, y)] of the OLD grid already moved to the new frame, new_grid: the grid of the new outline.  Added taps are
    positional (taps.grid_explicit_sites: clk_t<n_grid + i>), so added tap i keeps its row: n_old + i -> n_new + i.  Old grid taps
    are matched to new grid taps ONE TO ONE, nearest pair first (Manhattan, ties by index): the old nearest-new rule mapped two old
    taps to one new name, so name-keyed rows collided (RDA100: 14 types 'duplicate clock tap', dict rows silently overwritten).
    Only when the new grid is smaller do the left-over old taps share the nearest new tap; they are returned in `collapsed`.
    -> ({old index: new index}, [collapsed old indices])"""
    no, nn = len(old_grid), len(new_grid)
    idx = {no + i: nn + i for i in range(n_added)}
    pairs = sorted((abs(a[1] - b[1]) + abs(a[2] - b[2]), i, j) for i, a in enumerate(old_grid) for j, b in enumerate(new_grid))
    used = set()
    for _, i, j in pairs:
        if i not in idx and j not in used:
            idx[i] = j
            used.add(j)
    collapsed = [i for i in range(no) if i not in idx]
    for i in collapsed:
        a = old_grid[i]
        idx[i] = min(range(nn), key=lambda j: (abs(a[1] - new_grid[j][1]) + abs(a[2] - new_grid[j][2]), j)) if nn else i
    return idx, collapsed


def _dedupe_named(o, dropped, path=""):
    """a list of {name: <tap name>} rows keeps the first row of every tap name (only reachable through a collapsed map)"""
    if isinstance(o, dict):
        for k, v in o.items():
            _dedupe_named(v, dropped, path + "/" + str(k))
    elif isinstance(o, list):
        if o and all(isinstance(x, dict) and isinstance(x.get("name"), str) and TAPREF.fullmatch(x["name"]) for x in o):
            seen, keep = set(), []
            for x in o:
                if x["name"] in seen:
                    dropped.append(path + "/" + x["name"])
                else:
                    seen.add(x["name"])
                    keep.append(x)
            o[:] = keep
        else:
            for i, x in enumerate(o):
                _dedupe_named(x, dropped, path)


def type_keyed_tables(plan, tn):
    """[(container, key)] of every dict row keyed by the type name outside partition_types (clock.tap_window / tap_offset per_port_ps.<type>,
    ...): the name-keyed tables of the type that live at die level"""
    out = []

    def walk(o):
        if isinstance(o, dict):
            if tn in o and isinstance(o[tn], (dict, list)):
                out.append((o, tn))
            for k, v in o.items():
                if k != tn:
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for k, v in plan.items():
        if k not in ("partition_types", "partitions", "ports", "lanes", "die"):
            walk(v)
    return out


def rederive_taps(old_plan, new_plan, tn, ops, plan_path, mpt_fn=None, die_tables=None):
    """grid+explicit clock taps after a stretch: the R4 grid is derived from the outline, so its tap count (and every added tap
    name clk_t<n_grid + i>) changes.  ONE injective old -> new index map (tap_index_map) renames, in one pass: the added tap table,
    every clk_t<i> / rst_n_t<i> / rr_t<i> name and 'tap' index inside the type, and every die-level table keyed by the type
    (type_keyed_tables; die_tables = a precomputed {type: [(container, key)]} when the caller walks many types).
    -> report (collapsed / dropped_duplicate_rows non-empty only when the new grid has fewer taps than the old one)"""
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
    gn = S._grid_taps(Pn, tn)
    added = ck.get("added_taps") or []                                               # already stretched
    idx, collapsed = tap_index_map(go, gn, len(added))
    for i, e in enumerate(added):
        e["name"] = "clk_t%d" % (len(gn) + i)
    # the added taps already carry their new names: substitute only the OTHER rows, never the table itself
    keep = ck.pop("added_taps", None)
    for k in list(t_new):
        t_new[k] = _subst(t_new[k], idx)
    if keep is not None:
        t_new["clock"]["added_taps"] = keep
    tabs = die_tables.get(tn, []) if die_tables is not None else type_keyed_tables(new_plan, tn)
    for c, k in tabs:
        c[k] = _subst(c[k], idx)
    dropped = []
    if collapsed:
        _dedupe_named(t_new, dropped)
    return {"grid_old": len(go), "grid_new": len(gn), "added": len(added), "renumbered": sum(1 for a, b in idx.items() if a != b),
            "die_tables": len(tabs), "collapsed": collapsed, "dropped_duplicate_rows": dropped}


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
