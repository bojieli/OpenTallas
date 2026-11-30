#!/usr/bin/env python3
"""stn_reach.py: station reach projection and hop-length check (TOOLPLACE-BOUNDED, OWNER 11-29: with released seats the
tool places the relay / station registers, and every hop must still be within one cycle's reach, by construction).

Input is one placed-netlist dump (stn_reach.tcl; um, instance centres):
  CORE x0 y0 x1 y1
  BLK x0 y0 x1 y1                    hard-macro rectangle (obstacle: no cell inside, a repeated wire goes around)
  I id kind x y area movable name    kind S = register / latch, R = buffer / inverter, L = other logic, M = hard macro
  P id x y name                      block port
  N pin pin ...                      one signal net; pin = id:role[:x:y], role o = driver, d = data input,
                                     a = async set / reset, c = clock (ignored)

Model.  A hop is a register-to-register (or port / macro pin) data arc, traced through repeaters and combinational
logic.  Movable nodes are the released stations; every other end point is a fixed anchor.  Each arc that touches a
movable node must satisfy  |p(b) - p(a)|_1 <= L(arc), with L = limit - levels * (um per logic level).  In rotated
coordinates u = x + y, v = x - y this is |du| <= L and |dv| <= L: two independent 1-D systems of difference
constraints on a graph (chains, trees, reconvergence alike).

Solve (per axis):
  1. lo(i) = max over anchors (a - d(i,a)), hi(i) = min(a + d(i,a)), d = shortest path over the arc budgets (Dijkstra).
     The system is feasible exactly when lo <= hi everywhere.
  2. Infeasible: the anchor pair is reported with the number of extra stages it needs, and only the arcs of that path
     are widened, evenly, to the smallest budget that closes (never silently).
  3. Targets = the tool's own placement.  Dykstra's cyclic projection gives the least-squares nearest feasible point;
     a final Lipschitz extension (mean of the inf- and sup-convolutions with d, clipped to [lo, hi]) makes every
     arc hold exactly, whatever the iteration left.
The hop report gives both the end-to-end ("direct") length and the length through the cells now on the path.
Then: obstacles (a node inside a macro is pinned to a legal side and the rest re-solved; an arc whose shortest
rectilinear path detours is tightened by the detour), density spreading inside each node's own feasible box, re-seating
of the repeaters / logic on the moved arcs, and verification of every hop.  Pure Python (runs inside the ORFS image).
"""
import argparse
import heapq
import json
import math
import sys

INF = float("inf")


# ------------------------------------------------------------------------------------------------ dump
class Design:
    def __init__(self):
        self.core = (0.0, 0.0, 1e9, 1e9)
        self.blk = []
        self.inst = {}        # id -> dict(kind, x, y, area, mov, name)
        self.nets = []        # list of [(id, role, x, y)]
        self.out = {}         # id -> [net index it drives]
        self.inp = {}         # id -> [(net index, role, x, y)]

    def add_inst(self, i, kind, x, y, area=0.3, mov=False, name=None):
        self.inst[i] = dict(kind=kind, x=float(x), y=float(y), area=float(area), mov=bool(mov), name=name or i)

    def add_net(self, pins):
        k = len(self.nets)
        full = []
        for p in pins:
            i, role = p[0], p[1]
            x, y = (p[2], p[3]) if len(p) > 3 else (None, None)
            full.append((i, role, x, y))
            if role == "o":
                self.out.setdefault(i, []).append(k)
            elif role != "c":
                self.inp.setdefault(i, []).append((k, role, x, y))
        self.nets.append(full)

    def xy(self, i, x=None, y=None):
        if x is not None:
            return (x, y)
        r = self.inst[i]
        return (r["x"], r["y"])


def parse(lines):
    d = Design()
    for ln in lines:
        f = ln.rstrip("\n").split("\t")
        t = f[0]
        if t == "CORE":
            d.core = tuple(float(v) for v in f[1:5])
        elif t == "BLK":
            d.blk.append(tuple(float(v) for v in f[1:5]))
        elif t == "I":
            d.add_inst(f[1], f[2], f[3], f[4], f[5], f[6] == "1", f[7] if len(f) > 7 else f[1])
        elif t == "P":
            d.add_inst(f[1], "P", f[2], f[3], 0.0, False, f[4])
        elif t == "N":
            pins = []
            for tok in f[1:]:
                p = tok.split(":")
                pins.append((p[0], p[1], float(p[2]), float(p[3])) if len(p) > 3 else (p[0], p[1]))
            d.add_net(pins)
    return d


