#!/usr/bin/env python3
"""KV-AREA-RST 2026-12-08: register stages on the KV die host-reset spine legs (hub_Wi rs_host_{die,hbm}_rst_n -> ri_*).

usage: rows_kv_hostrst_stages.py PLAN_IN PLAN_OUT REPORT [--base BASE_PLAN] [--clock-tree tree.json] [--hop 340] [--no-balance]

Writes reset.spine_relays: one registered relay TREE per host reset signal (die-top flops, clocked by the die clock), each
flop sited in a die cell bay inside the block it stands over; every segment (source pin -> flops -> sink ri_ pin) <= 405 um.
Balancing adds flops so that every leg of a signal has the same number of stages (release stays on one edge).
Bays: existing reserved_sites_um kind die_clock_tree of the type, minus those a clock cell of --clock-tree (built on --base)
uses.  A type whose outline differs from --base (or is not in it) is being re-laid out: bays may be ADDED there (appended to
its reserved_sites_um).  An unchanged type gets a new bay only if no path exists otherwise (reported: rebuild_unchanged).
No block pin, outline or face window changes.  Needs bind.py / die_trial.py / schema.py support (spine_relays.py)."""
import argparse
import heapq
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

REACH = 405.0
LIM = REACH - 3.0        # placement-time limit between bay centres (in-bay offsets move a flop < 3 um)
ROW_H = 0.27
BAY_W, BAY_H = 2.16, 1.35
SIG_OF = lambda ri: "hbm" if ri == "ri_core_rst_n" else "die"


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def xf(raw, part, pt):
    """type frame -> die frame (R0 / MX / MY / R180)"""
    w, h = raw["partition_types"][part["type"]]["outline_um"]
    x, y = pt
    X, Y = {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y)}[part.get("orient", "R0")]
    return (round(part["origin_um"][0] + X, 4), round(part["origin_um"][1] + Y, 4))


def inv(raw, part, pt):
    w, h = raw["partition_types"][part["type"]]["outline_um"]
    x, y = pt[0] - part["origin_um"][0], pt[1] - part["origin_um"][1]
    o = part.get("orient", "R0")
    return {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y)}[o]


def spine_pins(raw):
    """(legs [(sig, part, pin, die xy)], sources {sig: (part, pin, die xy)})"""
    legs, src = [], {}
    for p in raw["partitions"]:
        for q in raw["partition_types"][p["type"]].get("reset_spine_pins") or []:
            name, xy = q["name"], xf(raw, p, q["sites_um"][0])
            if name.startswith("ri_"):
                legs.append((SIG_OF(name), p["name"], name, xy))
            elif name.startswith("rs_host_"):
                sig = "hbm" if "_hbm_" in name else "die"
                k = int(name.rsplit("__", 1)[1])
                if sig not in src or k < src[sig][3]:
                    src[sig] = (p["name"], name, xy, k)
    return legs, {s: v[:3] for s, v in src.items()}


def core_rects(t):
    out = []
    for c in t.get("hard_cores") or []:
        o, s = c.get("origin_um"), c.get("outline_um") or c.get("size_um")
        if o and s:
            out.append((o[0] - 5, o[1] - 5, o[0] + s[0] + 5, o[1] + s[1] + 5))
        elif c.get("rect_um"):
            r = c["rect_um"]
            out.append((r[0] - 5, r[1] - 5, r[2] + 5, r[3] + 5))
        else:
            raise ValueError(f"hard core without a size: {c.get('inst')}")
    return out


class Bay:
    __slots__ = ("xy", "cap", "free", "part", "type", "local", "virtual", "rows", "cols")

    def __init__(s, xy, cap, part, tn, local, virtual, rows=3, cols=1):
        s.xy, s.cap, s.free, s.part, s.type, s.local, s.virtual = xy, cap, cap, part, tn, local, virtual
        s.rows, s.cols = rows, cols

    def slot(s, k):
        """die xy of the k-th flop of this bay: one per row (and per 2.16 um column), centred in the bay"""
        r, c = k % s.rows, k // s.rows
        return (round(s.xy[0] + (c - (s.cols - 1) / 2) * 2.16, 4), round(s.xy[1] + (r - (s.rows - 1) / 2) * ROW_H, 4))


