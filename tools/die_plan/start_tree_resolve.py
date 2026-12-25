#!/usr/bin/env python3
"""start_tree_resolve.py -- die-level START tree re-solved for reach, with every part's count origin kept exactly.

Problem (DIE-INTEG HEADSTART): the die START provider (one ot_dp_landing_origin per virtual 'st:' region) must meet the
405 um registered reach on EVERY edge, including the last stage -> part START pin, without any new part strap / pin and
without changing any part region's PAD / EDGE_FALL or any ring K.

Method.  The bound origins A_v of the W-frame bind are n(child) = n(parent) + PAD + 2 + (1 if EDGE_FALL else 0) along the
bound tree; the tool refuses a base whose ring identities K + 1 + A_dst - A_src + freg == sched_lat do not hold per
crossing-graph component.  The new tree may have any number of stages, as long as every part v gets
n_new(v) = A_v + D with one die-wide D (boot latency only: ring latency, K, straps and relative origins unchanged).
  1. geometry: stage sites are free variables; Manhattan 1-center sweeps in (x+y, x-y); die relay stages (same origin
     module, die-owned region) on edges that still exceed the reach; legal die sites (die_trial SiteMap) and, for types
     with a bay map, one free flop-sized bay per flop.
  2. cycles: n_new from MEASURED clock arrivals (nearest built tap of the stage site; the part's own tap next to its START
     pin): J(d) = -floor((d - off) / T), off = 0 rise / T/2 fall.  Die-owned edges choose the sampling edge farther from
     a boundary on all corners; part edges keep the part's bound edge (reported if not clean).
  3. equalisation: PAD of die-owned stages only, pushed as high in the tree as possible; a part fed by a stage that also
     feeds something with another need gets its own final stage.
Result is physical-arrival dependent: re-run on the die clock of record (same command, new --arr); stage count and sites
stay, only die PAD / EDGE_FALL (and D) move.  --keep-sites does that.

  resolve --plan P --sidecar S --stages start_stages.json --arr TT=tap_arrivals_TT.json [--arr FF=...] --out DIR
          [--bays TYPE=map.json.gz | --bay-maps DIR [--bay-maps-keep N]] [--keep-sites OUT/start_stages.json]
"""
import argparse
import bisect
import collections
import copy
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import start_cell_geom as G

T_PS = 833.0
REACH = 405.0
CLEAN_PS = 83.9          # count_align start_skew_limit_min: sample distance of a clean start edge
FLOP_W, ROW = 1.08, 0.27     # FLOP_W: the legacy flop-only width (start_cell_geom.LEGACY_FLOP_W_UM); the stage geometry comes from start_cell_geom
ROW_FLOPS = 8            # a stage row segment holds at most this many flops; more PAD -> further rows
SETTLE = 88
PIN_IN = "cland_tstart_in"


class ResolveError(ValueError):
    pass


def J(d, off, T=T_PS):
    return -math.floor((d - off) / T)


def bdist(d, off, T=T_PS):
    f = (d - off) % T
    return min(f, T - f)


def bound_origins(side):
    """A_v of every part region of the sidecar (bound convention) and its check against every ring identity.
    -> ({part: A}, report)."""
    ca = side["count_aligned"]
    R = ca["regions"]
    memo = {}

    def n(x):
        chain = []
        while x not in memo:
            r = R[x]
            if r["parent"] is None:
                memo[x] = 0
                break
            chain.append(x)
            x = r["parent"]
        for y in reversed(chain):
            r = R[y]
            memo[y] = memo[r["parent"]] + int(r["pad"]) + 2 + int(bool(r["edge_fall"]))
        return memo[chain[0]] if chain else memo[x]
    A = {x: n(x) for x in R if not x.startswith("st:")}
    for q, p in ca.get("parts", {}).items():
        if p.get("role") == "relay":
            A[q] = A[p["src"]] + int(p["stages"])
    return A, ring_check(side, A)


def ring_check(side, A):
    rows = {r["port"]: r for r in side["ports"]}
    adj = collections.defaultdict(list)
    for pid, c in side["count_aligned"]["ports"].items():
        r = rows[pid]
        d = c["sched_lat"] - c["K"] - 1 - int(c.get("freg", 0))
        adj[r["src"]].append((r["dst"], d, pid))
        adj[r["dst"]].append((r["src"], -d, pid))
    missing = sorted(set(adj) - set(A))
    if missing:
        raise ResolveError(f"ring parts without a START origin: {missing[:5]}")
    seen, comps, bad = set(), 0, []
    for s0 in sorted(adj):
        if s0 in seen:
            continue
        comps += 1
        seen.add(s0)
        st = [s0]
        while st:
            x = st.pop()
            for y, d, pid in adj[x]:
                if A[y] - A[x] != d:
                    bad.append(pid)
                if y not in seen:
                    seen.add(y)
                    st.append(y)
    bad = sorted(set(bad))
    return dict(crossings=len(side["count_aligned"]["ports"]), components=comps, identity_failures=len(bad), first=bad[:10])


class RingOrigins(dict):
    """part origins of a STRAP-form bind (S81; --origins ring): A[part] = potential of the part in its ring component.
    The crossing identities sched_lat = K + 1 + N_dst - N_src (+ FREG) and the intra-region relay steps fix N only up to
    one constant per connected component of the crossing graph: parts of different components exchange no counted word,
    so each component takes its own boot offset.  rebase(n0) moves every component as early as the tree's arrivals n0
    allow (the latest part of a component decides); the dict then holds potential - (Dmax - D_component), so the
    die-wide relation got == A + D of equalise / verify is unchanged."""

    def __init__(self, pot, comp):
        super().__init__(pot)
        self.pot, self.comp, self.shift = dict(pot), dict(comp), {}

    def rebase(self, n0):
        d = collections.defaultdict(lambda: None)
        for q, v in n0.items():
            c = self.comp[q]
            x = v - self.pot[q]
            d[c] = x if d[c] is None else max(d[c], x)
        dmax = max(d.values())
        self.shift = {c: v - dmax for c, v in d.items()}
        for q in self.pot:
            if self.comp[q] in self.shift:
                self[q] = self.pot[q] + self.shift[self.comp[q]]


def ring_edges(side):
    """[(src part, dst part, N_dst - N_src, name)] the bind fixes: every counted crossing and every intra-region relay"""
    rows = {r["port"]: r for r in side["ports"]}
    ca = side["count_aligned"]
    out = [(rows[pid]["src"], rows[pid]["dst"], c["sched_lat"] - c["K"] - 1 - int(c.get("freg", 0)), pid)
           for pid, c in sorted(ca["ports"].items())]
    out += [(p["src"], q, int(p["stages"]), f"relay:{q}") for q, p in sorted(ca.get("parts", {}).items())
            if p.get("role") == "relay"]
    return out


def ring_origins(side):
    """-> (RingOrigins of every part region and relay part, report).  Refuses a bind whose identities contradict each
    other around a loop (no START tree can serve it)."""
    ca = side["count_aligned"]
    adj = collections.defaultdict(list)
    edges = ring_edges(side)
    for s, d, n, pid in edges:
        adj[s].append((d, n, pid))
        adj[d].append((s, -n, pid))
    names = sorted(set(adj) | {x for x in ca["regions"] if not x.startswith("st:")})
    pot, comp, bad, k = {}, {}, [], 0
    for s0 in names:
        if s0 in pot:
            continue
        pot[s0], comp[s0] = 0, k
        st = [s0]
        while st:
            x = st.pop()
            for y, n, pid in adj[x]:
                if y not in pot:
                    pot[y], comp[y] = pot[x] + n, k
                    st.append(y)
                elif pot[y] - pot[x] != n:
                    bad.append(pid)
        k += 1
    bad = sorted(set(bad))
    if bad:
        raise ResolveError(f"ring identities contradict each other on {len(bad)} crossings: {bad[:5]}")
    low = collections.defaultdict(lambda: 10 ** 9)
    for q, v in pot.items():
        low[comp[q]] = min(low[comp[q]], v)
    pot = {q: v - low[comp[q]] for q, v in pot.items()}
    size = collections.Counter(comp.values())
    span = collections.Counter()
    for q, v in pot.items():
        span[comp[q]] = max(span[comp[q]], v)
    return RingOrigins(pot, comp), dict(crossings=len(ca["ports"]), relay_steps=len(edges) - len(ca["ports"]), components=k,
                                        identity_failures=0, first=[], origins="ring", largest_component=max(size.values()),
                                        max_potential_span=max(span.values()))


def ring_verify(side, got):
    """independent re-check on the solved origins: every crossing / relay identity of the bind, with the relay parts
    taken from their origin part.  -> [failing names]"""
    n = dict(got)
    for q, p in side["count_aligned"].get("parts", {}).items():
        if p.get("role") == "relay" and p["src"] in n:
            n[q] = n[p["src"]] + int(p["stages"])
    return sorted(pid for s, d, k, pid in ring_edges(side) if s not in n or d not in n or n[d] - n[s] != k)


def seed_stages(side, pins):
    """ot_start_stages/1 seed of a bind that never had a physical START provider (S81 strap form): the bound tree shape
    and output map, every stage at the centre of the START pins below it.  Sites are only a start point: resolve moves
    every stage and adds the relays."""
    R = side["count_aligned"]["regions"]
    virt = sorted(x for x in R if x.startswith("st:"))
    roots = [x for x in virt if R[x]["parent"] is None]
    if len(roots) != 1:
        raise ResolveError(f"seed: the bind needs one virtual START root, found {len(roots)}")
    kids = collections.defaultdict(list)
    for x, r in R.items():
        if r["parent"] is not None:
            if r["parent"] not in R or not r["parent"].startswith("st:"):
                raise ResolveError(f"seed: region {x} has a parent that is not a virtual stage ({r['parent']})")
            kids[r["parent"]].append(x)
    below = {}

    def leaves(x):
        if x not in below:
            below[x] = [x] if not x.startswith("st:") else [q for k in sorted(kids[x]) for q in leaves(k)]
        return below[x]
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 10000))
    ids = {x: f"s{i}" for i, x in enumerate(virt)}
    stages = []
    for x in virt:
        ps = [pins[q] for q in leaves(x)]
        if not ps:
            raise ResolveError(f"seed: stage {x} feeds no part")
        cx, cy = sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)
        stages.append(dict(id=ids[x], region=x, parent=R[x]["parent"], root=R[x]["parent"] is None,
                           rect_um=[cx - G.row_width_um(4) / 2, cy, cx + G.row_width_um(4) / 2, cy + ROW]))
    outs = [dict(port=start_pid(R[q]["parent"], q), dst_region=q, dst_part=q, net="pst_" + re.sub(r"\W", "_", q),
                 stage=ids[R[q]["parent"]]) for q in sorted(R) if not q.startswith("st:")]
    return dict(schema="ot_start_stages/1", seed="sidecar bind tree, stages at the centre of their START pins",
                stages=stages, die_inputs=[], die_outputs=outs)


def wavefront_exports(P):
    """registered raw reset sources of a die without declared raw exports (S81): every native wavefront output pin that
    already drives a child's reset in the die reset network (reset_route.network).  A stage is one more load on that
    existing net; no type, pin or RTL changes.  -> ([(part, pin, [x, y, x, y], release)], {(part, pin): die net})"""
    import reset_route as RR
    net = RR.network(P)
    rel, wire = {}, {}
    for e in net["edges"]:
        k = (e["src"]["part"], e["src"]["pin"])
        rel[k] = max(rel.get(k, 0), int(e["release_cycles"]))
        wire[k] = e["net"]
    out = []
    for (part, pin), r in sorted(rel.items()):
        q = next(x for x in RR.scalar_pins(P, P.parts[part]["type"]) if x["name"] == pin)
        xy = [round(v, 4) for v in P.to_die(part, q["xy_um"])]
        out.append((part, pin, xy + xy, r))
    return out, wire