# ------------------------------------------------------------------------------------------------ arcs
THROUGH = ("R", "L")


def _loads(d, i):
    for k in d.out.get(i, ()):
        for j, role, x, y in d.nets[k]:
            if role == "d" or role == "a":
                yield j, role, x, y


def _drivers(d, i):
    for k, role, _x, _y in d.inp.get(i, ()):
        if role != "d":
            continue
        for j, r2, x, y in d.nets[k]:
            if r2 == "o":
                yield j, x, y


def trace(d, start, forward, cap, through=THROUGH):
    """data cone of register `start` -> {(end, x, y): (logic levels on the shortest-level path, [cells on it])}, truncated"""
    ends, seen, trunc = {}, {start}, False
    frontier = [(start, 0, [])]
    while frontier:
        i, lv, path = frontier.pop()
        steps = ((j, x, y) for j, role, x, y in _loads(d, i) if role == "d") if forward else _drivers(d, i)
        for j, x, y in steps:
            kind = d.inst[j]["kind"]
            if kind in through:
                if j in seen:
                    continue
                if len(seen) > cap:
                    trunc = True
                    continue
                seen.add(j)
                frontier.append((j, lv + (1 if kind == "L" else 0), path + [j]))
            elif kind in ("S", "M", "P"):
                key = (j, x, y)
                if key not in ends or ends[key][0] < lv:
                    ends[key] = (lv, path)
    return ends, trunc


def node_key(d, j, x, y):
    """graph node of an arc end: the instance, or one macro pin"""
    if d.inst[j]["kind"] == "M" and x is not None:
        return (j, round(x, 2), round(y, 2))
    return (j,)


def node_xy(d, n):
    if len(n) == 3:
        return (n[1], n[2])
    return d.xy(n[0])


def build_arcs(d, starts, cap=4000, through=THROUGH):
    """arcs touching any register in `starts` -> {(src node, dst node): (levels, cells)}, number of truncated cones"""
    arcs, ntr = {}, 0

    def put(a, b, lv, cells):
        if a == b:
            return
        old = arcs.get((a, b))
        if old is None or lv > old[0]:
            arcs[(a, b)] = (lv, cells)

    for i in starts:
        for forward in (True, False):
            ends, t = trace(d, i, forward, cap, through)
            ntr += t
            for (j, x, y), (lv, path) in ends.items():
                n = node_key(d, j, x, y)
                if forward:
                    put((i,), n, lv, path)
                else:
                    put(n, (i,), lv, path[::-1])
    return arcs, ntr


# ------------------------------------------------------------------------------------------------ 1-D solver
def _relax(adj, init, sign):
    """multi-source Dijkstra: val(i) = min_j (sign * init(j) + d(i,j)); -> val, pred, source"""
    val, pred, src = {}, {}, {}
    heap = [(sign * v, n, k, None, s) for k, (n, (v, s)) in enumerate(init.items())]   # k breaks ties
    heapq.heapify(heap)
    tick = len(heap)
    while heap:
        v, n, _k, p, s = heapq.heappop(heap)
        if n in val:
            continue
        val[n], pred[n], src[n] = v, p, s
        for m, w, _e in adj.get(n, ()):
            if m not in val:
                tick += 1
                heapq.heappush(heap, (v + w, m, tick, n, s))
    return val, pred, src


def bounds(movable, edges, anchors, L):
    """edges: [(a, b)] over node names; anchors: {node: coord}; L: [budget per edge].
    -> adj (movable-movable), lo, hi, and the (value, anchor) seeds"""
    adj = {}
    lo_seed, hi_seed = {}, {}
    for e, (a, b) in enumerate(edges):
        am, bm = a in movable, b in movable
        if am and bm:
            adj.setdefault(a, []).append((b, L[e], e))
            adj.setdefault(b, []).append((a, L[e], e))
        elif am or bm:
            n, k = (a, b) if am else (b, a)
            c = anchors[k]
            if n not in lo_seed or c - L[e] > lo_seed[n][0]:
                lo_seed[n] = (c - L[e], (k, e))
            if n not in hi_seed or c + L[e] < hi_seed[n][0]:
                hi_seed[n] = (c + L[e], (k, e))
    nlo, plo, slo = _relax(adj, lo_seed, -1)
    hi, phi, shi = _relax(adj, hi_seed, 1)
    lo = {n: -v for n, v in nlo.items()}
    return adj, lo, hi, (plo, slo, phi, shi)