def used_cells(base, tree):
    """{instance: [local xy]} of the die clock cells of tree.json, in the base plan's instance frames"""
    out = defaultdict(list)
    if not tree:
        return out
    grid = defaultdict(list)
    for p in base["partitions"]:
        w, h = base["partition_types"][p["type"]]["outline_um"]
        x, y = p["origin_um"]
        for i in range(int(x // 1000), int((x + w) // 1000) + 1):
            for j in range(int(y // 1000), int((y + h) // 1000) + 1):
                grid[i, j].append((x, y, x + w, y + h, p))
    for xy in tree["sites"].values():
        for x0, y0, x1, y1, p in grid[int(xy[0] // 1000), int(xy[1] // 1000)]:
            if x0 <= xy[0] < x1 and y0 <= xy[1] < y1:
                out[p["name"]].append(inv(base, p, xy))
                break
    return out


def collect_bays(raw, base, tree, new_types):
    used = used_cells(base, tree)
    bays = []
    for p in raw["partitions"]:
        tn = p["type"]
        t = raw["partition_types"][tn]
        w, h = t["outline_um"]
        u = defaultdict(list)
        for c in used.get(p["name"], []) if tn not in new_types else []:
            u[int(c[0] // 20), int(c[1] // 20)].append(c)
        have = []
        for r in (t.get("clock") or {}).get("reserved_sites_um") or []:
            if r.get("kind") != "die_clock_tree":
                continue
            x0, y0, x1, y1 = r["rect_um"]
            have.append((x0, y0, x1, y1))
            if x1 - x0 < 2.1 or y1 - y0 < 0.5:
                continue
            rows = int((y1 - y0 + 1e-6) / ROW_H)
            nr, nc = min(8, max(1, rows - 2)), max(1, int((x1 - x0 + 1e-6) / 2.16))      # at most 8 rows around the centre
            if nc > 4:
                nc = 4
            cap = min(8, nr * nc)
            hit = any(x0 - 0.5 <= c[0] <= x1 + 0.5 and y0 - 0.5 <= c[1] <= y1 + 0.5
                      for i in range(int((x0 - 1) // 20), int((x1 + 1) // 20) + 1)
                      for j in range(int((y0 - 1) // 20), int((y1 + 1) // 20) + 1) for c in u.get((i, j), []))
            if hit:
                continue
            loc = (round((x0 + x1) / 2, 4), round((y0 + y1) / 2, 4))
            bays.append(Bay(xf(raw, p, loc), cap, p["name"], tn, loc, False, nr, nc))
        # candidate NEW bays (used only with a penalty)
        cores = core_rects(t)
        y = 30.0
        while y < h - 5:
            x = 30.0
            while x < w - 5:
                lx, ly = round(math.floor(x / 0.054) * 0.054, 4), round(math.floor(y / 0.27) * 0.27, 4)
                if not any(a < lx + BAY_W / 2 and lx - BAY_W / 2 < c and b < ly + BAY_H / 2 and ly - BAY_H / 2 < d
                           for a, b, c, d in cores + have):
                    bays.append(Bay(xf(raw, p, (lx, ly)), 3, p["name"], tn, (lx, ly), True, 3, 1))
                x += 60.0
            y += 60.0
    return bays


class Grid:
    def __init__(s, items, cell):
        s.cell, s.d = cell, defaultdict(list)
        for b in items:
            s.d[int(b.xy[0] // cell), int(b.xy[1] // cell)].append(b)

    def near(s, xy, r):
        c = s.cell
        for i in range(int((xy[0] - r) // c), int((xy[0] + r) // c) + 1):
            for j in range(int((xy[1] - r) // c), int((xy[1] + r) // c) + 1):
                for b in s.d.get((i, j), ()):
                    if man(b.xy, xy) <= r + 1e-9:
                        yield b


def penalty(b, new_types):
    if not b.virtual:
        return 0.0
    return 0.3 if b.type in new_types else 1000.0


def thin(bays, new_types, cell=80.0):
    """one search candidate per die cell per kind: existing bay > new bay in a re-laid type > new bay elsewhere"""
    best = {}
    for b in bays:
        k = (int(b.xy[0] // cell), int(b.xy[1] // cell), b.part)
        key = (penalty(b, new_types), -b.cap, man(b.xy, ((k[0] + .5) * cell, (k[1] + .5) * cell)))
        if k not in best or key < best[k][0]:
            best[k] = (key, b)
    return [v[1] for v in best.values()]


def build_tree(source_xy, legs, grid, new_types, hop, alpha=0.8):
    """incremental A*: farthest sink first; a path may start at the source pin or at any tree flop (with free fan-out)"""
    nodes = [dict(xy=source_xy, bay=None, parent=None, depth=0)]
    in_tree = {}
    leaf, failed = {}, []
    for sig, part, pin, sxy in sorted(legs, key=lambda L: -man(source_xy, L[3])):
        heap, best, back, n = [], {}, {}, 0
        h = lambda xy: max(0.0, man(xy, sxy) - hop) / hop
        for i, nd in enumerate(nodes):
            c = alpha * nd["depth"]
            heapq.heappush(heap, (c + h(nd["xy"]), c, n, ("T", i)))
            best["T", i] = c
            n += 1
        goal = None
        while heap:
            _f, c, _n, k = heapq.heappop(heap)
            if c > best[k] + 1e-9:
                continue
            xy = nodes[k[1]]["xy"] if k[0] == "T" else k[1].xy
            if man(xy, sxy) <= hop and not (k == ("T", 0) and man(xy, sxy) > LIM):
                goal = k
                break
            for b in grid.near(xy, hop):
                if b in in_tree or b.free < 1:
                    continue
                nc = c + 1.05 + penalty(b, new_types) + 1e-5 * man(xy, b.xy)
                if nc < best.get(("B", b), 1e18):
                    best["B", b] = nc
                    back["B", b] = k
                    heapq.heappush(heap, (nc + h(b.xy) * 1.05, nc, n, ("B", b)))
                    n += 1
        if goal is None:
            failed.append(part)
            continue
        path = []
        k = goal
        while k[0] == "B":
            path.append(k[1])
            k = back[k]
        at = k[1]
        for b in reversed(path):
            b.free -= 1
            nodes.append(dict(xy=b.xy, bay=b, parent=at, depth=nodes[at]["depth"] + 1))
            at = len(nodes) - 1
            in_tree[b] = at
        leaf[part] = (pin, at, sxy)
    return nodes, leaf, failed


def balance(nodes, leaf, allbays, new_types, hop):
    """insert dwell flops above a node so that every leaf reaches the same depth; shared as high in the tree as possible"""
    kids = defaultdict(list)
    for i, nd in enumerate(nodes[1:], 1):
        kids[nd["parent"]].append(i)
    depth = {p: nodes[v[1]]["depth"] for p, v in leaf.items()}
    D = max(depth.values())
    need = {p: D - d for p, d in depth.items()}
    at = defaultdict(list)
    for p, v in leaf.items():
        at[v[1]].append(p)
    low = {}

    def subtree_min(i):
        stack, order = [i], []
        while stack:
            j = stack.pop()
            order.append(j)
            stack += kids[j]
        for j in reversed(order):
            low[j] = min([need[p] for p in at[j]] + [low[k] for k in kids[j]] + [10 ** 9])
    subtree_min(0)
    given, tail, added = {0: 0}, {}, 0       # tail[i] = [flop xy ...] after node i; leaf_tail[p] likewise
    ng = Grid([b for b in allbays if penalty(b, new_types) < 1000], 100.0)
    slack_r = LIM / 2 - 1       # any two dwell bays then stay within REACH; ends are checked per bay

    def take(center, ends, want):
        got = []
        for b in sorted(ng.near(center, slack_r), key=lambda b: (penalty(b, new_types), man(b.xy, center))):
            if any(man(b.xy, e) > LIM for e in ends):
                continue
            while b.free > 0 and len(got) < want:
                b.free -= 1
                got.append(b)
            if len(got) >= want:
                break
        return got
    order = [0]
    for i in order:
        order += kids[i]
    for i in order[1:]:
        par = nodes[i]["parent"]
        want = low[i] - given[par]
        ends = [nodes[par]["xy"]] + [nodes[k]["xy"] for k in kids[i]] + [leaf[p][2] for p in at[i]]
        got = take(nodes[i]["xy"], ends + [nodes[i]["xy"]], want) if want > 0 else []
        tail[i] = got
        given[i] = given[par] + len(got)
        added += len(got)
    def walk(start, end, want, slope):
        """want flops as a chain start -> ... -> end, each hop <= REACH, nearest free bay first; all or nothing"""
        cur, got = start, []
        for left in range(want, 0, -1):
            c = [b for b in ng.near(cur, LIM) if b.free > 0 and man(b.xy, end) <= LIM - 3 + (left - 1) * slope]
            if not c:
                for b in got:
                    b.free += 1
                return []
            b = min(c, key=lambda b: (penalty(b, new_types), man(b.xy, cur)))
            b.free -= 1
            got.append(b)
            cur = b.xy
        return got
    leaf_tail, residual = {}, {}
    for p, (pin, i, sxy) in sorted(leaf.items()):
        want = need[p] - given[i]
        prev = tail[i][-1].xy if tail.get(i) else nodes[i]["xy"]       # the flop the leaf chain actually starts from
        got = take(nodes[i]["xy"], [prev, nodes[i]["xy"], sxy], want) if want > 0 else []
        if len(got) < want:
            for x in got:
                x.free += 1
            got = walk(prev, sxy, want, 40.0) or walk(prev, sxy, want, 0.0)
            if not got:
                got = take(nodes[i]["xy"], [prev, nodes[i]["xy"], sxy], want)
        leaf_tail[p] = got
        added += len(got)
        if want - len(got) > 0:
            residual[p] = want - len(got)
    return D, tail, leaf_tail, residual, added


def flatten(sig, nodes, leaf, tail, leaf_tail, slots):
    """-> flops [[id, parent_id or None, x, y]], leaves {part: [pin, id]}, bays used per flop"""
    flops, ids, bay_of = [], {0: None}, []

    def add(parent, b):
        i = len(flops)
        k = slots[b]
        slots[b] += 1
        flops.append([i, parent, *b.slot(k)])
        bay_of.append(b)
        return i
    kids = defaultdict(list)
    for i, nd in enumerate(nodes[1:], 1):
        kids[nd["parent"]].append(i)
    order, out_id = [0], {0: None}
    for i in order:
        order += kids[i]
    for i in order[1:]:
        at = add(out_id[nodes[i]["parent"]], nodes[i]["bay"])
        for b in tail.get(i, []):
            at = add(at, b)
        out_id[i] = at
    leaves = {}
    for p, (pin, i, _s) in sorted(leaf.items()):
        at = out_id[i]
        for b in leaf_tail.get(p, []):
            at = add(at, b)
        leaves[p] = [pin, at]
    return flops, leaves, bay_of


def check(flops, leaves, src_xy, sink_xy):
    """independent walk: (max segment um, {part: stages})"""
    worst, stages = 0.0, {}
    for i, par, x, y in flops:
        a = src_xy if par is None else flops[par][2:4]
        worst = max(worst, man(a, (x, y)))
    for p, (pin, at) in leaves.items():
        a = src_xy if at is None else flops[at][2:4]
        worst = max(worst, man(a, sink_xy[p]))
        n = 0
        while at is not None:
            n, at = n + 1, flops[at][1]
        stages[p] = n
    return worst, stages


def apply(raw, base, tree, hop=340.0, do_balance=True, alpha=0.8):
    legs, src = spine_pins(raw)
    if not legs or set(src) != {L[0] for L in legs}:
        raise ValueError(f"host reset spine: {len(legs)} sinks, sources {sorted(src)}")
    if "spine_relays" in (raw.get("reset") or {}):
        raise ValueError("reset.spine_relays already declared: row already applied")
    bt = base["partition_types"]
    new_types = {tn for tn, t in raw["partition_types"].items() if tn not in bt or bt[tn]["outline_um"] != t["outline_um"]}
    allbays = collect_bays(raw, base, tree, new_types)
    search = thin(allbays, new_types)
    grid = Grid(search, 120.0)
    decl, rep = {}, dict(row="KV-HOSTRST-STAGES", hop_graph_um=hop, reach_um=REACH, signals={}, legs=[],
                         types_relaid=sorted(new_types))
    added_bays, unchanged_new, existing_use = defaultdict(set), defaultdict(set), Counter()
    flops_by_type = Counter()
    slots = Counter()                        # flops already placed per bay (both signals)
    for sig in sorted(src):
        sl = [L for L in legs if L[0] == sig]
        sp, spin, sxy = src[sig]
        nodes, leaf, failed = build_tree(sxy, sl, grid, new_types, hop, alpha)
        if failed:
            raise ValueError(f"{sig}: no relay path to {len(failed)} sinks, e.g. {failed[:4]}")
        tree_flops = len(nodes) - 1
        D, tail, leaf_tail, residual, npad = max(nodes[v[1]]["depth"] for v in leaf.values()), {}, {}, {}, 0
        if do_balance:
            D, tail, leaf_tail, residual, npad = balance(nodes, leaf, allbays, new_types, hop)
        flops, leaves, bay_of = flatten(sig, nodes, leaf, tail, leaf_tail, slots)
        worst, stages = check(flops, leaves, sxy, {L[1]: L[3] for L in sl})
        if worst > REACH + 1e-6:
            raise ValueError(f"{sig}: segment {worst:.1f} um over {REACH}")
        for b in bay_of:
            flops_by_type[b.type] += 1
            if b.virtual:
                (added_bays if b.type in new_types else unchanged_new)[b.type].add(b.local)
            else:
                existing_use[b.type] += 1
        decl[sig] = dict(source=dict(part=sp, pin=spin), depth=D, flops=flops, leaves=leaves)
        direct = [man(sxy, L[3]) for L in sl]
        rep["signals"][sig] = dict(
            legs=len(sl), before_over_405=sum(d > REACH for d in direct), before_over_2mm=sum(d > 2000 for d in direct),
            before_over_10mm=sum(d > 10000 for d in direct), before_max_um=round(max(direct), 1),
            before_total_um=round(sum(direct)), after_max_segment_um=round(worst, 1), after_over_405=0,
            tree_flops=tree_flops, balance_flops=npad, flops=len(flops), stages_max=max(stages.values()),
            stages_min=min(stages.values()), unbalanced_legs=len(residual), unbalanced_max=max(residual.values(), default=0))
        for _s, part, pin, xy in sl:
            tn = next(p["type"] for p in raw["partitions"] if p["name"] == part)
            rep["legs"].append(dict(signal=sig, part=part, type=tn, pin=pin, direct_um=round(man(sxy, xy), 1),
                                    release_cycles_added=stages[part]))
    for tn, locs in list(added_bays.items()) + list(unchanged_new.items()):
        rs = raw["partition_types"][tn].setdefault("clock", {}).setdefault("reserved_sites_um", [])
        for x, y in sorted(locs):
            r = [round(x - BAY_W / 2, 4), round(y - BAY_H / 2, 4), round(x + BAY_W / 2, 4), round(y + BAY_H / 2, 4)]
            rs.append(dict(kind="die_clock_tree", ref="KV-HOSTRST", rect_um=r, route_layers="M1-M2", stack_layers="M3-M7",
                           stack_um=[r]))
    raw.setdefault("reset", {})["spine_relays"] = decl
    rep.update(flops_total=sum(len(d["flops"]) for d in decl.values()),
               flops_by_block_type=dict(sorted(flops_by_type.items())),
               flops_in_existing_bays=sum(existing_use.values()),
               added_bays_relaid_types={k: len(v) for k, v in sorted(added_bays.items())},
               rebuild_unchanged={k: len(v) for k, v in sorted(unchanged_new.items())},
               pins_added=0, outlines_changed=0)
    return raw, rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--base"), ap.add_argument("--clock-tree")
    ap.add_argument("--hop", type=float, default=340.0)
    ap.add_argument("--no-balance", action="store_true")
    ap.add_argument("--alpha", type=float, default=0.8, help="latency weight of the tree (0 = fewest flops, 1 = shortest legs)")
    a = ap.parse_args(argv)
    if Path(a.plan_out).resolve() == Path(a.plan_in).resolve():
        raise SystemExit("PLAN_OUT must differ from PLAN_IN")
    raw = json.loads(Path(a.plan_in).read_text())
    base = json.loads(Path(a.base).read_text()) if a.base else raw
    tree = json.loads(Path(a.clock_tree).read_text()) if a.clock_tree else None
    raw, rep = apply(raw, base, tree, a.hop, not a.no_balance, a.alpha)
    rep["clock_cells_excluded"] = bool(tree)
    Path(a.plan_out).write_text(json.dumps(raw, indent=1) + "\n")
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print("KV_HOSTRST_STAGES", json.dumps({k: v for k, v in rep.items() if k not in ("legs", "types_relaid", "flops_by_block_type")}))


if __name__ == "__main__":
    main()
