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

  4. one START net per stage (HEADSTART3 12-01): the die route netlist gives a stage ONE start_o anchor pin, so every part
     START pin a stage drives is one route net, while the bound die top keeps a pst_<part> net per part: two part pins on
     one stage are a "route_pair_not_one_bound_net" short in the abut netlist gate.  A stage that would feed several parts
     gets a sibling final stage per extra part (same parent, same origin: no cycle change, +1 stage).
  5. flop bays (HEADSTART3): with --bays-dir every flop of a stage in a mapped type sits on a free flop-sized bay of the
     signed type (3 clear via columns with --block-metal) that no other flop, reset relay or --blocked clock cell uses;
     types without a bay map and die channels use plain legal die sites and are listed in the report.

  resolve --plan P --sidecar S --stages start_stages.json --arr TT=tap_arrivals_TT.json [--arr FF=...] --out DIR
          [--bays TYPE=map.json.gz | --bays-dir DIR] [--block-metal DIR] [--blocked clock_tree.json]
          [--keep-sites OUT/start_stages.json]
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

T_PS = 833.0
REACH = 405.0
CLEAN_PS = 83.9          # count_align start_skew_limit_min: sample distance of a clean start edge
FLOP_W, ROW = 1.08, 0.27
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
        self.geo = None                 # the geometric optimum of the stage centre before legal seating (move statistics)
        self.pad, self.fall, self.flops = 0, False, 4
        self.rect, self.sites, self.reset, self.rrel = None, None, None, []

    def size(self):
        n = self.flops
        return (min(n, ROW_FLOPS) * FLOP_W, ((n - 1) // ROW_FLOPS + 1) * ROW)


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
        self.pins, self.exports = pins, exports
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
        for o in stages["die_outputs"]:
            self.N[rid[o["stage"]]].parts.append(o["dst_part"])
        self.site_ok = None
        self.near_legal = {}
        self.serial = collections.Counter()
        self.B = 200.0
        self.eb = collections.defaultdict(list)
        for e in exports:
            self.eb[int(e[2][0] // self.B), int(e[2][1] // self.B)].append(e)

    def exports_near(self, xy):
        i, j = int(xy[0] // self.B), int(xy[1] // self.B)
        for r in range(2, 200, 2):
            got = [e for a in range(i - r, i + r + 1) for b in range(j - r, j + r + 1) for e in self.eb.get((a, b), ())]
            if got:
                return got
        raise ResolveError("no raw reset export")

    def nearest_export(self, xy):
        return min(self.exports_near(xy), key=lambda e: (md(e[2], xy), e[0], e[1]))

    def new_node(self, parent_region, tag, pos):
        base = self.N[parent_region]
        self.serial[base.id] += 1
        nid = f"{base.id}_{tag}{self.serial[base.id]}"
        reg = f"{base.region}@{tag}{self.serial[base.id]}_{base.id}"
        if reg in self.N or any(n.id == nid for n in self.N.values()):
            raise ResolveError(f"duplicate new stage {nid}")
        n = Node(nid, reg, parent_region, pos)
        self.N[reg] = n
        return n

    def split_output(self, region, part):
        """give `part` its own final stage under `region`"""
        u = self.N[region]
        n = self.new_node(region, "f", u.pos)
        u.parts.remove(part)
        u.kids.append(n.region)
        n.parts = [part]
        pin = self.pins[part]
        d = md(u.pos, pin)
        f = max(0.0, 1.0 - 0.9 * self.reach / d) if d else 0.0
        n.pos = (u.pos[0] + f * (pin[0] - u.pos[0]), u.pos[1] + f * (pin[1] - u.pos[1]))

    def separate_part_outputs(self):
        """at most one part START pin per stage (the die route netlist has one start_o pin per stage): the 2nd, 3rd ...
        part of a stage moves to a sibling final stage under the same parent (same origin, no cycle change); a root with
        several parts splits them under itself instead.  -> [(stage id, part, new stage id)]"""
        out = []
        for r in sorted(self.N):
            u = self.N[r]
            for q in sorted(u.parts)[1:]:
                if u.parent is None:
                    self.split_output(r, q)
                    n = self.N[u.kids[-1]]
                else:
                    n = self.new_node(u.parent, "d", u.pos)
                    u.parts.remove(q)
                    n.parts = [q]
                    self.N[u.parent].kids.append(n.region)
                out.append((u.id, q, n.id))
        return out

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
        lim = self.reach - 0.6
        if n.parent is not None:
            p = self.N[n.parent]
            out.append((p.pos, lim - half(n) - half(p)))
        for k in n.kids:
            c = self.N[k]
            out.append((c.pos, lim - half(n) - half(c)))
        for q in n.parts:
            out.append((self.pins[q], lim - half(n)))
        if reset:
            e = self.nearest_export(n.pos)
            out.append((e[2], lim - half(n)))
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
        lim = self.reach - 0.6 - slack
        for x in self.order():
            n = self.N[x]
            for k in n.kids:
                c = self.N[k]
                d, b = md(n.pos, c.pos), lim - half(n) - half(c)
                if d > b + 1e-6:
                    out.append((x, k, None, d, b))
            for q in n.parts:
                d, b = md(n.pos, self.pins[q]), lim - half(n)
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


class Placer:
    """legal sites: die points accepted by `legal` (die_trial SiteMap); flop bays for types with a bay map"""

    def __init__(self, parts_rects, legal=None, bays=None, to_type=None, to_die=None, blocked=(), cols=None):
        self.legal, self.bays, self.to_type, self.to_die = legal, bays or {}, to_type, to_die
        self.cols = cols or {}          # {type: Columns} clear via columns a bay must offer (map criterion columns)
        self.rects = collections.defaultdict(list)
        for name, ty, r in parts_rects:
            for i in range(int(r[0] // 500), int(r[2] // 500) + 1):
                for j in range(int(r[1] // 500), int(r[3] // 500) + 1):
                    self.rects[i, j].append((name, ty, r))
        self.taken = collections.defaultdict(list)
        self._ok = {}
        for r in blocked:               # die clock cells (and anything else) a flop must stay clear of
            self.take(r)

    def site_ok(self, xy, n=4):
        """geometry only (no occupancy): a stage of n flops can sit at xy (die sites legal; a bay nearby in a mapped type)"""
        k = (round(xy[0] / 0.54), round(xy[1] / 0.27))
        v = self._ok.get(k)
        if v is None:
            name, ty = self.part_at(*xy)
            m = self.bays.get(ty)
            w = n * FLOP_W / 2
            v = (self.legal is None or all(self.legal((xy[0] + dx, xy[1] + dy)) for dx in (-w, w) for dy in (-ROW, ROW)))
            if v and m is not None:
                tx, ty_ = self.to_type(name, xy)
                v = m.nearest(round(tx * 1000), round(ty_ * 1000), max_um=12) is not None
            self._ok[k] = v
        return v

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

    def place(self, xy, n):
        """-> (bbox rect, [flop rects], type with bay map | None) of n flops near xy, or None"""
        name, ty = self.part_at(*xy)
        m = self.bays.get(ty)
        if m is None:
            w, h = min(n, ROW_FLOPS) * FLOP_W, ((n - 1) // ROW_FLOPS + 1) * ROW
            x0 = round(math.floor((xy[0] - w / 2) / 0.054) * 0.054, 4)
            y0 = round(math.floor((xy[1] - h / 2) / ROW) * ROW, 4)
            r = [x0, y0, round(x0 + w, 4), round(y0 + h, 4)]
            if self.hit(r):
                return None
            if self.legal and not all(self.legal(p) for p in ((r[0], r[1]), (r[2], r[3]), (r[0], r[3]), (r[2], r[1]))):
                return None
            flops = [[round(r[0] + (i % ROW_FLOPS) * FLOP_W, 4), round(r[1] + (i // ROW_FLOPS) * ROW, 4),
                      round(r[0] + (i % ROW_FLOPS + 1) * FLOP_W, 4), round(r[1] + (i // ROW_FLOPS + 1) * ROW, 4)]
                     for i in range(n)]
            # a plain row (type without a bay map, or a die channel) stays inside the part (or channel) of its point: a row
            # that reaches into a bay-mapped block would put flops on unproven bays
            if any(self.part_at((f[0] + f[2]) / 2, (f[1] + f[3]) / 2)[0] != name for f in flops):
                return None
            return r, flops, None
        tx, ty_ = self.to_type(name, xy)
        got, used = [], []
        bw, bh = m.body[0], m.body[1]

        cols = self.cols.get(ty)
        need = m.d["criterion"]["columns"] if cols is not None else 0

        def accept(x, y):
            if cols is not None and len(cols(x, y)) < need:
                return False
            a = self.to_die(name, (x / 1000, y / 1000))
            b = self.to_die(name, ((x + bw) / 1000, (y + bh) / 1000))
            r = [round(min(a[0], b[0]), 4), round(min(a[1], b[1]), 4), round(max(a[0], b[0]), 4), round(max(a[1], b[1]), 4)]
            if self.hit(r) or self.hit_local(r, got):
                return False
            if self.legal and not (self.legal((r[0], r[1])) and self.legal((r[2], r[3]))):
                return False
            used.append(r)
            return True
        for _ in range(n):
            p = m.nearest(round(tx * 1000) - bw // 2, round(ty_ * 1000) - bh // 2, accept=accept, max_um=60)
            if p is None:
                return None
            got.append(used[-1])
        r = [min(g[0] for g in got), min(g[1] for g in got), max(g[2] for g in got), max(g[3] for g in got)]
        return r, got, ty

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


def flops_of(n, settle=SETTLE):
    return (int(settle).bit_length() + 1 if n.root else 3 + n.pad + int(n.fall)) + len(n.neg)


def solve(tree, placer_factory, cyc, A, log):
    """iterate geometry -> cycles -> splits -> pads -> legal placement until stable"""
    log.append(dict(part_output_split=[dict(stage=a, part=q, sibling=b) for a, q, b in tree.separate_part_outputs()]))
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


def legalise(tree, placer_factory, cyc, A, log):
    for attempt in range(8):
        placer = placer_factory()
        failed = []
        for x in tree.order():
            n = tree.N[x]
            n.rect = None
        for x in tree.order():
            n = tree.N[x]
            if n.geo is None:
                n.geo = n.pos
            fixed = []
            if n.parent is not None:
                fixed.append(tree.N[n.parent].rect)
            for k in n.kids:
                c = tree.N[k]
                w, h = c.size()
                fixed.append([c.pos[0] - w / 2, c.pos[1] - h / 2, c.pos[0] + w / 2, c.pos[1] + h / 2])
            fixed += [list(tree.pins[q]) * 2 for q in n.parts]
            best = None
            for xy in spiral(n.pos):
                if any(md(xy, centre(r)) > tree.reach for r in fixed):
                    continue
                got = placer.place(xy, n.flops)
                if got is None:
                    continue
                r = got[0]
                if any(hop(r, f) > tree.reach - 1e-6 for f in fixed):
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
            if best is None:
                failed.append(x)
                import os
                if os.environ.get("OT_START_DEBUG") and len(failed) <= 25:
                    c = collections.Counter()
                    for xy in spiral(n.pos):
                        if any(md(xy, centre(r)) > tree.reach for r in fixed):
                            c["reach"] += 1
                            continue
                        got = placer.place(xy, n.flops)
                        c["noplace" if got is None else "hop"] += 1
                    print("UNPLACED", n.id, n.flops, [round(v) for v in n.pos], placer.part_at(*n.pos), dict(c),
                          [(round(md(n.pos, centre(r))), round(r[2] - r[0])) for r in fixed], flush=True)
                n.rect = [n.pos[0], n.pos[1], n.pos[0], n.pos[1]]
                continue
            r, flops, bay = best[1]
            n.rect, n.sites = [round(v, 4) for v in r], dict(flops=flops, bay_type=bay)
            for f in flops:
                placer.take(f)
            n.pos = centre(n.rect)
        # cycles on the final sites (arrivals follow the sites); new splits / over-reach -> another geometry pass
        D, n0, need, edges = equalise(tree, cyc, A)
        bad = push_pads(tree, need)
        grew = [x for x, n in tree.N.items() if flops_of(n) > n.flops]
        shrunk = [x for x, n in tree.N.items() if flops_of(n) < n.flops]
        log.append(dict(legalise=attempt, D=D, unplaced=len(failed), split=len(bad), grew=len(grew), shrunk=len(shrunk),
                        stages=len(tree.N)))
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
        if failed or bad:
            for x in failed:
                n = tree.N[x]
                n.pos = (n.pos[0] + 7.0, n.pos[1] + 3.0)
            tree.solve_geometry()
    raise ResolveError(f"legal placement did not converge: {log[-1]}")


def retime(tree, stages, cyc, A, log):
    """--keep-sites: stage set and sites frozen; only die EDGE_FALL / PAD / output launch edges follow the new
    arrivals.  Fails when that would need a new stage or more flops than a stage's sites hold."""
    for s in stages["stages"]:
        n = tree.N[s["region"]]
        n.rect = list(s["rect_um"])
        n.sites = dict(flops=[list(f) for f in s["flop_rects_um"]], bay_type=s.get("bay_type"))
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


def reset_feed(tree, placer, reach=REACH):
    """nearest declared raw export per stage; reset relays (1 flop, +1 raw release each) beyond the reach"""
    rows = []
    for x in tree.order():
        n = tree.N[x]
        cand = tree.exports_near(n.pos)
        part, port, xy, rel = min(cand, key=lambda e: (max(0, math.ceil((hop(list(e[2]) * 2, n.rect) - 1e-6) / reach) - 1),
                                                       md(e[2], n.pos), e[0], e[1]))
        src = list(xy) * 2
        h = hop(src, n.rect)
        n.reset = (part, port, rel)
        n.rrel = []
        k = 0 if h <= reach else math.ceil(h / (reach - 8)) - 1
        prev = src
        for i in range(1, k + 1):
            f = i / (k + 1)
            tgt = (xy[0] + f * (n.pos[0] - xy[0]), xy[1] + f * (n.pos[1] - xy[1]))
            for p in spiral(tgt):
                got = placer.place(p, 1)
                if got and hop(prev, got[0]) <= reach and hop(got[0], n.rect) <= reach * (k - i + 1):
                    break
            else:
                raise ResolveError(f"no reset relay site for {n.id}")
            placer.take(got[0])
            n.rrel.append(dict(id=f"{n.id}_rr{i}", rect_um=[round(v, 4) for v in got[0]], bay_type=got[2]))
            prev = got[0]
        if k:
            rows.append(dict(stage=n.id, part=part, port=port, hop_um=round(h, 1), relays=k))
    return rows


def seating(doc, pl, blocked=()):
    """independent census + proof of the flop seating of a manifest (stage flops and die reset relays): in a type with a bay
    map every flop is a free flop bay with the map's clear via columns; no two flops overlap and none overlaps a blocked cell.
    pl: a Placer with the bay maps / columns and the part rectangles.  -> report dict (errors listed, not raised)"""
    chk = Placer([], None, None, None, None, blocked)
    chk.rects = pl.rects
    per = collections.defaultdict(lambda: collections.Counter())
    errors = collections.Counter()
    first = collections.defaultdict(list)
    rows = []
    for s in doc["stages"]:
        rows += [(s["id"], f) for f in s["flop_rects_um"]] + [(r["id"], r["rect_um"]) for r in s.get("reset_relays", ())]
    for name, r in rows:
        cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
        part, ty = pl.part_at(cx, cy)
        m = pl.bays.get(ty)
        k = per[ty or "(die channel)"]
        k["flops"] += 1
        bad = []
        if chk.hit(r):
            bad.append("overlap")
        chk.take(r)
        if m is None:
            k["no_bay_map"] += 1
        else:
            a, b = pl.to_type(part, (r[0], r[1])), pl.to_type(part, (r[2], r[3]))
            at = (round(min(a[0], b[0]) * 1000), round(min(a[1], b[1]) * 1000))
            cols = pl.cols.get(ty)
            if not m.free(*at):
                bad.append("off_bay")
            elif cols is not None and len(cols(*at)) < m.d["criterion"]["columns"]:
                bad.append("columns")
            else:
                k["on_bay"] += 1
        for e in bad:
            errors[e] += 1
            k[e] += 1
            if len(first[e]) < 5:
                first[e].append(name)
    return dict(flops=len(rows), errors=dict(errors), first=dict(first), per_type={t: dict(v) for t, v in sorted(per.items())},
                no_bay_map=sum(v["no_bay_map"] for v in per.values()), on_bay=sum(v["on_bay"] for v in per.values()))


def pct(v, q):
    v = sorted(v)
    return round(v[min(len(v) - 1, int(q * len(v)))], 3) if v else None


def move_stats(tree):
    """stage centre displacement from the geometric optimum caused by legal seating (um), stage bbox half perimeter"""
    mv = [md(n.geo, centre(n.rect)) for n in tree.N.values() if n.geo is not None and n.rect]
    hp = [(n.rect[2] - n.rect[0]) + (n.rect[3] - n.rect[1]) for n in tree.N.values() if n.rect]
    return dict(stages=len(mv), centre_move_um=dict(p50=pct(mv, .5), p95=pct(mv, .95), max=pct(mv, 1.0)),
                bbox_half_perimeter_um=dict(p50=pct(hp, .5), p95=pct(hp, .95), max=pct(hp, 1.0)))


def blocked_cells(path):
    """die-frame rects (um) of cells a flop must stay clear of: a die clock tree.json (every site is a clock cell lower left,
    clock_bay_legal.BODY) or {"rects_um": [[x0, y0, x1, y1]]}"""
    d = json.loads(Path(path).read_text())
    if "rects_um" in d:
        return [tuple(float(v) for v in r) for r in d["rects_um"]]
    import clock_bay_legal as BL
    w, h = BL.BODY
    return [(x, y, round(x + w, 4), round(y + h, 4)) for x, y in d["sites"].values()]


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
                 reset_source=dict(part=n.reset[0], port=n.reset[1], raw_release=n.reset[2]),
                 reset_port="wrst_" + re.sub(r"\W", "_", f"{n.reset[0]}__{n.reset[1]}"))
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
               root_settle=settle, flop_w_um=FLOP_W, stages=out, die_inputs=[], die_outputs=outs, direct_ports=[],
               reset_form="local_wavefront",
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
    got, worst, dirty, die_min = {}, 0.0, [], 1e9
    for x in order:
        u = tree.N[x]
        for k in u.kids:
            c = tree.N[k]
            e = cyc.edge(centre(u.rect), cyc.arr(centre(c.rect), tap_of(c)), c.fall, tap_of(u))
            n[k] = n[x] + c.pad + 2 + e[cyc.main][0]
            die_min = min(die_min, min(v[1] for v in e.values()))
            worst = max(worst, hop(u.rect, c.rect))
        for q in u.parts:
            e = cyc.part_edge(centre(u.rect), q, q in u.neg, tap_of(u))
            got[q] = n[x] + 2 + e[cyc.main][0]
            worst = max(worst, hop(u.rect, list(tree.pins[q]) * 2))
            dist = min(v[1] for v in e.values())
            if len({v[0] for v in e.values()}) != 1 or dist < CLEAN_PS:
                dirty.append(dict(part=q, stage=u.id, fall=cyc.part_fall[q],
                                  corners={c: dict(J=v[0], dist_ps=round(v[1], 1), d_ps=round(v[2], 1)) for c, v in e.items()}))
    wrong = {q: got[q] - A[q] - D for q in got if got[q] - A[q] != D}
    return dict(parts=len(got), origin_errors=len(wrong), first_origin_errors=dict(list(wrong.items())[:5]),
                max_start_hop_um=round(worst, 3), die_edge_min_sample_distance_ps=round(die_min, 1),
                part_edges_not_clean=len(dirty), part_edges_not_clean_rows=dirty), n, got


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
    parts = {x: dict(region=x) for x in R}
    for q, p in side["count_aligned"].get("parts", {}).items():
        parts.setdefault(q, dict(region=p["region"] if p["region"] in R else p.get("src")))
        if p.get("role") == "relay":
            parts[q] = dict(region=p["src"])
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


def run(a):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import schema as S
    import start_provider_plan as SP
    import start_stage_emit as SE
    path = Path(a.plan)
    raw = S.load(path)
    side = json.loads(Path(a.sidecar).read_text())
    stages = json.loads(Path(a.stages).read_text())
    base = copy.deepcopy(raw)
    if "provider" in base["clock"]["landing_network"]["start_tree"]:
        raise ResolveError("plan already carries a START provider")
    P = S.Plan(base, path)
    A, ring = bound_origins(side)
    if ring["identity_failures"]:
        raise ResolveError(f"base sidecar origins do not satisfy its ring identities: {ring}")
    exports = SP.declared_raw_exports(P)
    ex = [(p, q, centre(r), rel) for p, q, r, rel in exports]
    outs = sorted({o["dst_part"] for o in stages["die_outputs"]})
    part_regions = sorted(x for x in side["count_aligned"]["regions"] if not x.startswith("st:"))
    if outs != part_regions:
        raise ResolveError(f"START outputs ({len(outs)}) differ from the sidecar part regions ({len(part_regions)})")
    pins = {q: tuple(SP.pin_rect(P, q, PIN_IN)[:2]) for q in outs}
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
    cols = {}
    if a.bays or a.bays_dir:
        import clock_free_bays as CFB
        bays = {}
        if a.bays_dir:
            bays.update(CFB.load_maps(a.bays_dir))
        bays.update({t: CFB.BayMap(CFB.load_json(f), f) for t, f in (x.split("=", 1) for x in a.bays or [])})
        import clock_bay_openings as BO
        import block_metal as BM
        for t, m in bays.items():
            if not m.cols or m.d.get("criterion", {}).get("columns") is None:
                continue
            rects = None
            f = BM.find_map(a.block_metal, t) if a.block_metal else None
            if f is not None:
                d = BM.load_map(f)
                if d["odb_sha256"] != (m.d.get("source") or {}).get("sha256"):
                    raise ResolveError(f"{t}: the bay map and the block-metal map describe different databases")
                rects = {L: BM.layer_rects(d, L) for L in BM.LAYERS}
            cols[t] = BO.Columns(m, rects, n=m.d["criterion"]["columns"])
    blocked = blocked_cells(a.blocked) if a.blocked else []
    prects = []
    for pn, p in P.parts.items():
        w, h = P.types[p["type"]]["outline_um"]
        ox, oy = p["origin_um"]
        prects.append((pn, p["type"], (ox, oy, ox + w, oy + h)))

    def placer():
        return Placer(prects, legal, bays, P.to_type, P.to_die, blocked, cols)
    log = []
    keep = a.keep_sites is not None
    if keep:
        stages = json.loads(Path(a.keep_sites).read_text())
    tree = Tree(stages, pins, ex)
    tree.site_ok = placer().site_ok
    if keep:
        D, n0, edges = retime(tree, stages, cyc, A, log)
    else:
        D, n0, edges = solve(tree, placer, cyc, A, log)
    # reset feeds on the final sites
    pl = placer()
    for x in tree.order():
        for f in tree.N[x].sites["flops"]:
            pl.take(f)
    rrows = reset_feed(tree, pl)
    ver, n, got = verify(tree, cyc, A, D)
    if ver["origin_errors"] or ver["max_start_hop_um"] > REACH:
        raise ResolveError(f"verification failed: {ver}")
    multi = {n.id: sorted(n.parts) for n in tree.N.values() if len(n.parts) > 1}
    if multi:
        raise ResolveError(f"stages with several part START pins (one route net, several bound nets): {dict(list(multi.items())[:5])}")
    doc = manifest(tree, stages, D, cyc)
    seat = seating(doc, placer(), blocked)
    if bays and seat["errors"]:
        raise ResolveError(f"flop seating failed: {seat['errors']} first {seat['first']}")
    seat["blocked_cells"] = len(blocked)
    seat["moves"] = move_stats(tree)
    nside = new_sidecar(side, tree, D)
    used = rewrite_uses(base, doc, exports)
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
        falling_edge_start_outputs=sum(len(n.neg) for n in tree.N.values()), data_window_recheck=window,
        stages_by_block_type=dict(sorted(types.items())), flops_by_block_type=dict(sorted(tflops.items())),
        bay_maps=sorted(bays or {}), bay_seating=seat,
        part_output_split=next((e["part_output_split"] for e in log if "part_output_split" in e), []),
        arrivals={c: f for c, f in (x.split("=", 1) for x in a.arr)},
        arrival_model="a stage's own built tap when the proof has it, else the nearest built clock tap of its site; the "
                      "part's tap next to its START pin; re-run with --keep-sites on the die clock of record",
        stage_taps_measured={c: sum(1 for n in tree.N.values() if tap_of(n) in x.port) for c, x in cyc.corners.items()},
        log=log)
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
    r.add_argument("--stages", required=True, help="START provider manifest of the bound tree (tree shape and output map)")
    r.add_argument("--arr", action="append", required=True, metavar="CORNER=tap_arrivals.json")
    r.add_argument("--stage-arr", action="append", metavar="CORNER=arr.txt", help="arrivals of the BUILT stage taps "
                   "t_st_<id>__clk on the die clock of record ('T port late early' lines; F = falling edge)")
    r.add_argument("--crossings", help="count_align_plan --out document of the same arrivals (ring window re-check of the frozen K)")
    r.add_argument("--bays", action="append", metavar="TYPE=bay_map.json.gz")
    r.add_argument("--bays-dir", help="DIR of <type>.json.gz flop-sized bay maps: every type of the directory is bay-seated")
    r.add_argument("--block-metal", help="DIR of block-metal maps: a bay must also keep the map's clear via columns clear of the "
                   "type's block metal (die_trial --block-metal; maps must describe the bay map's database)")
    r.add_argument("--blocked", help="die clock tree.json (or {rects_um}) whose cells no flop may overlap")
    r.add_argument("--keep-sites", help="start_stages.json of a previous run: keep sites, recompute die EDGE_FALL / PAD")
    r.add_argument("--no-sitemap", action="store_true")
    r.add_argument("--out", required=True)
    return run(ap.parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