def _path(n, pred, src, adj):
    """edges from node n back to the anchor of this label -> (edge indices, anchor)"""
    es = []
    cur = n
    while pred[cur] is not None:
        p = pred[cur]
        es.append(min((w, e) for m, w, e in adj[cur] if m == p)[1])
        cur = p
    anchor, e = src[n]
    es.append(e)
    return es, anchor


def make_feasible(movable, edges, anchors, L, tol=1e-6, rounds=60):
    """widen only the arcs of infeasible anchor-to-anchor paths, evenly -> (L, [violated paths], feasible)"""
    L = list(L)
    found = {}
    for _ in range(rounds):
        adj, lo, hi, (plo, slo, phi, shi) = bounds(movable, edges, anchors, L)
        bad = sorted((n for n in lo if n in hi and lo[n] > hi[n] + tol), key=lambda n: -(lo[n] - hi[n]))
        if not bad:
            return L, list(found.values()), True
        cand = []
        for n in bad:
            e1, a1 = _path(n, plo, slo, adj)
            e2, a2 = _path(n, phi, shi, adj)
            es = e1 + e2
            cand.append((abs(anchors[a1] - anchors[a2]) / len(es), es, a1, a2))
        touched = set()
        for _need, es, a1, a2 in sorted(cand, key=lambda c: -c[0]):   # tightest (um per hop) path first
            if touched.intersection(es):
                continue
            touched.update(es)
            span = abs(anchors[a1] - anchors[a2])
            have = sum(L[e] for e in es)
            if span <= have + tol:
                continue
            add = (span - have) / len(es) + 1e-3
            for e in es:
                L[e] += add
            key = (a1, a2)
            if key not in found or span > found[key]["span"]:
                found[key] = dict(a=a1, b=a2, span=span, hops=len(es), edges=list(es))
    return L, list(found.values()), False


def solve_axis(movable, edges, anchors, target, L, iters=300, tol=0.25):
    """nearest (least-squares, Dykstra) positions with |p_a - p_b| <= L on every edge; L must be feasible"""
    adj, lo, hi, _ = bounds(movable, edges, anchors, L)
    p = {n: target[n] for n in movable}
    mm = [(a, b, L[e]) for e, (a, b) in enumerate(edges) if a in movable and b in movable]
    corr = [0.0] * len(mm)
    box = {}
    for _ in range(iters):
        worst = 0.0
        for n in movable:
            y = p[n] + box.get(n, 0.0)
            c = min(max(y, lo.get(n, -INF)), hi.get(n, INF))
            box[n] = y - c
            worst = max(worst, abs(c - p[n]))
            p[n] = c
        for k, (a, b, w) in enumerate(mm):
            pa, pb = p[a] + corr[k], p[b] - corr[k]
            diff = pa - pb
            ex = diff - w if diff > w else diff + w if diff < -w else 0.0
            na, nb = pa - ex / 2.0, pb + ex / 2.0
            corr[k] = ex / 2.0
            worst = max(worst, abs(na - p[a]), abs(nb - p[b]))
            p[a], p[b] = na, nb
        if worst < tol:
            break
    # exact feasibility: mean of the inf- and sup-convolution of p with the graph metric, clipped to [lo, hi]
    ginf, _, _ = _relax(adj, {n: (p[n], None) for n in movable}, 1)
    nsup, _, _ = _relax(adj, {n: (p[n], None) for n in movable}, -1)
    return {n: min(max((ginf[n] - nsup[n]) / 2.0, lo.get(n, -INF)), hi.get(n, INF)) for n in movable}