class Arrivals:
    """built clock arrivals (die_sta_related tap_arrivals_<C>.json): nearest tap of any part / of one part"""
    B = 200.0

    def __init__(self, doc):
        self.b = collections.defaultdict(list)
        self.part = collections.defaultdict(list)
        self.port = {}                  # built stage taps (start_stage_emit proof: measured_port = t_st_<id>__clk)
        for t in doc["taps"]:
            if t.get("part") is None:
                if t.get("measured_port"):
                    x, y = t["xy_um"]
                    self.port[t["measured_port"]] = (x, y, float(t["late_ps"]),
                                                     float(t.get("fall_late_ps", t["late_ps"])), t["measured_port"])
                continue
            x, y = t["xy_um"]
            e = (x, y, float(t["late_ps"]), float(t.get("fall_late_ps", t["late_ps"])), t["port"])
            self.b[int(x // self.B), int(y // self.B)].append(e)
            self.part[t["part"]].append(e)

    def add_stage_arr(self, text):
        """built stage taps of an arrival read-out (die_trial / combo lines 'T <port> <late> <early>', both-edge 'F ...'):
        every t_st_<id>__clk port"""
        rise, fall = {}, {}
        for line in text.splitlines():
            q = line.split()
            if len(q) >= 3 and q[0] in ("T", "F") and q[1].startswith("t_st_"):
                (rise if q[0] == "T" else fall)[q[1]] = float(q[2])
        for port, v in rise.items():
            self.port[port] = (None, None, v, fall.get(port, v), port)
        return len(rise)

    @staticmethod
    def best(c, xy):
        return min(c, key=lambda e: (abs(e[0] - xy[0]) + abs(e[1] - xy[1]), e[4]))

    def near(self, xy):
        i, j = int(xy[0] // self.B), int(xy[1] // self.B)
        r, got = 0, []
        while True:
            ring = [(a, b) for a in range(i - r, i + r + 1) for b in range(j - r, j + r + 1)
                    if max(abs(a - i), abs(b - j)) == r]
            for k in ring:
                got += self.b.get(k, ())
            if got:
                e = self.best(got, xy)
                if abs(e[0] - xy[0]) + abs(e[1] - xy[1]) <= r * self.B or r > 60:
                    return e
            r += 1
            if r > 200:
                raise ResolveError(f"no clock tap near {xy}")

    def of_part(self, part, xy):
        if part not in self.part:
            raise ResolveError(f"no clock tap of part {part}")
        return self.best(self.part[part], xy)


class Node:
    def __init__(self, nid, region, parent, pos, src=None, root=False):
        self.id, self.region, self.parent, self.pos, self.src, self.root = nid, region, parent, pos, src, root
        self.kids, self.parts, self.neg = [], [], set()
        self.pad, self.fall, self.flops = 0, False, 4
        self.rect, self.sites, self.reset, self.rrel = None, None, None, []

    def size(self):
        n = self.flops
        return (G.row_width_um(min(n, ROW_FLOPS), n), ((n - 1) // ROW_FLOPS + 1) * ROW)


def tap_of(n):
    return f"t_st_{n.id}__clk"


def centre(r):
    return ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)


def hop(a, b):
    return max(abs(x - u) + abs(y - v) for x in (a[0], a[2]) for y in (a[1], a[3]) for u in (b[0], b[2]) for v in (b[1], b[3]))


def md(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def half(n):
    w, h = n.size()
    return (w + h) / 2


class Tree:
    def __init__(self, stages, pins, exports, reach=REACH):
        """stages: ot_start_stages/1 rows; pins {part: die xy of its START pin}; exports [(part, port, xy, release)]"""
        self.reach = reach
        self.reach_regions = []         # [(x0, y0, x1, y1, reach)]: a lower reach where an edge end lies in the rectangle (--reach-regions)
        self.pins, self.exports = pins, exports
        self.reset_nets = None          # --reset-source wavefront: {(part, pin): existing die reset net}
        by = {s["region"]: s for s in stages["stages"]}
        self.N = {}
        for s in stages["stages"]:
            if s.get("relay"):
                raise ResolveError("input stage manifest already carries relays")
            self.N[s["region"]] = Node(s["id"], s["region"], s["parent"], centre(s["rect_um"]), src=s, root=bool(s["root"]))
        for r, n in self.N.items():
            if n.parent is not None:
                self.N[n.parent].kids.append(r)
        rid = {n.id: r for r, n in self.N.items()}
        if len(rid) != len(self.N):
            raise ResolveError("input stage manifest repeats a stage id")
        self.ids = set(rid)
        for o in stages["die_outputs"]:
            self.N[rid[o["stage"]]].parts.append(o["dst_part"])
        self.site_ok = None
        self.near_legal = {}
        self.serial = collections.Counter()
        self.B = 200.0
        self.eb = collections.defaultdict(list)
        for e in exports:
            self.eb[int(e[2][0] // self.B), int(e[2][1] // self.B)].append(e)

    def exports_near(self, xy, more=0):
        """exports of the smallest box around xy that holds any (more: that many 200 um rings farther out as well)"""
        i, j = int(xy[0] // self.B), int(xy[1] // self.B)
        for r in range(2, 200, 2):
            got = [e for a in range(i - r, i + r + 1) for b in range(j - r, j + r + 1) for e in self.eb.get((a, b), ())]
            if got:
                if more:
                    r += more
                    got = [e for a in range(i - r, i + r + 1) for b in range(j - r, j + r + 1) for e in self.eb.get((a, b), ())]
                return got
        raise ResolveError("no raw reset export")

    def nearest_export(self, xy):
        return min(self.exports_near(xy), key=lambda e: (md(e[2], xy), e[0], e[1]))

    def new_node(self, parent_region, tag, pos):
        """a new die stage under `parent_region`.  Its serial is the next one that is free against EVERY stage of the
        tree: the input manifest may be an earlier solve's output and then already holds <id>_y1 / <id>_f1 names
        (HEAD kit1dry 12-22: the first relay under b64 collided with the b64_y1 of the 12-08 manifest)."""
        base = self.N[parent_region]
        while True:
            self.serial[base.id] += 1
            nid = f"{base.id}_{tag}{self.serial[base.id]}"
            reg = f"{base.region}@{tag}{self.serial[base.id]}_{base.id}"
            if reg not in self.N and nid not in self.ids:
                break
        n = Node(nid, reg, parent_region, pos)
        self.N[reg] = n
        self.ids.add(nid)
        return n

    def reach_at(self, p):
        """reach of the START edges that end at die point p: the lowest reach of the regions holding p, else the tree's"""
        return min([self.reach] + [r for x0, y0, x1, y1, r in self.reach_regions if x0 <= p[0] <= x1 and y0 <= p[1] <= y1])

    def reach_between(self, a, b):
        """reach of the edge a -> b: the minimum over its two ends (the one helper every reach test uses)"""
        return min(self.reach_at(a), self.reach_at(b))

    def split_output(self, region, part):
        """give `part` its own final stage under `region`"""
        u = self.N[region]
        n = self.new_node(region, "f", u.pos)
        u.parts.remove(part)
        u.kids.append(n.region)
        n.parts = [part]
        pin = self.pins[part]
        d = md(u.pos, pin)
        f = max(0.0, 1.0 - 0.9 * self.reach_between(u.pos, pin) / d) if d else 0.0
        n.pos = (u.pos[0] + f * (pin[0] - u.pos[0]), u.pos[1] + f * (pin[1] - u.pos[1]))

    def order(self):
        root = [r for r, n in self.N.items() if n.parent is None]
        if len(root) != 1:
            raise ResolveError("START tree needs one root")
        out = list(root)
        for x in out:
            out.extend(sorted(self.N[x].kids))
        if len(out) != len(self.N):
            raise ResolveError("START tree is not spanning")
        return out

    def neighbours(self, n, reset=True):
        """[(point, budget um, weight class)] centre-to-point budgets"""
        out = []
        lim = lambda p: self.reach_between(n.pos, p) - 0.6
        if n.parent is not None:
            p = self.N[n.parent]
            out.append((p.pos, lim(p.pos) - half(n) - half(p)))
        for k in n.kids:
            c = self.N[k]
            out.append((c.pos, lim(c.pos) - half(n) - half(c)))
        for q in n.parts:
            out.append((self.pins[q], lim(self.pins[q]) - half(n)))
        if reset:
            e = self.nearest_export(n.pos)
            out.append((e[2], lim(e[2]) - half(n)))
        return out

    @staticmethod
    def centre1(pos, nb, slack):
        ul = vl = -1e18
        uh = vh = 1e18
        for (x, y), b in nb:
            b -= slack
            u, v = x + y, x - y
            ul, uh, vl, vh = max(ul, u - b), min(uh, u + b), max(vl, v - b), min(vh, v + b)
        u, v = pos[0] + pos[1], pos[0] - pos[1]
        ok = ul <= uh and vl <= vh
        u = min(max(u, ul), uh) if ul <= uh else (ul + uh) / 2
        v = min(max(v, vl), vh) if vl <= vh else (vl + vh) / 2
        return ((u + v) / 2, (u - v) / 2), ok

    def snap(self, p, nb, slack):
        """a legal stage site near p (self.site_ok): the nearest one if it is inside every budget, else the first ring
        point that is, else the nearest"""
        ok = self.site_ok
        if ok is None or ok(p):
            return p
        k = (round(p[0] / 4), round(p[1] / 4))
        if k not in self.near_legal:
            self.near_legal[k] = next((q for q in spiral((k[0] * 4, k[1] * 4), 420.0) if ok(q)), None)
        q = self.near_legal[k]
        if q is None or all(md(q, a) <= b - slack for a, b in nb):
            return q or p
        for r in range(8, 300, 12):
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (.5, .5), (-.5, .5), (.5, -.5), (-.5, -.5)):
                c = (p[0] + r * dx, p[1] + r * dy)
                if all(md(c, a) <= b - slack for a, b in nb) and ok(c):
                    return c
        return q

    def sweep(self, rounds=80, slack=14.0):
        order = self.order()
        for it in range(rounds):
            moved = 0.0
            for x in (order if it % 2 == 0 else order[::-1]):
                n = self.N[x]
                if n.root:
                    continue
                nb = self.neighbours(n, True)
                p, ok = self.centre1(n.pos, nb, slack)
                if not ok:                      # reset is the soft constraint (it can take a reset relay)
                    nb = self.neighbours(n, False)
                    p, ok = self.centre1(n.pos, nb, slack)
                p = self.snap(p, nb, slack)
                moved = max(moved, md(p, n.pos))
                n.pos = p
            if moved < 0.05:
                break
        return it + 1

    def over(self, slack=0.0):
        """START edges whose centre distance exceeds the budget: [(parent region, child region | None, part | None, d, budget)]"""
        out = []
        lim = lambda a, b: self.reach_between(a, b) - 0.6 - slack
        for x in self.order():
            n = self.N[x]
            for k in n.kids:
                c = self.N[k]
                d, b = md(n.pos, c.pos), lim(n.pos, c.pos) - half(n) - half(c)
                if d > b + 1e-6:
                    out.append((x, k, None, d, b))
            for q in n.parts:
                d, b = md(n.pos, self.pins[q]), lim(n.pos, self.pins[q]) - half(n)
                if d > b + 1e-6:
                    out.append((x, None, q, d, b))
        return out

    def relay(self, parent, child, part, k):
        """k die relay stages (origin stages) on the edge parent -> child stage / part pin"""
        a = self.N[parent].pos
        b = self.N[child].pos if child else self.pins[part]
        prev = parent
        for i in range(1, k + 1):
            f = i / (k + 1)
            pos = (a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1]))
            n = self.new_node(prev, "y", pos)
            p = self.N[prev]
            if i == 1:
                if child:
                    p.kids.remove(child)
                else:
                    p.parts.remove(part)
            p.kids.append(n.region)
            prev = n.region
        last = self.N[prev]
        if child:
            last.kids.append(child)
            self.N[child].parent = prev
        else:
            last.parts.append(part)

    def solve_geometry(self, slack=14.0, log=None):
        for rnd in range(12):
            its = self.sweep(slack=slack)
            ov = self.over(slack=slack * 0.5)
            if log is not None:
                log.append(dict(round=rnd, sweeps=its, over=len(ov), stages=len(self.N)))
            if not ov:
                return
            # relay the longest-excess edge per parent subtree first; short excesses may vanish on the next sweep
            ov.sort(key=lambda e: e[4] - e[3])
            take = ov if rnd >= 6 else [e for e in ov if e[3] - e[4] > (60 if rnd < 3 else 10)] or ov
            for p, c, q, d, b in take:
                self.relay(p, c, q, max(1, math.ceil(d / (b - 12)) - 1))
        ov = self.over()
        if ov:
            raise ResolveError(f"{len(ov)} START edges still over reach: {[(e[2], round(e[3])) for e in ov[:5]]}")


class ClockLeaves:
    """leaf nodes of a built die clock tree (kit clock/tree.json: nodes that drive taps and no node).  A START stage or a
    reset relay gets its clock as a late leaf of that tree (die_trial --extra-taps, die_owned.attach_late: at most
    reach - 15 um from a leaf node), so a site farther than limit_um from every leaf is not a site (S81 kit 2, 12-22:
    the kit failed after 50 min on a stage 472 um from the nearest leaf)."""
    B = 200.0

    def __init__(self, tree, limit_um):
        fed = {int(t["node"]) for t in tree["taps"]}
        self.limit = float(limit_um)
        self.grid = collections.defaultdict(list)
        self.count = 0
        for k, n in tree["nodes"].items():
            if int(k) in fed and not n.get("kids"):
                self.grid[int(n["x"] // self.B), int(n["y"] // self.B)].append((n["x"], n["y"]))
                self.count += 1
        if not self.count:
            raise ResolveError("--clock-leaves: the tree has no leaf node")

    def dist(self, xy):
        """Manhattan distance to the nearest leaf node; inf beyond the limit"""
        i, j, r = int(xy[0] // self.B), int(xy[1] // self.B), int(self.limit // self.B) + 1
        d = min((abs(x - xy[0]) + abs(y - xy[1]) for a in range(i - r, i + r + 1) for b in range(j - r, j + r + 1)
                 for x, y in self.grid.get((a, b), ())), default=float("inf"))
        return d if d <= self.limit + 2 * self.B else float("inf")

    def near(self, xy):
        return self.dist(xy) <= self.limit

    def far(self, doc):
        """[(tap id, distance)] of every stage / reset relay clock pin of a manifest beyond the limit"""
        rows = [(s["id"], s["clock_pin_xy_um"]) for s in doc["stages"]]
        rows += [(r["id"], r["rect_um"][:2]) for s in doc["stages"] for r in s.get("reset_relays", ())]
        return sorted((i, round(self.dist(xy), 1)) for i, xy in rows if not self.near(xy))


class BayDir(dict):
    """bay maps of a directory (DIR/<type>.json.gz, ot_clock_bay_map/1), read when a type is first asked for.  A die with
    many block types (qwen_compute: 126 maps, about 0.8 GB each in memory) need not name them one by one, and with
    keep > 0 at most that many stay loaded (the one read longest ago is dropped and read again when asked for).  A
    type without a file has no map, exactly as a type left out of --bays.  Occupancy lives in the Placer, not here."""

    def __init__(self, directory, keep=0, load=None):
        super().__init__()
        self.dir, self.keep, self.load, self.absent, self.reads, self.seen = Path(directory), int(keep), load, set(), 0, set()

    def get(self, ty, default=None):
        if ty is None or ty in self.absent:
            return default
        if ty in self:
            return self[ty]
        f = self.dir / f"{ty}.json.gz"
        if not f.is_file():
            self.absent.add(ty)
            return default
        if self.keep > 0:
            while len(self) >= self.keep:
                del self[next(iter(self))]
        if self.load is None:
            import clock_free_bays as CFB
            self.load = lambda path: CFB.BayMap(CFB.load_json(path), path)
        self[ty] = self.load(str(f))
        self.seen.add(ty)
        self.reads += 1
        return self[ty]


class BayColumns:
    """the kit's halo-clear column test, for the placer: bay (x, y) of a mapped type is a legal START cell site only when
    clock_bay_openings.Columns (the function the kit opens bays with, landing halo ON, columns per the map's criterion) finds
    a column there.  Built from the type's block-metal map DIR/<type>.bm.json.gz; a type without one is not checked (the kit
    does not open it either).  Read when a type is first asked for."""

    def __init__(self, directory):
        self.dir, self.cols, self.absent, self.seen = Path(directory), {}, set(), set()

    def get(self, ty, bay_map):
        if ty is None or ty in self.absent:
            return None
        if ty not in self.cols:
            import block_metal as BM
            import clock_bay_openings as BO
            f = BM.find_map(str(self.dir), ty)
            if f is None:
                self.absent.add(ty)
                return None
            d = BM.load_map(f)
            want, have = d["odb_sha256"], (bay_map.d.get("source") or {}).get("sha256")
            if want != have:                 # as the kit does (die_trial bay_openings_apply): one database behind both maps
                raise ResolveError(f"--bay-columns: {ty}: the bay map ({str(have)[:12]}) and the block-metal map ({want[:12]}) describe different databases")
            BO.set_halo(True)       # Columns reads the module-level halo table when it is CALLED, not only when built: it stays on
            self.cols[ty] = BO.Columns(bay_map, {L: BM.layer_rects(d, L) for L in BM.map_layers(d)}, n=bay_map.d["criterion"]["columns"])
            self.seen.add(ty)
        return self.cols[ty]


class Site(tuple):
    """(bbox rect, [flop rects], bay type | None) of Placer.place, plus .clock: the extra clock-cell bay of a stage of >= BUF_MIN_FLOPS
    flops on a bay map (real cell model), else None"""
    clock = None


class Placer:
    """legal sites: die points accepted by `legal` (die_trial SiteMap); flop bays for types with a bay map"""

    def __init__(self, parts_rects, legal=None, bays=None, to_type=None, to_die=None, columns=None):
        self.legal, self.bays, self.to_type, self.to_die = legal, ({} if bays is None else bays), to_type, to_die
        self.columns = columns
        self.rects = collections.defaultdict(list)
        for name, ty, r in parts_rects:
            for i in range(int(r[0] // 500), int(r[2] // 500) + 1):
                for j in range(int(r[1] // 500), int(r[3] // 500) + 1):
                    self.rects[i, j].append((name, ty, r))
        self.taken = collections.defaultdict(list)
        self._ok = {}

    def site_ok(self, xy, n=4):
        """geometry only (no occupancy): a stage of n flops can sit at xy (die sites legal; a bay nearby in a mapped type)"""
        k = (round(xy[0] / 0.54), round(xy[1] / 0.27))
        v = self._ok.get(k)
        if v is None:
            name, ty = self.part_at(*xy)
            m = self.bays.get(ty)
            w = G.row_width_um(min(n, ROW_FLOPS), n) / 2
            v = (self.legal is None or all(self.legal((xy[0] + dx, xy[1] + dy)) for dx in (-w, w) for dy in (-ROW, ROW)))
            if v and m is not None:
                tx, ty_ = self.to_type(name, xy)
                col = self.columns.get(ty, m) if self.columns is not None else None
                v = m.nearest(round(tx * 1000), round(ty_ * 1000), max_um=12, **({"accept": lambda x, y: bool(col(x, y))} if col is not None else {})) is not None
            self._ok[k] = v
        return v

    def why_not(self, xy, n):
        """why place(xy, n) fails (no reach test): 'occupied' (another stage), 'part edge' (the row straddles two parts / none),
        'die site illegal' (SiteMap: core, strap, reservation, outside), 'bay' (no free halo-clear bay within 60 um); None = it places"""
        name, ty = self.part_at(*xy)
        m = self.bays.get(ty)
        if m is not None:
            return None if self.place(xy, n) is not None else "bay"
        w, h = G.row_width_um(min(n, ROW_FLOPS), n), ((n - 1) // ROW_FLOPS + 1) * ROW
        x0 = round(math.floor((xy[0] - w / 2) / 0.054) * 0.054, 4)
        y0 = round(math.floor((xy[1] - h / 2) / ROW) * ROW, 4)
        r = [x0, y0, round(x0 + w, 4), round(y0 + h, 4)]
        if self.hit(r):
            return "occupied"
        if self.straddles(r):
            return "part edge"
        if self.legal and not all(self.legal(p) for p in ((r[0], r[1]), (r[2], r[3]), (r[0], r[3]), (r[2], r[1]))):
            return "die site illegal"
        return None

    def straddles(self, r):
        """the box r overlaps a part edge: its four corners and centre are not all in the same part (or all in none)"""
        pts = ((r[0], r[1]), (r[2], r[1]), (r[0], r[3]), (r[2], r[3]), ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2))
        return len({self.part_at(*p)[0] for p in pts}) > 1

    def part_at(self, x, y):
        for name, ty, r in self.rects.get((int(x // 500), int(y // 500)), ()):
            if r[0] <= x < r[2] and r[1] <= y < r[3]:
                return name, ty
        return None, None

    def hit(self, r):
        for i in range(int(r[0] // 20), int(r[2] // 20) + 1):
            for j in range(int(r[1] // 20), int(r[3] // 20) + 1):
                for q in self.taken.get((i, j), ()):
                    if r[0] < q[2] - 1e-6 and q[0] < r[2] - 1e-6 and r[1] < q[3] - 1e-6 and q[1] < r[3] - 1e-6:
                        return True
        return False

    def take(self, r):
        for i in range(int(r[0] // 20), int(r[2] // 20) + 1):
            for j in range(int(r[1] // 20), int(r[3] // 20) + 1):
                self.taken[i, j].append(r)

    def place(self, xy, n, allow_rect=None):
        """-> (bbox rect, [flop rects], type with bay map | None) of n flops near xy, or None.
        allow_rect (SITE_REACH_GUARD): a candidate bbox it refuses is skipped inside the bay search"""
        name, ty = self.part_at(*xy)
        m = self.bays.get(ty)
        if m is None:
            w, h = G.row_width_um(min(n, ROW_FLOPS), n), ((n - 1) // ROW_FLOPS + 1) * ROW
            x0 = round(math.floor((xy[0] - w / 2) / 0.054) * 0.054, 4)
            y0 = round(math.floor((xy[1] - h / 2) / ROW) * ROW, 4)
            r = [x0, y0, round(x0 + w, 4), round(y0 + h, 4)]
            if self.hit(r) or self.straddles(r) or (allow_rect is not None and not allow_rect(r)):
                return None
            if self.legal and not all(self.legal(p) for p in ((r[0], r[1]), (r[2], r[3]), (r[0], r[3]), (r[2], r[1]))):
                return None
            fw, f0 = G.flop_pitch_um(), G.row_start_um()
            flops = [[round(r[0] + f0 + (i % ROW_FLOPS) * fw, 4), round(r[1] + (i // ROW_FLOPS) * ROW, 4),
                      round(r[0] + f0 + (i % ROW_FLOPS + 1) * fw, 4), round(r[1] + (i // ROW_FLOPS + 1) * ROW, 4)]
                     for i in range(n)]
            return r, flops, None
        if G.model() != "legacy" and m.body[0] / 1000 < G.flop_pitch_um() - 1e-9:
            raise ResolveError(f"bay map of {ty}: body {m.body[0]} nm is narrower than the real START flop pitch {G.flop_pitch_um() * 1000:.0f} nm "
                               f"(flop {G.DFF_SITES * G.SITE_UM * 1000:.0f} nm + NOR2 {G.NOR_SITES * G.SITE_UM * 1000:.0f} nm); use --cell-model legacy or wider bays")
        tx, ty_ = self.to_type(name, xy)
        got, used = [], []
        bw, bh = m.body[0], m.body[1]
        accept = self._accept_fn(name, ty, m, got, used, allow_rect)
        centres = []
        for _ in range(n):
            p = m.nearest(round(tx * 1000) - bw // 2, round(ty_ * 1000) - bh // 2, accept=accept, max_um=60)
            if p is None:
                return None
            got.append(used[-1])
            centres.append(p)
        r = [min(g[0] for g in got), min(g[1] for g in got), max(g[2] for g in got), max(g[3] for g in got)]
        site = Site((r, got, ty))
        if G.model() != "legacy" and n >= G.BUF_MIN_FLOPS:     # real cells: clock buffer + inverters need one more free bay of this stage
            # the clock bay is searched around the chosen flop bays (type frame), not around the target: the flops of a stage may lie
            # up to 60 um from the target, and the buffer must be near them
            cx = round(sum(p[0] for p in centres) / len(centres))
            cy = round(sum(p[1] for p in centres) / len(centres))
            p = m.nearest(cx, cy, accept=accept, max_um=60)
            if p is None:
                return None
            site.clock = used[-1]
        return site

    def _accept_fn(self, name, ty, m, got, used, allow_rect):
        """the bay test of place(): halo-clear via column, free of other stages and of `got`, inside one part, reach guard, die legality"""
        bw, bh = m.body[0], m.body[1]
        col = self.columns.get(ty, m) if self.columns is not None else None

        def accept(x, y):
            if col is not None and not col(x, y):          # no halo-clear via column at this bay: the kit cannot open it
                return False
            a = self.to_die(name, (x / 1000, y / 1000))
            b = self.to_die(name, ((x + bw) / 1000, (y + bh) / 1000))
            r = [round(min(a[0], b[0]), 4), round(min(a[1], b[1]), 4), round(max(a[0], b[0]), 4), round(max(a[1], b[1]), 4)]
            if self.hit(r) or self.hit_local(r, got) or self.straddles(r):
                return False
            # Every corner distance is monotone as the stage bounding box grows: reject an out-of-reach physical
            # site inside the bay search rather than letting it hide the next reachable site near the same target.
            if allow_rect is not None and not allow_rect(r):
                return False
            if self.legal and not (self.legal((r[0], r[1])) and self.legal((r[2], r[3]))):
                return False
            used.append(r)
            return True
        return accept

    def clock_bay(self, xy, allow_rect=None, max_um=60):
        """-> rect of one more free bay near xy (a stage's clock buffer and inverters), or None; the caller takes it"""
        name, ty = self.part_at(*xy)
        m = self.bays.get(ty)
        if m is None:
            return None
        tx, ty_ = self.to_type(name, xy)
        used = []
        p = m.nearest(round(tx * 1000) - m.body[0] // 2, round(ty_ * 1000) - m.body[1] // 2,
                      accept=self._accept_fn(name, ty, m, [], used, allow_rect), max_um=max_um)
        return None if p is None else used[-1]

    @staticmethod
    def hit_local(r, rs):
        return any(r[0] < q[2] - 1e-6 and q[0] < r[2] - 1e-6 and r[1] < q[3] - 1e-6 and q[1] < r[3] - 1e-6 for q in rs)


class Cycles:
    """origins from arrivals; die edges choose the sample edge, part edges keep theirs"""

    def __init__(self, corners, part_fall, part_xy):
        self.corners, self.part_fall, self.part_xy = corners, part_fall, part_xy
        self.main = "TT" if "TT" in corners else sorted(corners)[0]

    def arr(self, xy, tap=None):
        """{corner: (rise, fall)} of the stage clocked at xy: its own built tap when the proof measured it, else the
        nearest built tap of the site"""
        return {c: (a.port[tap] if tap in a.port else a.near(xy))[2:4] for c, a in self.corners.items()}

    def edge(self, parent_xy, child, fall, ptap=None):
        """child: {corner: (rise, fall)} -> {corner: (J, dist)}"""
        pa = self.arr(parent_xy, ptap)
        off = T_PS / 2 if fall else 0.0
        out = {}
        for c in self.corners:
            d = child[c][1 if fall else 0] - pa[c][0]
            out[c] = (J(d, off), bdist(d, off), d)
        return out

    def die_edge(self, parent_xy, xy, ptap=None, tap=None):
        ch = self.arr(xy, tap)
        best = None
        for fall in (True, False):
            e = self.edge(parent_xy, ch, fall, ptap)
            same = len({v[0] for v in e.values()}) == 1
            key = (same, min(v[1] for v in e.values()))
            if best is None or key > best[0]:
                best = (key, fall, e)
        return best[1], best[2]

    def part_edge(self, parent_xy, part, neg=False, ptap=None):
        """parent -> part with the part's bound sample edge; neg: the final die stage launches this output from a
        falling-edge flop (die-owned, same count, half a period later)"""
        ch = {c: a.of_part(part, self.part_xy[part])[2:4] for c, a in self.corners.items()}
        pa = self.arr(parent_xy, ptap)
        off = T_PS / 2 if self.part_fall[part] else 0.0
        out = {}
        for c in self.corners:
            d = ch[c][1 if self.part_fall[part] else 0] - pa[c][0]
            if neg:
                d -= pa[c][1] - pa[c][0] + T_PS / 2
            out[c] = (J(d, off), bdist(d, off), d)
        return out

    def launch(self, parent_xy, part, ptap=None):
        """-> (neg, edge): the launch edge farther from the part's sampling edge on all corners (rise on a tie)"""
        best = None
        for neg in (False, True):
            e = self.part_edge(parent_xy, part, neg, ptap)
            key = (len({v[0] for v in e.values()}) == 1, min(v[1] for v in e.values()))
            if best is None or key > best[0]:
                best = (key, neg, e)
        return best[1], best[2]


def equalise(tree, cyc, A):
    """-> (D, n0, need) ; sets fall per die stage.  need[v] = D - (n0_v - A_v) >= 0."""
    order = tree.order()
    n0 = {}
    base = {order[0]: 0}
    edges = {}
    for x in order:
        u = tree.N[x]
        for k in u.kids:
            c = tree.N[k]
            fall, e = cyc.die_edge(u.pos, c.pos, tap_of(u), tap_of(c))
            c.fall = fall
            edges[k] = e
            base[k] = base[x] + 2 + e[cyc.main][0]
        u.neg = set()
        for q in u.parts:
            neg, e = cyc.launch(u.pos, q, tap_of(u))
            if neg:
                u.neg.add(q)
            edges[q] = e
            n0[q] = base[x] + 2 + e[cyc.main][0]
    if isinstance(A, RingOrigins):
        A.rebase(n0)
    D = max(n0[q] - A[q] for q in n0)
    need = {q: D - (n0[q] - A[q]) for q in n0}
    return D, n0, need, edges


def push_pads(tree, need):
    """PAD of die stages, as high as possible; returns outputs that cannot be padded alone [(stage, part)]"""
    order = tree.order()
    m = {}
    for x in order[::-1]:
        u = tree.N[x]
        v = [m[k] for k in u.kids] + [need[q] for q in u.parts]
        if not v:
            raise ResolveError(f"stage {u.id} feeds nothing")
        m[x] = min(v)
    bad = []
    root = order[0]
    off = {root: 0}                     # the root counter has no PAD: its children carry their whole m
    for x in order:
        u = tree.N[x]
        if x != root:
            u.pad = m[x] - off[u.parent]
        off[x] = 0 if x == root else m[x]
        for q in u.parts:
            if need[q] != off[x]:
                bad.append((x, q))
    return bad


def flops_of(n, settle=None):
    settle = SETTLE if settle is None else settle        # run() may set the bind's own root SETTLE (--root-settle)
    return (int(settle).bit_length() + 1 if n.root else 3 + n.pad + int(n.fall)) + len(n.neg)


def solve(tree, placer_factory, cyc, A, log):
    """iterate geometry -> cycles -> splits -> pads -> legal placement until stable"""
    for outer in range(10):
        glog = []
        tree.solve_geometry(log=glog)
        for _ in range(20):
            D, n0, need, edges = equalise(tree, cyc, A)
            bad = push_pads(tree, need)
            if not bad:
                break
            for x, q in bad:
                tree.split_output(x, q)
            tree.solve_geometry(log=glog)
        else:
            raise ResolveError("output splitting did not converge")
        for n in tree.N.values():
            n.flops = flops_of(n)
        log.append(dict(outer=outer, D=D, stages=len(tree.N), flops=sum(n.flops for n in tree.N.values()), geometry=glog))
        if not tree.over():
            break
    else:
        raise ResolveError("geometry / PAD iteration did not converge")
    return legalise(tree, placer_factory, cyc, A, log)


def spiral(p, r_max=90.0):
    yield p
    r = 0.54
    while r <= r_max:
        k = max(8, int(r / 1.5))
        for i in range(k):
            a = 2 * math.pi * i / k
            c, s = math.cos(a), math.sin(a)
            q = abs(c) + abs(s)
            yield (p[0] + r * c / q, p[1] + r * s / q)
        r += 0.54 if r < 6 else (1.62 if r < 30 else 4.0)


# Opt-in physical-site guards (default off, set by --site-reach-guard / --site-relays; HEAD grown-north START solve 12-09,
# reconstructed from the two overlays that solve ran with, start_tree_resolve_fit.py and start_tree_resolve_flops.py).
SITE_REACH_GUARD = False
SITE_RELAYS = False
# Opt-in (default off, --site-region-search; HEAD kit1dry 12-22).  The spiral around a stage's wanted point ends at 90 um
# and the bay search at 60 um more.  Inside a macro block the next free row can be farther than that while it is still
# within the reach of every neighbour (hd_tile: 6 of 10 unplaced stages had 81..481 such sites, the nearest 147..522 um
# away).  With the flag a stage the spiral could not seat is tried on every lattice point of its reach region, nearest
# first.  No check is loosened: a site is taken only through the same place() / hop / occupancy tests as before.
SITE_REGION_SEARCH = False
REGION_STEP = 13.5       # lattice pitch in (x+y, x-y); every die point is within 13.5 um (Manhattan) of a lattice point


def region_points(pos, fixed, reach, step=REGION_STEP):
    """lattice points of the box that holds every point within `reach` (centre distance) of every fixed neighbour,
    grown by one pitch (the lattice point next to a site of the region may lie just outside it; place() searches
    bays 60 um around the point it is given), nearest to `pos` first.  A superset of the legal region: the caller's
    own reach test decides.  Not grown further: a bay search around a point whose whole neighbourhood is out of
    reach visits every bay of it for nothing (measured on HEAD: minutes per stage)."""
    grow = step
    ul = vl = -math.inf
    uh = vh = math.inf
    for f in fixed:
        c = centre(f)
        u, v = c[0] + c[1], c[0] - c[1]
        ul, uh, vl, vh = max(ul, u - reach), min(uh, u + reach), max(vl, v - reach), min(vh, v + reach)
    if not fixed or ul > uh or vl > vh:
        return []
    ul, uh, vl, vh = ul - grow, uh + grow, vl - grow, vh + grow
    out = []
    for i in range(int((uh - ul) // step) + 1):
        for j in range(int((vh - vl) // step) + 1):
            u, v = ul + i * step, vl + j * step
            out.append(((u + v) / 2, (u - v) / 2))
    out.sort(key=lambda q: (md(q, pos), q))
    return out


def unplaced_detail(tree, placer, n, fixed):
    """a stage that found no site: where it wanted to sit, the part there, how the sites of the 90 um spiral around it fail (reach to a
    fixed neighbour / why no legal row), and the nearest site that places at all with the most it exceeds the reach of its edges"""
    why, near = collections.Counter(), None
    for xy in spiral(n.pos):
        w = placer.why_not(xy, n.flops)
        if w is not None:
            why[w] += 1
            continue
        got = placer.place(xy, n.flops)
        if got is None:
            why["no row"] += 1
            continue
        r = got[0]
        over = max([hop(r, f) - tree.reach_between(centre(r), centre(f)) for f in fixed] or [0.0])
        if any(md(xy, centre(f)) > tree.reach_between(xy, centre(f)) for f in fixed):
            why["reach"] += 1
        if near is None or over < near["exceeds_reach_um"]:
            near = dict(site_um=[round(v, 2) for v in centre(r)], exceeds_reach_um=round(over, 2), moved_um=round(md(n.pos, centre(r)), 1))
    return dict(id=n.id, flops=n.flops, want_um=[round(v, 1) for v in n.pos], part=placer.part_at(*n.pos)[0], reach_um=round(tree.reach_at(n.pos), 1),
                spiral_sites=dict(why), neighbours=[dict(centre_um=[round(v, 1) for v in centre(f)], dist_um=round(md(n.pos, centre(f))),
                                                        reach_um=round(tree.reach_between(n.pos, centre(f)), 1)) for f in fixed],
                nearest_placeable=near)


UNPLACED_DETAIL_OUT = None      # run(): path of unplaced_detail.json, written when legalise gives up


def legalise(tree, placer_factory, cyc, A, log, frozen=None):
    """frozen (--keep-sites with --free-part): regions whose rect and flop sites are kept as they are.  They hold their
    sites in the placer and are fixed neighbours at their real rectangle; a frozen stage that needs more flops than its
    sites hold is thawed and seated like the others (logged)."""
    frozen = set(frozen or ())
    thawed = []
    for attempt in range(8):
        placer = placer_factory()
        failed, region_seated, details = [], [], []
        for x in tree.order():
            n = tree.N[x]
            if x in frozen:
                for f in n.sites["flops"] + ([n.sites["clock_bay"]] if n.sites.get("clock_bay") else []):
                    placer.take(f)
            else:
                n.rect = None
        for x in tree.order():
            n = tree.N[x]
            if x in frozen:
                continue
            fixed = []
            if n.parent is not None:
                fixed.append(tree.N[n.parent].rect)
            for k in n.kids:
                c = tree.N[k]
                if k in frozen:
                    fixed.append(list(c.rect))
                    continue
                w, h = c.size()
                fixed.append([c.pos[0] - w / 2, c.pos[1] - h / 2, c.pos[0] + w / 2, c.pos[1] + h / 2])
            fixed += [list(tree.pins[q]) * 2 for q in n.parts]
            def within_reach(rect):
                return all(hop(rect, f) <= tree.reach_between(centre(rect), centre(f)) - 1e-6 for f in fixed)

            allow = within_reach if SITE_REACH_GUARD else None
            best = None

            def seat(points, centre_test):
                """the first clean site of `points` (else the first one): the reach, legality and occupancy tests"""
                nonlocal best
                for xy in points:
                    if centre_test and any(md(xy, centre(r)) > tree.reach_between(xy, centre(r)) for r in fixed):
                        continue
                    got = placer.place(xy, n.flops, allow_rect=allow)
                    if got is None:
                        continue
                    r = got[0]
                    if any(hop(r, f) > tree.reach_between(centre(r), centre(f)) - 1e-6 for f in fixed):
                        continue
                    dirty = 0
                    if n.parts:
                        for q in n.parts:
                            e = cyc.launch(centre(r), q, tap_of(n))[1]
                            if len({v[0] for v in e.values()}) != 1 or min(v[1] for v in e.values()) < CLEAN_PS:
                                dirty = 1
                    if best is None or dirty < best[0]:
                        best = (dirty, got)
                    if not best[0]:
                        break
            seat(spiral(n.pos), True)
            if best is None and SITE_REGION_SEARCH:
                # the lattice point may lie outside the region while the bay found from it lies inside: no centre test
                seat(region_points(n.pos, fixed, min([tree.reach] + [tree.reach_between(n.pos, centre(f)) for f in fixed])), False)
                if best is not None:
                    region_seated.append(x)
            if best is None:
                failed.append(x)
                if len(failed) <= 25:
                    details.append(unplaced_detail(tree, placer, n, fixed))
                import os
                if os.environ.get("OT_START_DEBUG") and len(failed) <= 25:
                    c = collections.Counter()
                    for xy in spiral(n.pos):
                        if any(md(xy, centre(r)) > tree.reach_between(xy, centre(r)) for r in fixed):
                            c["reach"] += 1
                            continue
                        got = placer.place(xy, n.flops, allow_rect=allow)
                        c["noplace" if got is None else "hop"] += 1
                    print("UNPLACED", n.id, n.flops, [round(v) for v in n.pos], placer.part_at(*n.pos), dict(c),
                          [(round(md(n.pos, centre(r))), round(r[2] - r[0])) for r in fixed], flush=True)
                n.rect = [n.pos[0], n.pos[1], n.pos[0], n.pos[1]]
                continue
            r, flops, bay = best[1]
            clock = getattr(best[1], "clock", None)
            n.rect, n.sites = [round(v, 4) for v in r], dict(flops=flops, bay_type=bay, clock_bay=clock)
            for f in flops + ([clock] if clock else []):
                placer.take(f)
            n.pos = centre(n.rect)
        # cycles on the final sites (arrivals follow the sites); new splits / over-reach -> another geometry pass
        D, n0, need, edges = equalise(tree, cyc, A)
        bad = push_pads(tree, need)
        grew = [x for x, n in tree.N.items() if flops_of(n) > (len(n.sites["flops"]) if x in frozen else n.flops)]
        shrunk = [x for x, n in tree.N.items() if flops_of(n) < n.flops]
        log.append(dict(legalise=attempt, D=D, unplaced=len(failed), split=len(bad), grew=len(grew), shrunk=len(shrunk),
                        stages=len(tree.N)))
        thaw = sorted(x for x in grew if x in frozen)
        if thaw:                                    # its kept sites are too few for the new arrivals: seat it again
            frozen -= set(thaw)
            thawed += [tree.N[x].id for x in thaw]
            log[-1]["thawed_ids"] = [tree.N[x].id for x in thaw]
        if frozen or thawed:
            log[-1]["frozen"] = len(frozen)
        if failed:
            log[-1]["unplaced_ids"] = [tree.N[x].id for x in failed[:25]]
            log[-1]["unplaced_detail"] = details
        if region_seated:
            log[-1]["region_seated"] = len(region_seated)
        if not failed and not bad and not grew:
            for n in tree.N.values():           # PAD may drop after the final arrivals: free the surplus flops
                f = flops_of(n)
                if f < n.flops:
                    n.sites["flops"] = n.sites["flops"][:f]
                    fl = n.sites["flops"]
                    n.rect = [min(g[0] for g in fl), min(g[1] for g in fl), max(g[2] for g in fl), max(g[3] for g in fl)]
                    n.pos = centre(n.rect)
                    n.flops = f
            D2, n0, need2, edges = equalise(tree, cyc, A)
            if D2 == D and need2 == need and all(flops_of(n) == n.flops for n in tree.N.values()):
                return D, n0, edges
        for x, q in bad:
            tree.split_output(x, q)
        for n in tree.N.values():
            n.flops = max(flops_of(n), n.flops if attempt < 3 else flops_of(n))
        if SITE_RELAYS and failed and attempt:
            # The center-distance model misses the narrow intersection of the physical bank maps and the corner-distance
            # constraints.  Uncouple a persistent failed stage from its farthest neighbour with the relay construction
            # already used for over-reach edges.
            cuts = set()
            for x in failed:
                node = tree.N[x]
                legs = [(x, child, None, tree.N[child].pos) for child in node.kids]
                legs += [(x, None, part, tree.pins[part]) for part in node.parts]
                if node.parent is not None:
                    legs.append((node.parent, x, None, tree.N[node.parent].pos))
                p, c, q, _ = max(legs, key=lambda w: (md(node.pos, w[3]), w[0], w[1] or "", w[2] or ""))
                cuts.add((p, c, q))
            for p, c, q in sorted(cuts, key=lambda w: (w[0], w[1] or "", w[2] or "")):
                tree.relay(p, c, q, 1)
            log[-1]["site_relays"] = len(cuts)
        if failed or bad:
            for x in failed:
                n = tree.N[x]
                n.pos = (n.pos[0] + 7.0, n.pos[1] + 3.0)
            tree.solve_geometry()
            for x in frozen:                        # the geometry sweep moves model points only: a frozen stage stays on its site
                tree.N[x].pos = centre(tree.N[x].rect)
    if UNPLACED_DETAIL_OUT is not None and log[-1].get("unplaced_detail"):
        Path(UNPLACED_DETAIL_OUT).parent.mkdir(parents=True, exist_ok=True)
        Path(UNPLACED_DETAIL_OUT).write_text(json.dumps(dict(schema="ot_start_unplaced/1", log=log[-1]), indent=1))
    ids = log[-1].get("unplaced_ids")
    raise ResolveError(f"legal placement did not converge: {({k: v for k, v in log[-1].items() if k != 'unplaced_detail'})}"
                       + ("; position / blocker / nearest legal site per stage: unplaced_detail.json" if log[-1].get("unplaced_detail") else ""))


def partial(tree, stages, placer_factory, cyc, A, log, free_parts, part_rects, free_stages=()):
    """--keep-sites with --free-part: every stage keeps its site, except those that belong to the legs of the free
    parts: a stage with a START output to a free part, or sited inside a free part.  Those are seated again against
    the frozen rest (same site tests, region search and relays as a free solve).  -> (D, n0, edges, initially free ids)"""
    boxes = [r for name, _ty, r in part_rects if name in free_parts]
    free = []
    for s in stages["stages"]:
        n = tree.N[s["region"]]
        n.rect = list(s["rect_um"])
        n.sites = dict(flops=[list(f) for f in s["flop_rects_um"]], bay_type=s.get("bay_type"), clock_bay=s.get("clock_bay_um"))
        n.pos = centre(n.rect)
        n.flops = len(n.sites["flops"])
        if s["id"] in free_stages or set(n.parts) & set(free_parts) or any(b[0] <= n.pos[0] < b[2] and b[1] <= n.pos[1] < b[3] for b in boxes):
            free.append(s["region"])
    if not free:
        raise ResolveError(f"--free-part {sorted(free_parts)} --free-stage {sorted(free_stages)}: no stage feeds or sits in these parts")
    log.append(dict(partial=True, free_parts=sorted(free_parts), free=len(free), frozen=len(tree.N) - len(free)))
    D, n0, edges = legalise(tree, placer_factory, cyc, A, log, frozen=set(tree.N) - set(free))
    return D, n0, edges, [tree.N[x].id for x in free]


def site_changes(old, doc, free_ids):
    """stage by stage, the kept manifest against the new one: -> counts and ids, split by inside (initially free) and
    outside.  site_changed = the new flop sites are not the first sites of the old stage (a stage that only lost
    surplus flops keeps its site); cell_changed = PAD, edge or flop count differ on an unchanged site."""
    a = {s["id"]: s for s in old["stages"]}
    out = dict(stages_before=len(a), stages_after=len(doc["stages"]))
    rows = collections.defaultdict(list)
    for s in doc["stages"]:
        where = "inside" if s["id"] in free_ids else "outside"
        o = a.get(s["id"])
        if o is None:
            rows["new_stages"].append(s["id"])
            continue
        if s["flop_rects_um"] != o["flop_rects_um"][:len(s["flop_rects_um"])]:
            rows[f"site_changed_{where}"].append(s["id"])
        elif (s["pad"], s["edge_fall"], s["flops"]) != (o["pad"], o["edge_fall"], o["flops"]):
            rows[f"cell_changed_{where}"].append(s["id"])
        if s.get("parent") != o.get("parent"):
            rows[f"parent_changed_{where}"].append(s["id"])
    rows["removed_stages"] = sorted(set(a) - {s["id"] for s in doc["stages"]})
    for k in ("new_stages", "removed_stages", "site_changed_inside", "site_changed_outside", "cell_changed_inside",
              "cell_changed_outside", "parent_changed_inside", "parent_changed_outside"):
        out[k] = len(rows[k])
        out[k + "_ids"] = rows[k][:60]
    return out


def retime(tree, stages, cyc, A, log):
    """--keep-sites: stage set and sites frozen; only die EDGE_FALL / PAD / output launch edges follow the new
    arrivals.  Fails when that would need a new stage or more flops than a stage's sites hold."""
    for s in stages["stages"]:
        n = tree.N[s["region"]]
        n.rect = list(s["rect_um"])
        n.sites = dict(flops=[list(f) for f in s["flop_rects_um"]], bay_type=s.get("bay_type"), clock_bay=s.get("clock_bay_um"))
        n.pos = centre(n.rect)
    D, n0, need, edges = equalise(tree, cyc, A)
    bad = push_pads(tree, need)
    grew = [(n.id, len(n.sites["flops"]), flops_of(n)) for n in tree.N.values() if flops_of(n) > len(n.sites["flops"])]
    log.append(dict(retime=True, D=D, split=len(bad), grew=len(grew)))
    if bad or grew:
        raise ResolveError(f"keep-sites: the new arrivals need {len(bad)} new final stages and {len(grew)} stages with "
                           f"more flops ({grew[:5]}); run without --keep-sites and rebuild the stage taps")
    for n in tree.N.values():
        n.flops = flops_of(n)
        fl = n.sites["flops"] = n.sites["flops"][:n.flops]
        n.rect = [min(g[0] for g in fl), min(g[1] for g in fl), max(g[2] for g in fl), max(g[3] for g in fl)]
    return D, n0, edges


CLOCK_BAY_REACH_UM = 60.0


def clock_reach(a):
    """--clock-bay-reach (default 60 um): how far from a stage's flops its clock-cell bay may be"""
    v = getattr(a, "clock_bay_reach", None)
    return CLOCK_BAY_REACH_UM if v is None else float(v)


def seat_clock_bays(tree, placer_factory, log, max_um=CLOCK_BAY_REACH_UM):
    """--seat-clock-bays: every stage of >= BUF_MIN_FLOPS flops on a bay map gets one more free bay (clock buffer + inverters) near the
    centre of its flops; flop sites and every other stage's sites are kept and held first.  Fails when one has no bay within 60 um."""
    pl = placer_factory()
    for n in tree.N.values():
        for f in n.sites["flops"] + ([n.sites["clock_bay"]] if n.sites.get("clock_bay") else []):
            pl.take(f)
    missing, dist = [], []
    for x in tree.order():
        n = tree.N[x]
        if n.sites["bay_type"] is None or n.flops < G.BUF_MIN_FLOPS or n.sites.get("clock_bay"):
            continue
        c = pl.clock_bay(centre(n.rect), max_um=max_um)
        if c is None:
            missing.append(f"{n.id}({n.sites['bay_type']})")
            continue
        n.sites["clock_bay"] = c
        pl.take(c)
        dist.append(md(centre(n.rect), centre(c)))
    log.append(dict(clock_bays=len(dist), clock_bay_max_um=round(max(dist or [0]), 2), clock_bay_missing=len(missing)))
    if missing:
        raise ResolveError(f"--seat-clock-bays: no free halo-clear bay within {max_um:g} um for the clock cells of {len(missing)} stages: {missing[:8]}")


def reset_feed(tree, placer, reach=REACH):
    """nearest declared raw export per stage; reset relays (1 flop, +1 raw release each) beyond the reach.  When the
    relay chain from the nearest export finds no legal site (a hard core or macro field on the straight line), the next
    exports around the stage are tried, each with a wider site search (before: ResolveError on the first)."""
    rows = []
    for x in tree.order():
        n = tree.N[x]
        key = lambda e: (max(0, math.ceil((hop(list(e[2]) * 2, n.rect) - 1e-6) / reach) - 1), md(e[2], n.pos), e[0], e[1])
        cand = sorted(tree.exports_near(n.pos), key=key)
        wide = [e for e in sorted(tree.exports_near(n.pos, more=6), key=key) if e not in cand]
        got = None
        for e, r_max in [(cand[0], 90.0)] + [(e, 240.0) for e in cand + wide][:40]:
            got = reset_chain(n, e, placer, reach, r_max)
            if got is not None:
                break
        if got is None:
            raise ResolveError(f"no reset relay site for {n.id}")
        (part, port, xy, rel), n.rrel, h = got
        for r in n.rrel:
            placer.take(r["rect_um"])
        n.reset = (part, port, rel)
        if n.rrel:
            rows.append(dict(stage=n.id, part=part, port=port, hop_um=round(h, 1), relays=len(n.rrel)))
    return rows


def reset_chain(n, e, placer, reach, r_max=90.0):
    """relay sites from export e to stage n (nothing is taken): (e, [relay rows], hop) or None"""
    part, port, xy, rel = e
    src = list(xy) * 2
    h = hop(src, n.rect)
    k = 0 if h <= reach else math.ceil(h / (reach - 8)) - 1
    prev, out = src, []
    for i in range(1, k + 1):
        f = i / (k + 1)
        tgt = (xy[0] + f * (n.pos[0] - xy[0]), xy[1] + f * (n.pos[1] - xy[1]))
        for p in spiral(tgt, r_max):
            got = placer.place(p, 1)
            if got and not any(Placer.hit_local(got[0], [r["rect_um"]]) for r in out) \
                    and hop(prev, got[0]) <= reach and hop(got[0], n.rect) <= reach * (k - i + 1):
                break
        else:
            return None
        out.append(dict(id=f"{n.id}_rr{i}", rect_um=[round(v, 4) for v in got[0]], bay_type=got[2]))
        prev = got[0]
    return e, out, h


def start_pid(a, b):
    return f"start:{a}->{b}"


def manifest(tree, stages, D, cyc, settle=SETTLE):
    """new ot_start_stages/1 manifest of a solved tree"""
    order = tree.order()
    out, outs = [], []
    for x in order:
        n = tree.N[x]
        tap = cyc.corners[cyc.main].near(n.pos)
        s = dict(id=n.id, region=x, parent=n.parent, root=n.root,
                 module="ot_dp_landing_root" if n.root else "ot_dp_landing_origin", settle=settle if n.root else None,
                 pad=n.pad, edge_fall=bool(n.fall) and not n.root, flops=n.flops, rect_um=n.rect,
                 flop_rects_um=n.sites["flops"], bay_type=n.sites["bay_type"],
                 node_cell=tap[4], node_xy_um=[tap[0], tap[1]], clock_port=f"t_st_{n.id}__clk",
                 clock_from="die clock rebuild: new tap", clock_pin_xy_um=n.rect[:2],
                 start_port_in=None if n.root else start_pid(n.parent, x),
                 children=list(n.kids), start_ports_out=[start_pid(x, k) for k in n.kids] + [start_pid(x, q) for q in n.parts],
                 neg_outputs=sorted(n.neg),
                 reset_source=dict(part=n.reset[0], port=n.reset[1], raw_release=n.reset[2],
                                   **({"wavefront": True, "net": tree.reset_nets[n.reset[0], n.reset[1]]}
                                      if tree.reset_nets else {})),
                 reset_port="wrst_" + re.sub(r"\W", "_", f"{n.reset[0]}__{n.reset[1]}"))
        if n.sites.get("clock_bay"):                 # only a real-model stage on a bay map has one: a legacy manifest stays byte-identical
            s["clock_bay_um"] = n.sites["clock_bay"]
        if n.rrel:
            s["reset_relays"] = n.rrel
        if n.root:
            s["start_d_net"] = f"st_{n.id}_start_d"
        out.append(s)
        outs += [dict(port=start_pid(x, q), dst_region=q, dst_part=q, net="pst_" + re.sub(r"\W", "_", q), stage=n.id,
                      launch="fall" if q in n.neg else "rise") for q in n.parts]
    rel = {s["id"]: s["reset_source"]["raw_release"] + len(s.get("reset_relays", ())) for s in out}
    span = max(rel.values()) - min(rel[s["id"]] for s in out if s["root"])
    if span + 4 > settle:
        raise ResolveError(f"raw reset span {span} + 4 exceeds root settle {settle}")
    doc = dict(schema="ot_start_stages/1", stage_module="ot_dp_landing_origin", root_module="ot_dp_landing_root",
               root_settle=settle, flop_w_um=G.flop_pitch_um(), cell_model=G.model(), stages=out, die_inputs=[], die_outputs=outs, direct_ports=[],
               reset_form="die_wavefront" if tree.reset_nets else "local_wavefront",
               reset_ports={s["reset_port"]: {k: s["reset_source"][k] for k in ("part", "port")} for s in out},
               reset_relays=sum(len(s.get("reset_relays", ())) for s in out),
               root_settle_guard=dict(raw_relative_span=span, guard_cycles=4, settle=settle),
               boot_cycles_added_vs_bound_start=D,
               counts=dict(stages=len(out), flops=sum(s["flops"] for s in out), die_outputs=len(outs),
                           reset_relay_flops=sum(len(s.get("reset_relays", ())) for s in out)),
               physical_qualified=False)
    return doc


def rewrite_uses(raw, doc, exports):
    """START uses = exactly the new raw feeds + the unchanged part START nets; unused declared exports become open"""
    st = raw["clock"]["landing_network"]["start_tree"]
    raws = {(p, q) for p, q, _, _ in exports}
    chosen = {(v["part"], v["port"]): "wr_" + k[5:] for k, v in doc["reset_ports"].items()}
    keep = [u for u in st.get("uses", []) if (u["part"], u["pin"]) not in raws]
    st["uses"] = sorted(keep + [dict(part=p, pin=q, net=n) for (p, q), n in chosen.items()],
                        key=lambda u: (u["part"], u["pin"], u["net"]))
    st["open"] = ([o for o in st.get("open", []) if (o["part"], o["pin"]) not in raws]
                  + [dict(part=p, pin=q) for p, q in sorted(raws - set(chosen))])
    return len(chosen)


def new_sidecar(side, tree, D):
    s = copy.deepcopy(side)
    ca = s["count_aligned"]
    R = ca["regions"]
    for x in [x for x in R if x.startswith("st:")]:
        del R[x]
    sp, parts = {}, ca.get("parts", {})
    for x in [x for x in parts if x.startswith("st:")]:
        del parts[x]

    def port(a, b, part):
        pid = start_pid(a, b)
        sp[pid] = dict(src=a, dst=b, launch_part=None, capture_part=part, src_part=a, dst_part=b)
        return pid
    for x in tree.order():
        n = tree.N[x]
        R[x] = dict(parent=n.parent, tree_port=None if n.root else start_pid(n.parent, x),
                    edge_fall=bool(n.fall) and not n.root, pad=n.pad, origin_part=x)
        parts[x] = dict(region=x, role="origin", src=None, stages=0)
        for k in n.kids:
            port(x, k, None)
        for q in n.parts:
            R[q] = dict(R[q], parent=x, tree_port=port(x, q, q))
    ca["start_ports"] = sp
    b = s.get("collector", {}).get("boot_budget")
    if b:
        # conservative: every START-dependent bound moves with the added boot cycles
        for k in ("part_start_max_cycle", "control_ready_or_fault_upper_cycle"):
            if k in b:
                b[k] += D
    return s


def verify(tree, cyc, A, D):
    """independent walk: origins from final sites == A + D for every part; all START hops and flop counts"""
    order = tree.order()
    n = {order[0]: 0}
    got, worst, dirty, die_min, over = {}, 0.0, [], 1e9, -1e9
    for x in order:
        u = tree.N[x]
        for k in u.kids:
            c = tree.N[k]
            e = cyc.edge(centre(u.rect), cyc.arr(centre(c.rect), tap_of(c)), c.fall, tap_of(u))
            n[k] = n[x] + c.pad + 2 + e[cyc.main][0]
            die_min = min(die_min, min(v[1] for v in e.values()))
            worst = max(worst, hop(u.rect, c.rect))
            over = max(over, hop(u.rect, c.rect) - tree.reach_between(centre(u.rect), centre(c.rect)))
        for q in u.parts:
            e = cyc.part_edge(centre(u.rect), q, q in u.neg, tap_of(u))
            got[q] = n[x] + 2 + e[cyc.main][0]
            worst = max(worst, hop(u.rect, list(tree.pins[q]) * 2))
            over = max(over, hop(u.rect, list(tree.pins[q]) * 2) - tree.reach_between(centre(u.rect), tree.pins[q]))
            dist = min(v[1] for v in e.values())
            if len({v[0] for v in e.values()}) != 1 or dist < CLEAN_PS:
                dirty.append(dict(part=q, stage=u.id, fall=cyc.part_fall[q],
                                  corners={c: dict(J=v[0], dist_ps=round(v[1], 1), d_ps=round(v[2], 1)) for c, v in e.items()}))
    wrong = {q: got[q] - A[q] - D for q in got if got[q] - A[q] != D}
    return dict(parts=len(got), origin_errors=len(wrong), first_origin_errors=dict(list(wrong.items())[:5]),
                max_start_hop_um=round(worst, 3), die_edge_min_sample_distance_ps=round(die_min, 1),
                part_edges_not_clean=len(dirty), part_edges_not_clean_rows=dirty,
                **({"max_over_edge_reach_um": round(over, 3)} if tree.reach_regions else {})), n, got


def bench_parts(side_parts, R):
    """bind `parts`: every tree region, plus the sidecar parts.  A sidecar `st:` part that is not a region of the new tree is a stale
    virtual stage of the replaced tree (it has no region and no port): carrying it left parts[q]['region'] None and broke the
    transport bench phases (KeyError None, +10 form 12-01).  Drop it."""
    parts = {x: dict(region=x) for x in R}
    for q, p in side_parts.items():
        if q.startswith("st:") and q not in R:
            continue
        parts.setdefault(q, dict(region=p["region"] if p["region"] in R else p.get("src")))
        if p.get("role") == "relay":
            parts[q] = dict(region=p["src"])
    return parts


def bench_bind(side, tree, cyc, n, got, crossings=None):
    """minimal opentallas bind JSON for head_transport_depth phases (per-edge d from the same arrivals)"""
    R, SP = {}, {}
    main = cyc.main

    def arr_part(q):
        return cyc.corners[main].of_part(q, cyc.part_xy[q])[2]
    for x in tree.order():
        u = tree.N[x]
        R[x] = dict(parent=u.parent, tree_port=None if u.parent is None else start_pid(u.parent, x),
                    n_nominal=n[x], virtual=True)
        a = cyc.arr(centre(u.rect), tap_of(u))[main][0]
        for k in u.kids:
            SP[start_pid(x, k)] = dict(src=x, dst=k, d_ps=round(cyc.arr(centre(tree.N[k].rect), tap_of(tree.N[k]))[main][0] - a, 3))
        for q in u.parts:
            R[q] = dict(parent=x, tree_port=start_pid(x, q), n_nominal=got[q], virtual=False)
            SP[start_pid(x, q)] = dict(src=x, dst=q, d_ps=round(arr_part(q) - a, 3))
    parts = bench_parts(side["count_aligned"].get("parts", {}), R)
    ports = {}
    rows = {r["port"]: r for r in side["ports"]}
    r0 = tree.N[tree.order()[0]]
    root_a = cyc.arr(centre(r0.rect), tap_of(r0))[main][0]
    for pid, c in side["count_aligned"]["ports"].items():
        s, d = rows[pid]["src"], rows[pid]["dst"]
        ph = lambda q: arr_part(parts[q]["region"]) - root_a
        dn = ph(d) - ph(s)
        o = (crossings or {}).get(pid)
        lo, hi = (min(o["d_ps"] - o["p_dn_ps"], dn), max(o["d_ps"] + o["p_up_ps"], dn)) if o else (dn - 200, dn + 200)
        ports[pid] = dict(src_part=s, dst_part=d, d_lo_ps=lo - 0.01, d_hi_ps=hi + 0.01, K=c["K"], depth=c["depth"])
    return dict(schema="opentallas.count_align_bind.v2", period_ps=T_PS, regions=R, start_ports=SP, parts=parts, ports=ports,
                source="start_tree_resolve")


def tap_rows(doc, tree, cyc):
    rows = ["tap_port\tkind\tstage\tx_um\ty_um\tflops\tparent_tap\tsample_edge\trequired_d_lo_ps\trequired_d_hi_ps\td_now_ps\tfeeds_parts\tbay_type"]
    for s in doc["stages"]:
        n = tree.N[s["region"]]
        d = lo = hi = ""
        par = ""
        if not s["root"]:
            p = tree.N[s["parent"]]
            par = f"t_st_{p.id}__clk"
            e = cyc.edge(centre(p.rect), cyc.arr(centre(n.rect), tap_of(n)), n.fall, tap_of(p))[cyc.main]
            off, k = (T_PS / 2 if n.fall else 0.0), -e[0]
            d, lo, hi = round(e[2], 1), round(off + k * T_PS + CLEAN_PS, 1), round(off + (k + 1) * T_PS - CLEAN_PS, 1)
        rows.append("\t".join(str(v) for v in (
            s["clock_port"], "stage", s["id"], s["clock_pin_xy_um"][0], s["clock_pin_xy_um"][1], s["flops"], par,
            "root" if s["root"] else ("fall" if s["edge_fall"] else "rise"), lo, hi, d, ",".join(n.parts), s["bay_type"] or "")))
        for r in s.get("reset_relays", ()):
            rows.append("\t".join(str(v) for v in (f"t_st_{r['id']}__clk", "reset_relay", r["id"], r["rect_um"][0],
                                                   r["rect_um"][1], 1, s["clock_port"], "rise", "", "", "", "", r["bay_type"] or "")))
    return "\n".join(rows) + "\n"



def start_part_regions(raw_plan, regions):
    """ONE definition of "a part the START tree serves": the non-stage regions whose origin part has a START capture
    pin (plan start_tree.uses, PIN_IN).  A region whose origin part has none (hd_lep0N_w: fed by its sister's relay) is
    no START output of the die; the solver compares the die outputs with exactly this list."""
    capture = {u["part"] for u in raw_plan["clock"]["landing_network"]["start_tree"]["uses"] if u["pin"] == PIN_IN}
    return sorted(x for x, v in regions.items() if not x.startswith("st:") and v.get("origin_part", x) in capture)


def strap_agree_gate(side, raw_plan, top_path, waive, sidecar_path=None):
    """STRAP-AGREE (COORD 12-22): the sidecar this solve reads and the bound top's straps must come from one bind
    (strap_sidecar_agree); any difference stops the solve.  --strap-check-waive REASON is the only way around and goes into
    report.json."""
    if waive:
        return dict(status="WAIVED", reason=waive)
    if not top_path:
        raise ResolveError("STRAP-AGREE: --top-straps (the bound top's gen_clock_landings.json) is required "
                           "(or --strap-check-waive REASON, recorded in the report)")
    import strap_sidecar_agree as G
    import hashlib
    r = G.check(side, raw_plan, json.loads(Path(top_path).read_text()), hashlib.sha256(Path(sidecar_path).read_bytes()).hexdigest() if sidecar_path else None)
    rec = dict(status="PASS", top=str(top_path), instances=r["instances"], ports=r["ports"], sidecar_record=r["sidecar_record"],
               recorded_sidecar=r["recorded_sidecar"])
    if r["sidecar_record"] == "MISMATCH":
        raise ResolveError(f"STRAP-AGREE: the bound top records sidecar {r['recorded_sidecar']} but this solve reads {sidecar_path} (sha256 differs)")
    if r["instance_diffs"] or r["cycle_diffs"]:
        raise ResolveError(f"STRAP-AGREE: {len(r['instance_diffs'])} strap instances and {len(r['cycle_diffs'])} cycle rows "
                           f"differ between the sidecar and the bound top, e.g. {(r['instance_diffs'] or r['cycle_diffs'])[0]}")
    return rec

def verification_failed(ver, reach):
    """the final walk fails the run: an origin error, a START hop over the run's reach, or (with --reach-regions) an edge over the reach of its ends"""
    return bool(ver["origin_errors"] or ver["max_start_hop_um"] > reach or ver.get("max_over_edge_reach_um", -1.0) > 1e-6)


def load_reach_regions(path, reach):
    """--reach-regions FILE: {"schema": "ot_start_reach_regions/1", "regions": [{"rect_um": [x0, y0, x1, y1], "reach_um": R}]}.  A START edge whose
    either end lies in a rectangle is solved for the lowest reach of the rectangles holding its ends (else --reach / 405).  A region can only
    lower the reach (0 < R <= the run's reach); an unknown schema, a malformed rectangle or a missing list is an error."""
    if not path:
        return []
    doc = json.loads(Path(path).read_text())
    if doc.get("schema") != "ot_start_reach_regions/1" or not isinstance(doc.get("regions"), list):
        raise ResolveError(f"--reach-regions {path}: schema must be ot_start_reach_regions/1 with a regions list")
    out = []
    for i, g in enumerate(doc["regions"]):
        r, v = g.get("rect_um"), g.get("reach_um")
        if not (isinstance(r, list) and len(r) == 4 and r[0] < r[2] and r[1] < r[3]) or not isinstance(v, (int, float)) or not (0 < v <= reach):
            raise ResolveError(f"--reach-regions {path}: region {i} needs rect_um [x0, y0, x1, y1] (x0 < x1, y0 < y1) and 0 < reach_um <= {reach}")
        out.append((float(r[0]), float(r[1]), float(r[2]), float(r[3]), float(v)))
    return out


def run(a):
    global SITE_REACH_GUARD, SITE_RELAYS, SITE_REGION_SEARCH, UNPLACED_DETAIL_OUT
    SITE_REACH_GUARD, SITE_RELAYS = bool(getattr(a, "site_reach_guard", False)), bool(getattr(a, "site_relays", False))
    SITE_REGION_SEARCH = bool(getattr(a, "site_region_search", False))
    G.set_model(getattr(a, "cell_model", None) or G.model())
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import schema as S
    import start_provider_plan as SP
    import start_stage_emit as SE
    path = Path(a.plan)
    raw = S.load(path)
    side = json.loads(Path(a.sidecar).read_text())
    strap_record = strap_agree_gate(side, raw, getattr(a, "top_straps", None), getattr(a, "strap_check_waive", None), a.sidecar)
    if bool(a.stages) == bool(getattr(a, "seed", False)):
        raise ResolveError("give exactly one of --stages (manifest of the bound tree) and --seed (no provider was ever emitted)")
    stages = None if a.seed else json.loads(Path(a.stages).read_text())
    global SETTLE
    if getattr(a, "root_settle", None):
        if a.root_settle == "sidecar":
            SETTLE = int(side["count_aligned"]["root_settle_cycles"])
        else:
            SETTLE = int(a.root_settle)
        if SETTLE < 1:
            raise ResolveError("root SETTLE must be >= 1")
    else:
        import root_settle as RS
        try:
            RS.resolve(None, RS.die_of(raw), SETTLE, "START tree resolve (--root-settle)")
        except RS.RootSettleMissing as exc:
            raise ResolveError(str(exc)) from None
    base = copy.deepcopy(raw)
    if "provider" in base["clock"]["landing_network"]["start_tree"]:
        raise ResolveError("plan already carries a START provider")
    P = S.Plan(base, path)
    ring_mode = getattr(a, "origins", "tree") == "ring"
    if ring_mode:
        A, ring = ring_origins(side)
    else:
        A, ring = bound_origins(side)
        if ring["identity_failures"]:
            raise ResolveError(f"base sidecar origins do not satisfy its ring identities: {ring}")
    reset_nets = None
    if getattr(a, "reset_source", "exports") == "wavefront":
        exports, reset_nets = wavefront_exports(P)
        if not exports:
            raise ResolveError("the die reset network has no registered wavefront output")
    else:
        exports = SP.declared_raw_exports(P)
    ex = [(p, q, centre(r), rel) for p, q, r, rel in exports]
    part_regions = start_part_regions(base, side["count_aligned"]["regions"])
    outs = part_regions if a.seed else sorted({o["dst_part"] for o in stages["die_outputs"]})
    if outs != part_regions:
        raise ResolveError(f"START outputs ({len(outs)}) differ from the sidecar part regions ({len(part_regions)})")
    pins = {q: tuple(SP.pin_rect(P, q, PIN_IN)[:2]) for q in outs}
    if a.seed:
        stages = seed_stages(side, pins)
    corners = {}
    for x in a.arr:
        c, f = x.split("=", 1)
        corners[c] = Arrivals(json.loads(Path(f).read_text()))
    for x in a.stage_arr or []:
        c, f = x.split("=", 1)
        if c not in corners or not corners[c].add_stage_arr(Path(f).read_text()):
            raise ResolveError(f"--stage-arr {x}: unknown corner or no t_st_ arrival in the file")
    cyc = Cycles(corners, {q: bool(side["count_aligned"]["regions"][q]["edge_fall"]) for q in outs}, pins)
    bad_pad = [q for q in outs if side["count_aligned"]["regions"][q]["pad"]]
    if bad_pad:
        raise ResolveError(f"part regions with PAD in the base: {bad_pad[:5]}")
    legal = bays = None
    if not a.no_sitemap:
        import die_trial as DT
        legal = DT.SiteMap(P).legal
    leaves = None
    if a.clock_leaves:
        leaves = ClockLeaves(json.loads(Path(a.clock_leaves).read_text()), a.clock_leaf_um)
        site_legal = legal
        legal = (lambda p: leaves.near(p) and site_legal(p)) if site_legal else leaves.near
    if a.bays and getattr(a, "bay_maps", None):
        raise ResolveError("--bays and --bay-maps: give one of them")
    if a.bays:
        import clock_free_bays as CFB
        bays = {t: CFB.BayMap(CFB.load_json(f), f) for t, f in (x.split("=", 1) for x in a.bays)}
    elif getattr(a, "bay_maps", None):
        if not Path(a.bay_maps).is_dir():
            raise ResolveError(f"--bay-maps {a.bay_maps}: not a directory")
        bays = BayDir(a.bay_maps, getattr(a, "bay_maps_keep", 0) or 0)
    prects = []
    for pn, p in P.parts.items():
        w, h = P.types[p["type"]]["outline_um"]
        ox, oy = p["origin_um"]
        prects.append((pn, p["type"], (ox, oy, ox + w, oy + h)))

    columns = None
    if getattr(a, "bay_columns", None):
        if not Path(a.bay_columns).is_dir():
            raise ResolveError(f"--bay-columns {a.bay_columns}: not a directory")
        columns = BayColumns(a.bay_columns)
    elif not getattr(a, "bay_columns_waive", None) and bays is not None:
        raise ResolveError("--bay-columns DIR is required when bay maps are given (the halo-clear via column of every START cell site), "
                           "or --bay-columns-waive REASON (recorded in the report)")

    def placer():
        return Placer(prects, legal, bays, P.to_type, P.to_die, columns)
    log = []
    keep = a.keep_sites is not None
    if keep:
        stages = json.loads(Path(a.keep_sites).read_text())
        kept_model = stages.get("cell_model") or "legacy"        # a manifest without the field is a legacy one (written before start_cell_geom)
        seat = bool(getattr(a, "seat_clock_bays", False))
        if seat and not (kept_model == "legacy" and G.model() == "real"):
            raise ResolveError("--seat-clock-bays: the kept manifest must be a legacy-model solve and the run --cell-model real")
        if kept_model != G.model() and not seat:
            raise ResolveError(f"--keep-sites: {a.keep_sites} was solved with cell model '{kept_model}' but this run uses '{G.model()}'; its rectangles "
                               f"cannot be stamped '{G.model()}': re-run with --cell-model {kept_model}, or solve without --keep-sites")
    reach = REACH if getattr(a, "reach", None) is None else float(a.reach)      # 0 is an error below, never the default
    if not (0 < reach <= REACH):
        raise ResolveError(f"--reach {reach}: must be in (0, {REACH}] (the registered reach of the die; a larger value would relax it)")
    tree = Tree(stages, pins, ex, reach=reach)
    tree.reach_regions = load_reach_regions(getattr(a, "reach_regions", None), reach)
    UNPLACED_DETAIL_OUT = str(Path(a.out) / "unplaced_detail.json")
    tree.reset_nets = reset_nets
    tree.site_ok = placer().site_ok
    free_parts = sorted(set(getattr(a, "free_part", None) or []))
    free_stages = set(getattr(a, "free_stage", None) or [])
    if keep and getattr(a, "seat_clock_bays", False):
        # bay-sited flops are bodies of the bay map and stay; a stage with no bay map was reserved at the legacy row width: seat it again
        too_narrow = sorted({x["bay_type"] for x in stages["stages"] if x.get("bay_type") is not None
                             and (bays is None or bays.get(x["bay_type"]) is None or bays.get(x["bay_type"]).body[0] / 1000 < G.flop_pitch_um() - 1e-9)})
        if too_narrow:
            raise ResolveError(f"--seat-clock-bays: bay maps {too_narrow} have a body narrower than the real flop pitch {G.flop_pitch_um()} um")
        free_stages |= {x["id"] for x in stages["stages"] if x.get("bay_type") is None}
    free_ids = None
    if (free_parts or free_stages) and not keep:
        raise ResolveError("--free-part/--free-stage need --keep-sites (the solve whose other sites are kept)")
    if free_stages:
        known = {x["id"] for x in stages["stages"]}
        if free_stages - known:
            raise ResolveError(f"--free-stage: not stages of the kept manifest: {sorted(free_stages - known)}")
    if free_parts or free_stages:
        unknown = sorted(set(free_parts) - set(P.parts))
        if unknown:
            raise ResolveError(f"--free-part: not a part of the plan: {unknown}")
        D, n0, edges, free_ids = partial(tree, stages, placer, cyc, A, log, free_parts, prects, free_stages)
    elif keep:
        D, n0, edges = retime(tree, stages, cyc, A, log)
    else:
        D, n0, edges = solve(tree, placer, cyc, A, log)
    if keep and getattr(a, "seat_clock_bays", False):
        seat_clock_bays(tree, placer, log, clock_reach(a))
    # reset feeds on the final sites
    pl = placer()
    for x in tree.order():
        for f in tree.N[x].sites["flops"] + ([tree.N[x].sites["clock_bay"]] if tree.N[x].sites.get("clock_bay") else []):
            pl.take(f)
    rrows = reset_feed(tree, pl)
    ver, n, got = verify(tree, cyc, A, D)
    if verification_failed(ver, reach):
        raise ResolveError(f"verification failed: {ver}")
    if ring_mode:
        broken = ring_verify(side, got)
        ver["ring_identity_failures"] = len(broken)
        if broken:
            raise ResolveError(f"solved origins break {len(broken)} ring identities: {broken[:5]}")
    doc = manifest(tree, stages, D, cyc, settle=SETTLE)
    changes = site_changes(stages, doc, set(free_ids)) if free_ids is not None else None
    if free_stages and changes and (changes["site_changed_outside"] or changes["new_stages"]):
        raise ResolveError(f"--free-stage: the re-seat touched stages outside the freed set or added stages: {changes['site_changed_outside']} sites outside, {changes['new_stages']} new")
    nside = new_sidecar(side, tree, D)
    if reset_nets is None:
        used = rewrite_uses(base, doc, exports)
    else:                               # existing die reset nets: the declared START uses do not change
        used = len({(s_["reset_source"]["part"], s_["reset_source"]["port"]) for s_ in doc["stages"]})
    leaf_rep = None
    if leaves is not None:
        far = leaves.far(doc)
        leaf_rep = dict(tree=str(a.clock_leaves), leaves=leaves.count, limit_um=leaves.limit, beyond=len(far))
        if far:
            raise ResolveError(f"{len(far)} stage / reset relay clock pins are more than {leaves.limit:g} um from every "
                               f"clock leaf node: {far[:5]}")
    mat = SP.materialize(base, doc, path)
    pv = mat["clock"]["landing_network"]["start_tree"]["provider"]
    chk = SP.check(S.Plan(mat, path), pv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "plan.json").write_text(json.dumps(mat))
    (out / "sidecar.json").write_text(json.dumps(nside))
    (out / "start_stages.json").write_text(json.dumps(doc, indent=1))
    (out / "start_stages.sv").write_text(SE.manifest_sv(doc))
    (out / "taps.tsv").write_text(tap_rows(doc, tree, cyc))
    cross = None
    if a.crossings:
        cross = {o["port"]: o for o in json.loads(Path(a.crossings).read_text())["crossings"]}
    (out / "bind.json").write_text(json.dumps(bench_bind(side, tree, cyc, n, got, cross)))
    window = None
    if cross:
        rows = {pid: c for pid, c in side["count_aligned"]["ports"].items() if pid in cross}
        m = []
        for pid, c in rows.items():
            o, lat = cross[pid], c["sched_lat"] - 1 - int(c.get("freg", 0))
            lo = lat * T_PS + o["d_ps"] - o["p_dn_ps"] - o.get("wander_ps", 0) - 0.5 * T_PS
            hi = (c["depth"] - 0.5) * T_PS - (lat * T_PS + o["d_ps"] + o["p_up_ps"] + o.get("wander_ps", 0))
            m.append((min(lo, hi), pid))
        m.sort()
        window = dict(crossings=len(m), outside_window=sum(v < 0 for v, _ in m), below_100ps=sum(v < 100 for v, _ in m),
                      worst=[(pid, round(v, 1)) for v, pid in m[:12]])
    types = collections.Counter()
    tflops = collections.Counter()
    for s in doc["stages"]:
        q, ty = pl.part_at(*centre(s["rect_um"]))
        types[ty or "(die channel)"] += 1
        tflops[ty or "(die channel)"] += s["flops"]
    rep = dict(schema="ot_start_tree_resolve/1", D_boot_cycles=D, bound_ring_check=ring, verify=ver, provider_check=dict(
        errors=len(chk["errors"]), first=chk["errors"][:10], max_hop_um=chk["max_hop_um"],
        max_clock_access_um=chk["max_clock_access_um"]), counts=doc["counts"], reset_relay_rows=rrows,
        raw_exports_used=used, root_settle_guard=doc["root_settle_guard"], pad_hist=dict(sorted(collections.Counter(
            s["pad"] for s in doc["stages"]).items())), relay_stages=sum("@y" in s["region"] for s in doc["stages"]),
        final_split_stages=sum("@f" in s["region"] for s in doc["stages"]),
        part_start_cycle_added={"all_parts": D},
        **({"origins": "ring", "component_boot_shift_hist": dict(sorted(collections.Counter(A.shift.values()).items())),
            "part_boot_cycle_min_max": [min(got.values()), max(got.values())]} if ring_mode else {}),
        **({"reset_source": "die reset wavefront outputs (existing nets)"} if reset_nets is not None else {}),
        root_settle=SETTLE, clock_leaves=leaf_rep,
        falling_edge_start_outputs=sum(len(n.neg) for n in tree.N.values()), data_window_recheck=window, partial_freeze=changes, strap_sidecar_check=strap_record,
        stages_by_block_type=dict(sorted(types.items())), flops_by_block_type=dict(sorted(tflops.items())),
        bay_maps=sorted(set(bays) | set(getattr(bays, "seen", ()))) if bays is not None else [],
        bay_map_reads=getattr(bays, "reads", None), bay_columns=(dict(status="CHECKED", types=sorted(columns.seen), types_without_map=sorted(columns.absent)) if columns is not None
                     else dict(status="WAIVED" if getattr(a, "bay_columns_waive", None) else "NOT-GIVEN", reason=getattr(a, "bay_columns_waive", None))), arrivals={c: f for c, f in (x.split("=", 1) for x in a.arr)},
        arrival_model="a stage's own built tap when the proof has it, else the nearest built clock tap of its site; the "
                      "part's tap next to its START pin; re-run with --keep-sites on the die clock of record",
        stage_taps_measured={c: sum(1 for n in tree.N.values() if tap_of(n) in x.port) for c, x in cyc.corners.items()},
        log=log)
    if tree.reach_regions:
        rep["reach_regions"] = dict(n=len(tree.reach_regions), min_reach_um=min(g[4] for g in tree.reach_regions), reach_um=reach)
    (out / "report.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps({k: v for k, v in rep.items() if k not in ("log", "reset_relay_rows", "verify", "data_window_recheck",
                                                                   "stages_by_block_type", "flops_by_block_type")}, indent=1))
    print(json.dumps({k: v for k, v in ver.items() if k != "part_edges_not_clean_rows"}))
    print(json.dumps(window))
    return 1 if chk["errors"] else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("resolve")
    r.add_argument("--plan", required=True)
    r.add_argument("--sidecar", required=True)
    r.add_argument("--stages", help="START provider manifest of the bound tree (tree shape and output map)")
    r.add_argument("--clock-leaves", help="kit clock/tree.json: every site must lie within --clock-leaf-um of a leaf node "
                                          "of that tree (the stages' clocks are late leaves of it, die_trial --extra-taps)")
    r.add_argument("--clock-leaf-um", type=float, default=350.0)
    r.add_argument("--seed", action="store_true", help="no provider was ever emitted for this bind (S81): seed the manifest "
                   "from the sidecar's bound tree, every stage at the centre of its START pins (instead of --stages)")
    r.add_argument("--origins", choices=("tree", "ring"), default="tree", help="tree (default): origins from the bound tree "
                   "steps PAD + 2 + EDGE_FALL (HEAD W-frame).  ring: STRAP-form bind (S81): origins from the crossing "
                   "identities, one boot offset per ring component")
    r.add_argument("--reset-source", choices=("exports", "wavefront"), default="exports", help="exports (default): declared "
                   "raw reset exports of the types.  wavefront: the registered outputs of the die reset wavefront "
                   "(reset_route network; existing nets, no type change)")
    r.add_argument("--root-settle", help="root counter SETTLE cycles: a number, or 'sidecar' = the bind's "
                   "root_settle_cycles (default: the module constant)")
    r.add_argument("--arr", action="append", required=True, metavar="CORNER=tap_arrivals.json")
    r.add_argument("--stage-arr", action="append", metavar="CORNER=arr.txt", help="arrivals of the BUILT stage taps "
                   "t_st_<id>__clk on the die clock of record ('T port late early' lines; F = falling edge)")
    r.add_argument("--crossings", help="count_align_plan --out document of the same arrivals (ring window re-check of the frozen K)")
    r.add_argument("--bays", action="append", metavar="TYPE=bay_map.json.gz")
    r.add_argument("--bay-maps", metavar="DIR", help="directory of <type>.json.gz bay maps, read when a type is first needed (instead of --bays)")
    r.add_argument("--bay-maps-keep", type=int, default=0, metavar="N", help="with --bay-maps: hold at most N maps in memory (0 = all)")
    r.add_argument("--top-straps", help="STRAP-AGREE (required): gen_clock_landings.json of the bound top; its count straps and the "
                   "plan cycles must equal the sidecar's or the solve stops")
    r.add_argument("--strap-check-waive", metavar="REASON", help="STRAP-AGREE: skip, with a reason that is written to report.json")
    r.add_argument("--bay-columns", metavar="DIR", help="DIR/<type>.bm.json.gz block-metal maps: a bay is a legal START cell site only with a halo-clear via column (clock_bay_openings.Columns, halo on), as the kit opens bays")
    r.add_argument("--bay-columns-waive", metavar="REASON", help="run without the halo-clear column test of --bay-columns (reason recorded in the report)")
    r.add_argument("--free-stage", action="append", metavar="ID", help="with --keep-sites: this stage id is seated again like the stages of --free-part (repeatable)")
    r.add_argument("--seat-clock-bays", action="store_true", help="with --keep-sites of a LEGACY solve and --cell-model real: keep the flop sites on bay maps, seat the "
                   "stages without a bay map again at the real row width, and give every bay stage of >= 3 flops one more free bay for its clock cells (clock_bay_um)")
    r.add_argument("--clock-bay-reach", type=float, default=None, metavar="UM", help="--seat-clock-bays: search radius for a stage's clock-cell bay (default 60)")
    r.add_argument("--keep-sites", help="start_stages.json of a previous run: keep sites, recompute die EDGE_FALL / PAD")
    r.add_argument("--free-part", action="append", metavar="PART", help="with --keep-sites: every stage keeps its site except those with a START output to PART or sited inside PART; those are seated again (repeatable)")
    r.add_argument("--no-sitemap", action="store_true")
    r.add_argument("--cell-model", choices=G.MODELS, default=None, help="real (default): every stage row reserves the real cells (DFFHQNx1 + NOR2xp33 per flop, clock buffer, well taps, row-end gaps; start_cell_geom.py); legacy: flops*1.08 um (flop only, bay maps allowed)")
    r.add_argument("--site-reach-guard", action="store_true", help="legalise: a candidate stage site whose bounding box is out of reach of a fixed neighbour is refused inside the bay search (default off)")
    r.add_argument("--site-relays", action="store_true", help="legalise: a stage that stays unplaced after the first attempt is uncoupled from its farthest neighbour with a relay stage (default off)")
    r.add_argument("--site-region-search", action="store_true", help="legalise: a stage the 90 um spiral could not seat is tried on every lattice point of its reach region, nearest first, with the same site tests (default off)")
    r.add_argument("--reach", type=float, default=None, metavar="UM", help="START hop reach the tree is solved for (default and ceiling %g, the registered reach). A lower value (the "
                   "generator reach 300 less a margin) solves START edges that need no relay in reach_relay_plan, at the price of more stages. Reset relays "
                   "(reset_feed) are still planned for the registered reach: the reset path has its own budget" % REACH)
    r.add_argument("--reach-regions", metavar="FILE", help="ot_start_reach_regions/1: rectangles with a lower reach; a START edge with either end in one is solved for the "
                   "lowest reach of the rectangles holding its ends (else --reach / 405). Only lowers the reach; positions, not stage ids, so it is stable across runs")
    r.add_argument("--out", required=True)
    return run(ap.parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