def solve_xy(movable, edges, pos_anchor, target, budget):
    """2-D L1 solve through u = x + y, v = x - y -> positions, widened budgets, violation list, feasible flag"""
    L = list(budget)
    found, ok = [], True
    anc = {}
    for ax, f in enumerate((lambda x, y: x + y, lambda x, y: x - y)):
        anc[ax] = {n: f(*xy) for n, xy in pos_anchor.items()}
    for ax in (0, 1):                                    # widening on one axis only loosens the other: shared budgets
        L, bad, good = make_feasible(movable, edges, anc[ax], L)
        found += bad
        ok &= good
    sol = {}
    for ax, f in enumerate((lambda x, y: x + y, lambda x, y: x - y)):
        sol[ax] = solve_axis(movable, edges, anc[ax], {n: f(*target[n]) for n in movable}, L)
    pos = {n: ((sol[0][n] + sol[1][n]) / 2.0, (sol[0][n] - sol[1][n]) / 2.0) for n in movable}
    return pos, L, found, ok


# ------------------------------------------------------------------------------------------------ obstacles
def md(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def inside(p, r):
    return r[0] < p[0] < r[2] and r[1] < p[1] < r[3]


def obstacles(d, min_um):
    return [r for r in d.blk if min(r[2] - r[0], r[3] - r[1]) >= min_um]


def od(a, b, obs, margin=1000.0):
    """shortest rectilinear distance from a to b around the obstacle rectangles (Hanan grid of their edges)"""
    x0, x1 = sorted((a[0], b[0]))
    y0, y1 = sorted((a[1], b[1]))
    near = [r for r in obs if r[2] > x0 and r[0] < x1 or r[3] > y0 and r[1] < y1]
    near = [r for r in near if r[2] > x0 - margin and r[0] < x1 + margin and r[3] > y0 - margin and r[1] < y1 + margin
            and not inside(a, r) and not inside(b, r)]
    # an obstacle matters only if it cuts one of the two L-shaped routes' bounding box
    if not any(r[0] < x1 and r[2] > x0 and r[1] < y1 and r[3] > y0 or
               (x0 == x1 and r[0] < x0 < r[2] and r[1] < y1 and r[3] > y0) or
               (y0 == y1 and r[1] < y0 < r[3] and r[0] < x1 and r[2] > x0) for r in near):
        return md(a, b)
    xs = sorted({a[0], b[0]} | {v for r in near for v in (r[0], r[2])})
    ys = sorted({a[1], b[1]} | {v for r in near for v in (r[1], r[3])})
    ix, iy = {v: k for k, v in enumerate(xs)}, {v: k for k, v in enumerate(ys)}

    def blocked(p, q):
        m = ((p[0] + q[0]) / 2.0, (p[1] + q[1]) / 2.0)
        return any(inside(m, r) for r in near)

    start, goal = (ix[a[0]], iy[a[1]]), (ix[b[0]], iy[b[1]])
    best = {start: 0.0}
    heap = [(0.0, start)]
    while heap:
        v, n = heapq.heappop(heap)
        if n == goal:
            return v
        if v > best[n]:
            continue
        p = (xs[n[0]], ys[n[1]])
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            m = (n[0] + dx, n[1] + dy)
            if not (0 <= m[0] < len(xs) and 0 <= m[1] < len(ys)):
                continue
            q = (xs[m[0]], ys[m[1]])
            if blocked(p, q):
                continue
            w = v + md(p, q)
            if w < best.get(m, INF):
                best[m] = w
                heapq.heappush(heap, (w, m))
    return INF


def sides(p, r, eps=1.0):
    return [(r[0] - eps, p[1]), (r[2] + eps, p[1]), (p[0], r[1] - eps), (p[0], r[3] + eps)]


# ------------------------------------------------------------------------------------------------ project
def clip_core(p, core):
    return (min(max(p[0], core[0]), core[2]), min(max(p[1], core[1]), core[3]))


def project(d, limit=405.0, solve_frac=0.92, level_um=30.0, hard=580.0, obs_min=100.0, spread_util=0.6, bin_um=5.0,
            cap=4000, max_obs_rounds=6):
    movers = [i for i, r in d.inst.items() if r["mov"] and r["kind"] == "S"]
    arcs, ntr = build_arcs(d, movers, cap)
    keys = sorted(arcs, key=repr)
    movable = {(i,) for i in movers}
    anchors = {n: node_xy(d, n) for k in keys for n in k if n not in movable}
    target = {(i,): d.xy(i) for i in movers}
    budget = [max(limit * solve_frac - arcs[k][0] * level_um, limit * solve_frac / 2.0) for k in keys]
    obs = obstacles(d, obs_min)
    pinned = {}                                        # movable nodes fixed to an obstacle side
    extra = [0.0] * len(keys)                          # detour length of an arc around obstacles
    for rnd in range(max_obs_rounds):
        mov = movable - set(pinned)
        anc = dict(anchors)
        anc.update(pinned)
        pos, L, found, ok = solve_xy(mov, keys, anc, target, [max(b - x, 1.0) for b, x in zip(budget, extra)])
        pos = {n: clip_core(p, d.core) for n, p in pos.items()}
        pos.update(pinned)
        allpos = dict(anchors)
        allpos.update(pos)
        changed = False
        for n in sorted(mov, key=repr):
            for r in obs:
                if inside(pos[n], r):
                    nb = [(allpos[b if a == n else a], L[e]) for e, (a, b) in enumerate(keys) if n in (a, b)]
                    cand = [clip_core(c, d.core) for c in sides(pos[n], r)]
                    cand = [c for c in cand if not any(inside(c, o) for o in obs)] or cand
                    best = min(cand, key=lambda c: (sum(max(0.0, od(c, q, obs) - w) for q, w in nb), md(c, pos[n])))
                    pinned[n] = best
                    pos[n] = allpos[n] = best
                    changed = True
                    break
        for e, (a, b) in enumerate(keys):
            if obs and (a in movable or b in movable):
                det = od(allpos[a], allpos[b], obs) - md(allpos[a], allpos[b])
                if det > extra[e] + 1.0 and det != INF:
                    extra[e] = det
                    changed = True
        if not changed:
            break
    infeas = report_infeasible(anchors, pinned, found, keys, limit, d)
    allpos = dict(anchors)
    allpos.update(pos)
    nspread = spread(d, movable - set(pinned), keys, L, allpos, obs, spread_util, bin_um) if spread_util else 0
    moves = {n[0]: allpos[n] for n in movable}
    cells = reseat_cells(d, arcs, moves, obs)
    moves.update(cells)
    stats = dict(movable=len(movers), arcs=len(keys), truncated_cones=ntr, solved=ok, pinned_at_obstacle=len(pinned),
                 spread_moves=nspread, cells_reseated=len(cells), infeasible=infeas,
                 disp=quant([md(allpos[(i,)], d.xy(i)) for i in movers]))
    return moves, stats


def report_infeasible(anchors, pinned, found, keys, limit, d):
    out = []
    anc = dict(anchors)
    anc.update(pinned)
    for f in sorted(found, key=lambda f: -f["span"]):
        a, b = f["a"], f["b"]
        dist = md(anc[a], anc[b])
        need = max(1, int(math.ceil(max(dist, f["span"]) / limit - 1e-9)))
        if need <= f["hops"]:                          # only the solve margin (or logic levels) is short, not stages
            if f["span"] / f["hops"] <= limit:
                continue
        out.append(dict(a=d.inst[a[0]]["name"], b=d.inst[b[0]]["name"], dist_um=round(dist, 1), span_um=round(f["span"], 1),
                        hops=f["hops"], hops_needed=need, extra_stages=max(0, need - f["hops"]),
                        um_per_hop=round(f["span"] / f["hops"], 1)))
    return out


def quant(v):
    if not v:
        return {}
    v = sorted(v)
    return dict(p50=round(v[len(v) // 2], 1), p90=round(v[int(len(v) * 0.9)], 1), max=round(v[-1], 1))


def spread(d, movable, keys, L, allpos, obs, util, bin_um, reach=200.0):
    """move stations out of over-full bins, each only within the box its own arcs allow (so no hop gets longer than L)"""
    area = {}
    mv = {n[0] for n in movable}

    def key(p):
        return (int(p[0] // bin_um), int(p[1] // bin_um))

    for i, r in d.inst.items():
        if r["kind"] in ("S", "R", "L") and i not in mv:
            k = key((r["x"], r["y"]))
            area[k] = area.get(k, 0.0) + r["area"]
    for n in movable:
        k = key(allpos[n])
        area[k] = area.get(k, 0.0) + d.inst[n[0]]["area"]
    nbrs = {}
    for e, (a, b) in enumerate(keys):
        if a in movable:
            nbrs.setdefault(a, []).append((b, L[e]))
        if b in movable:
            nbrs.setdefault(b, []).append((a, L[e]))
    cap = util * bin_um * bin_um
    rings = {}
    nmax = int(reach // bin_um)
    for dx in range(-nmax, nmax + 1):
        for dy in range(-nmax, nmax + 1):
            rings.setdefault(abs(dx) + abs(dy), []).append((dx, dy))
    moved = 0
    full_to = {}                                       # source bin -> first ring that may still have room
    for n in sorted(movable, key=repr):
        k = key(allpos[n])
        a = d.inst[n[0]]["area"]
        if area[k] <= cap:
            continue
        u0 = max((allpos[m][0] + allpos[m][1] - w for m, w in nbrs.get(n, ())), default=-INF)
        u1 = min((allpos[m][0] + allpos[m][1] + w for m, w in nbrs.get(n, ())), default=INF)
        v0 = max((allpos[m][0] - allpos[m][1] - w for m, w in nbrs.get(n, ())), default=-INF)
        v1 = min((allpos[m][0] - allpos[m][1] + w for m, w in nbrs.get(n, ())), default=INF)
        done = False
        for ring in range(full_to.get(k, 1), nmax + 1):
            room = False
            for dx, dy in rings.get(ring, ()):
                k2 = (k[0] + dx, k[1] + dy)
                if area.get(k2, 0.0) + a > cap:
                    continue
                p = ((k2[0] + 0.5) * bin_um, (k2[1] + 0.5) * bin_um)
                if not (d.core[0] <= p[0] <= d.core[2] and d.core[1] <= p[1] <= d.core[3]):
                    continue
                room = True
                if not (u0 <= p[0] + p[1] <= u1 and v0 <= p[0] - p[1] <= v1) or any(inside(p, r) for r in obs):
                    continue
                area[k] -= a
                area[k2] = area.get(k2, 0.0) + a
                allpos[n] = p
                moved += 1
                done = True
                break
            if done:
                break
            if not room and ring == full_to.get(k, 1):
                full_to[k] = ring + 1
    return moved


def reseat_cells(d, arcs, moves, obs, sweeps=8, tol=5.0):
    """repeaters / logic on arcs whose end moved follow it: median of their connected cells, a few Gauss-Seidel sweeps"""
    moved = {i for i, p in moves.items() if md(p, d.xy(i)) > tol}
    cells = set()
    for (a, b), (_lv, path) in arcs.items():
        if a[0] in moved or b[0] in moved:
            cells.update(path)
    if not cells:
        return {}
    cur = {i: p for i, p in moves.items()}
    nb = {}
    for c in cells:
        s = []
        for k in d.out.get(c, ()):
            s += [(j, x, y) for j, role, x, y in d.nets[k][:64] if j != c and role == "d"]
        for k, role, _x, _y in d.inp.get(c, ()):
            if role == "d":
                s += [(j, x, y) for j, r2, x, y in d.nets[k] if r2 == "o"]
        nb[c] = s
    order = sorted(cells)
    for _ in range(sweeps):
        for c in order:
            pts = [cur.get(j) or d.xy(j, x, y) for j, x, y in nb[c]]
            if not pts:
                continue
            xs = sorted(p[0] for p in pts)
            ys = sorted(p[1] for p in pts)
            m = len(pts)
            p = ((xs[(m - 1) // 2] + xs[m // 2]) / 2.0, (ys[(m - 1) // 2] + ys[m // 2]) / 2.0)
            p = clip_core(p, d.core)
            if not any(inside(p, r) for r in obs):
                cur[c] = p
    return {c: cur[c] for c in order if c in cur and md(cur[c], d.xy(c)) > 0.5}


# ------------------------------------------------------------------------------------------------ check
def check(d, limit=405.0, hard=580.0, obs_min=100.0, cap=4000, top=20):
    """post-placement hop-length report: "station" = every data arc (through repeaters and logic) of a station register
    (the movable-flagged ones: the generator seats the release option frees, whatever this kit did with them);
    "all" = every repeater-only register / port hop of the design"""
    mov = {i for i, r in d.inst.items() if r["mov"] and r["kind"] == "S"}
    obs = obstacles(d, obs_min)
    regs = [i for i, r in d.inst.items() if r["kind"] == "S"]
    out = dict(schema="opentallas.stn_reach_check/1", limit_um=limit, hard_um=hard, stations=len(mov))
    for g, starts, through in (("station", sorted(mov), THROUGH), ("all", regs, ("R",))):
        arcs, ntr = build_arcs(d, starts, cap, through)
        recs = []
        for (a, b), (lv, path) in arcs.items():
            pa, pb = node_xy(d, a), node_xy(d, b)
            direct = od(pa, pb, obs) if obs else md(pa, pb)
            pts = [pa] + [d.xy(c) for c in path] + [pb]
            routed = sum(md(pts[k], pts[k + 1]) for k in range(len(pts) - 1))
            recs.append((max(direct, routed), direct, lv, a, b))
        recs.sort(key=lambda r: -r[0])
        out[g] = dict(hops=len(recs), truncated_cones=ntr, max_um=round(recs[0][0], 1) if recs else 0.0,
                      max_direct_um=round(max((r[1] for r in recs), default=0.0), 1),
                      over_limit=sum(r[0] > limit for r in recs), over_hard=sum(r[0] > hard for r in recs),
                      direct_over_limit=sum(r[1] > limit for r in recs), direct_over_hard=sum(r[1] > hard for r in recs),
                      worst=[dict(um=round(r[0], 1), direct_um=round(r[1], 1), levels=r[2], src=d.inst[r[3][0]]["name"],
                                  dst=d.inst[r[4][0]]["name"], src_station=r[3][0] in mov, dst_station=r[4][0] in mov)
                             for r in recs[:top] if r[0] > limit])
    return out


def line(tag, c):
    # "path" = through the repeaters / logic as placed now; "direct" = end to end (what station positions decide)
    return "%s %s: " % (tag, "PASS" if not (c["station"]["over_hard"] or c["all"]["over_hard"]) else "WARN") + "; ".join(
        "%s hops %d path max %.0f um over %.0f: %d over %.0f: %d, direct max %.0f um over %.0f: %d over %.0f: %d" %
        (g, c[g]["hops"], c[g]["max_um"], c["limit_um"], c[g]["over_limit"], c["hard_um"], c[g]["over_hard"],
         c[g]["max_direct_um"], c["limit_um"], c[g]["direct_over_limit"], c["hard_um"], c[g]["direct_over_hard"])
        for g in ("station", "all"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mode", choices=("project", "check"))
    ap.add_argument("dump")
    ap.add_argument("--moves", help="project: TSV (id x y) of new positions")
    ap.add_argument("--report", required=True)
    ap.add_argument("--limit", type=float, default=405.0)
    ap.add_argument("--hard", type=float, default=580.0)
    ap.add_argument("--solve-frac", type=float, default=0.92)
    ap.add_argument("--level-um", type=float, default=30.0)
    ap.add_argument("--obs-min", type=float, default=100.0)
    ap.add_argument("--util", type=float, default=0.6)
    a = ap.parse_args(argv)
    with open(a.dump) as fh:
        d = parse(fh)
    if a.mode == "check":
        c = check(d, a.limit, a.hard, a.obs_min)
        json.dump(c, open(a.report, "w"), indent=1)
        print(line("OT_STNREACH_CHECK", c))
        return 0
    moves, st = project(d, a.limit, a.solve_frac, a.level_um, a.hard, a.obs_min, a.util)
    with open(a.moves, "w") as fh:
        for i, p in moves.items():
            fh.write("%s\t%.3f\t%.3f\n" % (i, p[0], p[1]))
    json.dump(st, open(a.report, "w"), indent=1)
    print("OT_STNREACH_PROJECT %d stations, %d arcs, %d cells re-seated, displacement p50 %s p90 %s max %s um, "
          "%d pinned at obstacles" % (st["movable"], st["arcs"], st["cells_reseated"], st["disp"].get("p50"),
                                      st["disp"].get("p90"), st["disp"].get("max"), st["pinned_at_obstacle"]))
    inf = st["infeasible"]
    if inf or not st["solved"]:
        print("OT_STNREACH_INFEASIBLE WARNING: %d anchor pairs cannot meet %.0f um per hop with the stages present "
              "(worst %s); extra stages needed (plan row): max %d per chain" %
              (len(inf), a.limit, json.dumps(inf[:3]), max((r["extra_stages"] for r in inf), default=0)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
