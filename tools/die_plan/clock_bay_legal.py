#!/usr/bin/env python3
"""clock_bay_legal.py -- die clock cell legalisation onto block-compatible sites (DIE-INTEG CLKBAY, opt-in).

Two rules, both opt-in, applied inside the tree legaliser (die_trial.tree_netlist) before any output is written:
  * bay maps (die_trial kit --bay-maps DIR; ot_clock_bay_map/1 of clock_free_bays.py): inside a partition whose type has
    a map, a clock cell may sit ONLY on a free bay of that map, one cell per bay per instance, on a row whose orientation
    matches an R0 die cell (supply rails on the right followpins);
  * row sites (--clock-row-sites): in every other partition the cell is put on the nearest site/row-legal point of the
    block's row grid (x on 0.054, y on a 0.27 row of matching rail polarity; block core rows start on an even row of the
    type frame, as in every signed view measured), so a reserved window really holds the cell.
Types without a map and runs without either flag are unchanged.

The existing reach rule is a constraint of the choice, not a later check: a candidate must stay within reach_um of the
cell's (already placed) parent, of each child's requested site and of each tap pin it drives; an edge already longer than
reach_um may grow by at most OVER_SLACK_UM (OVER_LAST_UM when no site exists otherwise).  A cell with no candidate fails the build.

Sites are die-frame lower-left cell origins (what ctree.tcl place_inst places).
  clock_bay_legal.py snap PLAN TREE OUT [--bay-maps DIR] [--row-sites] [--reach-um 405] [--types T,..]
    the same function on an existing kit tree (tree of record): writes the moved tree, re-freezes its site digest
    (clock_reach.apply_moves) and prints the report; used to cut reservation rows from a frozen tree.
"""
import os
import time
import argparse
import collections
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clock_free_bays as FB

BODY = (1.62, 0.27)
SITE_X, ROW_Y = 0.054, 0.27
FIXED_SEP_UM = 31 * SITE_X   # 1.674 um: one body (1.62) plus one empty site; a coincident FIXED cell is stepped along its row by this
FIXED_SEP_STEPS = 12
MAX_MOVE_UM = float(os.environ.get("OT_CLOCK_BAY_MAX_MOVE_UM", "150"))   # DIE-S1-OTHERS 12-07: larger search by env, default unchanged
CHILD_MARGIN_UM = 5.0
OVER_SLACK_UM = 2.0          # an edge already longer than the reach may grow by no more than a legalisation jitter
OVER_LAST_UM = 12.0          # ... or this much when no site exists otherwise (counted: over_edge_cells_relaxed)


FAILED_SEARCH_UM = 3000.0     # search radius of the nearest-legal-bay distance reported for a cell that found none
FAILED_LIST_MAX = 400
# DIE-QC2 12-23: a cell whose own edges (parent, children, tap pins) leave no bay is placed TOGETHER with its neighbours; every cell
# has a time budget, a cell that exceeds it is reported with its reason instead of walking the whole search window
CELL_SECS = float(os.environ.get("OT_CLOCK_BAY_CELL_SECS", "0"))      # 0 = no per-cell budget (every die as before); die_trial --bay-cell-secs sets it
JOINT_SEARCH_UM = float(os.environ.get("OT_CLOCK_BAY_JOINT_UM", "80"))      # bays tried for the cell itself / for a moved neighbour
JOINT_CANDS = 200               # candidate places (1 um cells) of the cell tried in the joint step (nearest first)
JOINT_MOVE_UM = 60.0            # a placed neighbour may move at most this much further away than the reach allows the cell to be


class LegalError(ValueError):
    pass


class _Budget(Exception):
    """raised inside a search when the per-cell time budget is spent"""


class _Stop(Exception):
    """raised inside the joint search when its candidate count is spent"""


def _man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


class Parts:
    """partition lookup + die <-> type transforms of the cell body"""

    def __init__(self, P, bucket=100.0):
        self.P, self.b = P, bucket
        self.rect = {n: P.rect(n) for n in P.parts}
        self.idx = collections.defaultdict(list)
        for n, (a, b, c, d) in self.rect.items():
            for i in range(int(a // bucket), int(c // bucket) + 1):
                for j in range(int(b // bucket), int(d // bucket) + 1):
                    self.idx[i, j].append(n)
        self.flip, self.phase = {}, {}

    def at(self, x, y):
        cx, cy = x + BODY[0] / 2, y + BODY[1] / 2
        for n in self.idx.get((int(cx // self.b), int(cy // self.b)), ()):
            a, b, c, d = self.rect[n]
            if a <= cx < c and b <= cy < d:
                return n
        return None

    def flipped_y(self, n):
        if n not in self.flip:
            self.flip[n] = self.P.to_type(n, self.P.to_die(n, (0.0, 0.0)))[1] != 0.0 or \
                self.P.to_die(n, (0.0, 1.0))[1] < self.P.to_die(n, (0.0, 0.0))[1]
        return self.flip[n]

    def to_type_ll(self, n, x, y):
        a, b = self.P.to_type(n, (x, y)), self.P.to_type(n, (x + BODY[0], y + BODY[1]))
        return min(a[0], b[0]), min(a[1], b[1])

    def to_die_ll(self, n, u, v):
        a, b = self.P.to_die(n, (u, v)), self.P.to_die(n, (u + BODY[0], v + BODY[1]))
        return round(min(a[0], b[0]), 3), round(min(a[1], b[1]), 3)

    def inside(self, n, x, y):
        a, b, c, d = self.rect[n]
        return x >= a - 1e-6 and y >= b - 1e-6 and x + BODY[0] <= c + 1e-6 and y + BODY[1] <= d + 1e-6


class Occupied:
    def __init__(self, bucket=8.64, blocked=()):
        self.b, self.idx = bucket, collections.defaultdict(list)
        self.rects = collections.defaultdict(list)          # other die cells (x0, y0, x1, y1) no clock cell may overlap
        for r in blocked:
            for i in range(math.floor(r[0] / self.b), math.floor((r[2] - 1e-8) / self.b) + 1):
                for j in range(math.floor(r[1] / self.b), math.floor((r[3] - 1e-8) / self.b) + 1):
                    self.rects[i, j].append(tuple(r))

    def _keys(self, q):
        for i in range(math.floor(q[0] / self.b), math.floor((q[0] + BODY[0] - 1e-8) / self.b) + 1):
            for j in range(math.floor(q[1] / self.b), math.floor((q[1] + BODY[1] - 1e-8) / self.b) + 1):
                yield i, j

    def clear(self, q):
        for k in self._keys(q):
            if any(abs(q[0] - p[0]) < BODY[0] - 1e-6 and abs(q[1] - p[1]) < BODY[1] - 1e-6 for p in self.idx.get(k, ())):
                return False
            if any(q[0] < r[2] - 1e-6 and q[0] + BODY[0] > r[0] + 1e-6 and q[1] < r[3] - 1e-6 and q[1] + BODY[1] > r[1] + 1e-6
                   for r in self.rects.get(k, ())):
                return False
        return True

    def add(self, q):
        for k in self._keys(q):
            self.idx[k].append(q)

    def remove(self, q):
        for k in self._keys(q):
            try:
                self.idx[k].remove(q)
            except ValueError:
                pass


class BayNear:
    """bay-aware die clock sites for the tree BUILDER (die_trial --bay-dme): inside a mapped type a point counts as a site
    only when the map holds a bay of the matching row orientation within about `radius` cells of `cell_nm` of it, so
    merge points and repeaters are chosen (and balanced) where the final snap onto a bay is a few um at most"""

    def __init__(self, P, maps, cell_nm=1080, radius=2, max_um=MAX_MOVE_UM):
        self.P, self.maps, self.g, self.max_um = P, maps, cell_nm, max_um
        self.parts = Parts(P)
        self.cells = {}
        self.off = [(i, j) for i in range(-radius, radius + 1) for j in range(-radius, radius + 1) if abs(i) + abs(j) <= radius]

    def _cells(self, tn, orient):
        got = self.cells.get((tn, orient))
        if got is None:
            g, got = self.g, set()
            for y, (o, runs, _) in self.maps[tn].rows.items():
                if o == orient:
                    for a, b in runs:
                        got.update((i, y // g) for i in range(a // g, b // g + 1))
            self.cells[tn, orient] = got
        return got

    def _at(self, q):
        n = self.parts.at(*q)
        if n is None or self.P.parts[n]["type"] not in self.maps:
            return None
        u, v = self.parts.to_type_ll(n, *q)
        return n, self.P.parts[n]["type"], round(u * 1000), round(v * 1000), "FS" if self.parts.flipped_y(n) else "N"

    def near(self, q):
        at = self._at(q)
        if at is None:
            return True
        _, tn, u, v, o = at
        s, i, j = self._cells(tn, o), u // self.g, v // self.g
        return any((i + a, j + b) in s for a, b in self.off)

    def nearest(self, q, accept=None):
        """the nearest bay (die lower-left) of the mapped partition at q that accept(point) takes, else None"""
        at = self._at(q)
        if at is None:
            return None
        n, tn, u, v, o = at
        hit = self.maps[tn].nearest(u, v, orient=o, max_um=self.max_um,
                                    accept=None if accept is None else
                                    (lambda a, b: accept(self.parts.to_die_ll(n, a / 1000, b / 1000))))
        return None if hit is None else self.parts.to_die_ll(n, hit[0] / 1000, hit[1] / 1000)


class _Used:
    """the bays (type frame nm) already taken by any instance of one type"""

    def __init__(self, cell=20000):
        self.c, self.g, self.all = cell, collections.defaultdict(list), set()

    def add(self, p):
        if p not in self.all:
            self.all.add(p)
            self.g[p[0] // self.c, p[1] // self.c].append(p)

    def near(self, at, radius):
        r = int(radius // self.c) + 1
        i, j = at[0] // self.c, at[1] // self.c
        got = [p for a in range(i - r, i + r + 1) for b in range(j - r, j + r + 1) for p in self.g.get((a, b), ())
               if abs(p[0] - at[0]) + abs(p[1] - at[1]) <= radius]
        return sorted(got, key=lambda p: (abs(p[0] - at[0]) + abs(p[1] - at[1]), p))


def _row_phase(parts, n):
    """(die-y row parity, die-x site phase) of the row/polarity-legal positions inside partition n (cached)"""
    if n not in parts.phase:
        ox, oy = parts.rect[n][0], parts.rect[n][1]
        flip = parts.flipped_y(n)
        par = None
        for j in (0, 1):
            k = parts.to_type_ll(n, ox, oy + j * ROW_Y)[1] / ROW_Y
            if abs(k - round(k)) < 1e-4 and (round(k) % 2 == 1) == flip:
                par = j
                break
        if par is None:
            raise LegalError(f"{n}: outline is off the {ROW_Y} um row grid: no row-legal die clock site")
        r = parts.to_type_ll(n, ox, oy)[0] / SITE_X
        phase = 0.0 if abs(r - round(r)) < 1e-4 else (r - math.floor(r)) * SITE_X
        parts.phase[n] = (par, phase)
    return parts.phase[n]


def _row_grid_nearest(parts, n, target, accept, max_um, span=None, limits=()):
    """nearest die point with a row/polarity-legal type-frame position inside partition n"""
    ox, oy, right, top = parts.rect[n]
    par, phase = _row_phase(parts, n)
    pitch = 2 * ROW_Y
    base = oy + par * ROW_Y
    j0 = round((target[1] - base) / pitch)
    m0 = round((target[0] - ox - phase) / SITE_X)
    best, bd = None, max_um + 1e-9
    for t in range(0, int(max_um / pitch) + 3):
        if (t - 1) * pitch >= bd:
            break
        for j in ((j0,) if t == 0 else (j0 - t, j0 + t)):
            y = round(base + j * pitch, 3)
            dy = abs(y - target[1])
            if dy >= bd:
                continue
            if y < oy - 1e-6 or y + BODY[1] > top + 1e-6:
                continue
            # the x interval this row allows: inside the partition and inside every reach diamond (a row with none is
            # skipped at once, so an unsatisfiable cell does not walk the whole search window)
            lo_x, hi_x = ox, right - BODY[0]
            for (ex, ey), lim in limits:
                room = lim - abs(y - ey)
                lo_x, hi_x = max(lo_x, ex - room), min(hi_x, ex + room)
            if hi_x < lo_x - 1e-6:
                continue
            first = math.ceil((lo_x - ox - phase) / SITE_X - 1e-6)
            last = math.floor((hi_x - ox - phase) / SITE_X + 1e-6)
            if last < first:
                continue
            # one scan per direction from the target column; a forbidden rect is jumped over, not walked through
            start = min(max(m0, first), last + 1)
            for d_, m in ((1, start), (-1, start - 1)):
                while first <= m <= last:
                    q = (round(ox + phase + m * SITE_X, 3), y)
                    d = _man(q, target)
                    if d >= bd and (q[0] - target[0]) * d_ >= 0:
                        break
                    blocked = span(q) if span is not None else None
                    if blocked is not None:
                        lo, hi = blocked
                        jump = math.ceil((hi - ox - phase) / SITE_X - 1e-6) if d_ > 0 else math.floor((lo - ox - phase) / SITE_X + 1e-6)
                        m = max(m + 1, jump) if d_ > 0 else min(m - 1, jump)
                        continue
                    if d < bd and accept(q):
                        best, bd = q, d
                        break
                    m += d_
    return best


def body_rules(site):
    """(legal, bay_ok) die-geometry predicates on a cell lower-left from a die_trial SiteMap: a row-grid cell body keeps out
    of every forbidden rect (hard core + halo, keepout, PHY domain, ...); a bay cell only out of PHY domains / die-clock keepouts"""
    def hits(q):
        return [r for dx in (0.0, BODY[0] / 2, BODY[0]) for dy in (0.0, BODY[1]) for r in site.hits((q[0] + dx, q[1] + dy))]
    def legal(q):
        return not hits(q)

    def span(q):
        """the lower-left x interval (lo, hi) that the rects hit at q forbid on this row, or None: lets a row scan jump"""
        h = hits(q)
        return (min(r[0] for r in h) - BODY[0], max(r[2] for r in h)) if h else None
    legal.span = span
    return legal, (lambda q: not any(r[4] in ("phy", "keepout") for r in hits(q)))


def retcl(text, sites):
    """ctree.tcl with every place_inst moved to the tree's site"""
    def sub(m):
        xy = sites.get(m.group(2))
        return m.group(0) if xy is None else f"{m.group(1)}{xy[0]:.3f} {xy[1]:.3f}}}"
    return re.sub(r"(place_inst -name (\S+) -location \{)[^}]*\}", sub, text)


def coincident_origins(sites, nd=3):
    """{origin: [cells]} for every origin (rounded to 10^-nd um) that more than one cell of sites {cell: (x, y)} occupies: two cells at
    one origin are one stacked body (QC-TILE-G 12-11: 14 stacked origins of the QC kit tree = 11 tiles with 10-13 M1 shorts each)"""
    at = collections.defaultdict(list)
    for c, (x, y) in sites.items():
        at[round(x, nd), round(y, nd)].append(c)
    return {k: sorted(v) for k, v in at.items() if len(v) > 1}


def legalize(P, place, parent_of, tap_pins=None, maps=None, row_sites=False, reach_um=405.0, legal=None,
             max_move_um=MAX_MOVE_UM, types=None, bay_ok=None, reuse_um=0.0, bay_check=None, blocked=(), cell_secs=None, joint_=True):
    """place [(cell, x, y)] -> (place', report).  blocked [(x0, y0, x1, y1)] die rectangles of other die cells.  tap_pins {cell: [(x, y)]}; legal(point) optional extra die geometry rule
    for row-grid candidates (bay-map candidates are bound by the view's real occupancy instead); bay_ok(point) optional die rule
    that still binds bay candidates (PHY supply domain, die-clock keepouts)."""
    maps = maps or {}
    parts = Parts(P)
    xy = {c: (x, y) for c, x, y in place}
    want = dict(xy)
    kids = collections.defaultdict(list)
    for c, p in parent_of.items():
        if c in xy and p in xy:
            kids[p].append(c)
    occ = Occupied(blocked=blocked)
    home, rule = {}, {}
    fixed_sep = 0
    for c, x, y in place:
        n = parts.at(x, y)
        tn = P.parts[n]["type"] if n is not None else None
        if tn is not None and tn in maps and (types is None or tn in types):
            home[c], rule[c] = n, "bay"
        elif n is not None and row_sites and (types is None or tn in types):
            home[c], rule[c] = n, "row"
        else:
            rule[c] = "fixed"
            q0 = (x, y)
            if not occ.clear(q0):         # QC-TILE-G 12-11: a fixed cell is never moved by the legaliser, so a coincident triple of the
                for k in range(1, FIXED_SEP_STEPS + 1):       # tree (b/r/b of adjacent leaves) stayed ONE origin: step it along its row
                    for sgn in (1, -1):
                        q = (round(x + sgn * k * FIXED_SEP_UM, 3), y)
                        if occ.clear(q) and (legal is None or getattr(legal, "span", None) is not None or legal(q)) \
                                and (bay_ok is None or bay_ok(q)):
                            q0 = q
                            break
                    if q0 != (x, y):
                        break
                if q0 != (x, y):
                    xy[c] = q0
                    fixed_sep += 1
            occ.add(q0)
    order, seen = [], set()
    queue = collections.deque(c for c, _, _ in place if parent_of.get(c) not in xy)
    while queue:
        c = queue.popleft()
        if c in seen:
            continue
        seen.add(c)
        order.append(c)
        queue.extend(kids.get(c, ()))
    order += [c for c, _, _ in place if c not in seen]
    failed, moves, over_before, relaxed = [], collections.defaultdict(list), 0, 0
    used, reused = collections.defaultdict(_Used), 0
    cell_secs = CELL_SECS if cell_secs is None else cell_secs
    joint_n, timed_out, joint_moved = 0, 0, []
    placed = set()              # cells given a final bay; a neighbour of a cell the greedy pass cannot place is placed (or moved) with it
    sg = {}

    def affine(n):
        """die lower-left of a bay (u, v) um of partition n is (qx0 + sx * u, qy0 + sy * v), sx and sy = +-1; None when the
        partition is turned by 90 degrees (the prune below is then off, the search is the unbounded one)"""
        if n not in sg:
            o, ux, vy = parts.to_die_ll(n, 0.0, 0.0), parts.to_die_ll(n, 1.0, 0.0), parts.to_die_ll(n, 0.0, 1.0)
            sg[n] = (o[0], ux[0] - o[0], o[1], vy[1] - o[1]) if abs(ux[1] - o[1]) < 1e-6 and abs(vy[0] - o[0]) < 1e-6 else None
        return sg[n]

    def window_of(n, lim):
        """FB.BayMap.nearest window: for a bay row (type frame nm) the x interval (nm) inside every reach diamond of lim"""
        af = affine(n)
        if af is None or not lim:
            return None
        qx0, sx, qy0, sy = af

        def win(row_nm):
            qy = qy0 + sy * row_nm / 1000.0
            lo_q, hi_q = -1e18, 1e18
            for (ex, ey), m in lim:
                room = m - abs(qy - ey)
                if room < -1e-6:
                    return False
                lo_q, hi_q = max(lo_q, ex - room), min(hi_q, ex + room)
            if hi_q < lo_q - 1e-6:
                return False
            u0, u1 = ((lo_q - qx0) / sx, (hi_q - qx0) / sx) if sx > 0 else ((qx0 - hi_q), (qx0 - lo_q))
            return (math.floor(u0 * 1000) - 3, math.ceil(u1 * 1000) + 3)
        return win

    def edge_lim(c, nb_xy, want_nb):
        o = _man(want[c], want_nb)
        return reach_um if o <= reach_um else o + OVER_SLACK_UM

    def neighbours(c, pos):
        """[(kind, name or None, point, limit)] of the edges of cell c (partners at pos / fixed pins), limits as in the main pass"""
        out = []
        p_ = parent_of.get(c)
        if p_ in xy:
            out.append(("parent", p_, pos[p_], edge_lim(c, pos[p_], want[p_])))
        for k in kids.get(c, ()):
            out.append(("child", k, pos[k], edge_lim(c, pos[k], want[k])))
        for q_ in (tap_pins or {}).get(c, ()):
            out.append(("tap", None, q_, edge_lim(c, q_, q_)))
        return out

    def bay_ok_site(n, tn, a_, b_, extra=None):
        q_ = parts.to_die_ll(n, a_ / 1000, b_ / 1000)
        return q_ if (occ.clear(q_) and (bay_ok is None or bay_ok(q_)) and (bay_check is None or bay_check(tn, a_, b_))) else None

    def first_bay(v, around, vlim, dl):
        """the nearest bay to `around` that partition home[v] may give cell v: free (occupancy, body rules, bay check) and inside every
        reach diamond of vlim [(point, limit)]; (die lower-left, type nm (a, b)) or None"""
        n_ = home[v]
        tn_ = P.parts[n_]["type"]
        orient_ = "FS" if parts.flipped_y(n_) else "N"
        u_, v_ = parts.to_type_ll(n_, *around)

        def acc(a_, b_):
            if dl is not None and time.monotonic() > dl:
                raise _Budget()
            q_ = bay_ok_site(n_, tn_, a_, b_)
            return q_ is not None and all(_man(q_, pt) <= m + 1e-6 for pt, m in vlim)
        hit_ = maps[tn_].nearest(round(u_ * 1000), round(v_ * 1000), orient=orient_, max_um=JOINT_SEARCH_UM, accept=acc,
                                 window=window_of(n_, vlim))
        return None if hit_ is None else (parts.to_die_ll(n_, hit_[0] / 1000, hit_[1] / 1000), hit_)

    def undo(moved):
        """take back the moves of try_site: occupancy and positions as before"""
        for v, (old, (qv, _ab)) in moved.items():
            occ.remove(qv)
            if old is not None:
                occ.add(old)
            xy[v] = old if old is not None else want[v]

    def try_site(c, q_, edges, dl):
        """move the neighbours whose edge to c at q_ is too long (a neighbour not yet placed is placed now, at the bay that keeps all its
        edges); {v: (old site or None, (new site, type nm))} or None (nothing changed).  The moves are APPLIED (occupancy, xy)."""
        moved = {}
        for kind, v, pt, m in edges:
            if _man(q_, pt) <= m + 1e-6:
                continue
            if kind == "tap" or v in moved or rule.get(v) != "bay":
                break
            old = xy[v] if v in placed else None
            if old is not None:
                occ.remove(old)
            vlim = []
            for _k, nm, pt2, m2 in neighbours(v, xy):
                vlim.append((q_, m2) if nm == c else (pt2, m2))
            got_v = first_bay(v, old if old is not None else want[v], vlim, dl)
            if got_v is None:
                if old is not None:
                    occ.add(old)
                break
            occ.add(got_v[0])
            moved[v] = (old, got_v)
            xy[v] = got_v[0]                 # so that a second neighbour of c sees this one at its new place
        else:
            return moved
        undo(moved)
        return None

    def joint(c, dl):
        """place c with its neighbours: the nearest bays of c in order that are inside the reach of the neighbours that cannot move (taps,
        cells not yet placed, fixed cells) and within JOINT_MOVE_UM of the placed neighbours that can; for each, those placed neighbours
        whose edge is then too long move to a bay that keeps ALL of their own edges (c at the new place included).
        -> (die point of c, {neighbour: (old, (new, nm))}) or None"""
        n = home[c]
        tn = P.parts[n]["type"]
        edges = neighbours(c, xy)
        lim = [(pt, m if (kind == "tap" or rule.get(v) != "bay") else m + JOINT_MOVE_UM) for kind, v, pt, m in edges]
        orient_ = "FS" if parts.flipped_y(n) else "N"
        u_, v_ = parts.to_type_ll(n, *want[c])
        tried = set()

        def acc(a_, b_):
            if dl is not None and time.monotonic() > dl:
                raise _Budget()
            q_ = bay_ok_site(n, tn, a_, b_)
            if q_ is None or not all(_man(q_, pt) <= m + 1e-6 for pt, m in lim):
                return False
            key = (round(q_[0]), round(q_[1]))
            if key in tried:
                return False
            tried.add(key)
            if len(tried) > JOINT_CANDS:
                raise _Stop()
            mv = try_site(c, q_, edges, dl)
            if mv is None:
                return False
            undo(mv)            # DRY RUN: BayMap.nearest calls accept on several candidates and keeps the nearest one; a move made here
            return True         # for a candidate that is not kept would stay (found by PR-REVIEW-4 on #828: c2 moved twice)
        try:
            hit = maps[tn].nearest(round(u_ * 1000), round(v_ * 1000), orient=orient_, max_um=JOINT_SEARCH_UM, accept=acc,
                                   window=window_of(n, lim))
        except _Stop:
            return None
        if hit is None:
            return None
        q_ = parts.to_die_ll(n, hit[0] / 1000, hit[1] / 1000)
        mv = try_site(c, q_, edges, dl)         # the same moves again, now kept
        return None if mv is None else (q_, mv)

    for c in order:
        if rule[c] == "fixed" or c in placed:
            continue
        n, t = home[c], want[c]
        dl = None if not cell_secs else time.monotonic() + cell_secs
        ends = []                                       # (point, limit of the edge)
        p = parent_of.get(c)
        if p in xy:
            o = _man(want[c], want[p])
            ends.append((xy[p], reach_um if o <= reach_um else o + OVER_SLACK_UM, reach_um, o > reach_um))
        for k in kids.get(c, ()):
            o = _man(want[c], want[k])
            ends.append((xy[k], reach_um if o <= reach_um else o + OVER_SLACK_UM, reach_um - CHILD_MARGIN_UM, o > reach_um))
        for q in (tap_pins or {}).get(c, ()):
            o = _man(want[c], q)
            ends.append((q, reach_um if o <= reach_um else o + OVER_SLACK_UM, reach_um, o > reach_um))
        over_before += sum(1 for e in ends if e[3])
        got = None
        budget_hit = False
        # first keep CHILD_MARGIN_UM of slack for the children still to move; the last pass lets an edge that ALREADY exceeds
        # the reach grow further (coincident cells of a legacy tree must separate); an in-reach edge is never allowed over
        for tight, over in ((True, 0.0), (False, 0.0), (False, OVER_LAST_UM - OVER_SLACK_UM)):
            if over and not any(e[3] for e in ends):
                break
            lim = [(e[0], e[1] + over if e[3] else min(e[1], max(e[2], reach_um - CHILD_MARGIN_UM)) if tight else e[1])
                   for e in ends]

            def ok(q, lim=lim):
                return occ.clear(q) and all(_man(q, a) <= m + 1e-6 for a, m in lim)
            try:
                if rule[c] == "bay":
                    bm = maps[P.parts[n]["type"]]
                    u, v = parts.to_type_ll(n, *t)
                    orient = "FS" if parts.flipped_y(n) else "N"
                    tn = P.parts[n]["type"]
                    at = (round(u * 1000), round(v * 1000))

                    def take(a, b):
                        if dl is not None and time.monotonic() > dl:
                            raise _Budget()
                        q_ = parts.to_die_ll(n, a / 1000, b / 1000)
                        return ok(q_) and (bay_ok is None or bay_ok(q_)) and (bay_check is None or bay_check(tn, a, b))
                    hit = None
                    if reuse_um:           # a bay another instance already uses (bounds the union of bays of the type master)
                        for a, b in used[tn].near(at, reuse_um * 1000):
                            if bm.rows[b][0] == orient and take(a, b):
                                hit = (a, b)
                                break
                    shared = hit is not None
                    if hit is None:
                        hit = bm.nearest(*at, orient=orient, max_um=max_move_um, accept=take, window=window_of(n, lim))
                    got = None if hit is None else parts.to_die_ll(n, hit[0] / 1000, hit[1] / 1000)
                else:
                    span = getattr(legal, "span", None)
                    got = _row_grid_nearest(parts, n, t, lambda q: ok(q) and (legal is None or span is not None or legal(q)),
                                            max_move_um, span, lim)
            except _Budget:
                budget_hit, got = True, None
                break
            if got is not None:
                relaxed += bool(over)
                if rule[c] == "bay":
                    used[P.parts[n]["type"]].add(hit)
                    reused += shared
                break
        if got is None and joint_ and rule[c] == "bay" and not budget_hit:
            try:
                jr = joint(c, dl)
            except _Budget:
                jr, budget_hit = None, True
            if jr is not None:
                got, mv = jr
                joint_n += 1
                for v, (old, (qv, ab)) in mv.items():
                    placed.add(v)
                    moves["bay"].append(_man(qv, want[v]))
                    used[P.parts[home[v]]["type"]].add(ab)
                    joint_moved.append(v)
        if got is None:
            timed_out += budget_hit
            row = dict(cell=c, part=n, type=P.parts[n]["type"], rule=rule[c], at=list(t),
                       reason="time" if budget_hit else "reach")
            if rule[c] == "bay":
                # DIE-QC2 12-22: the distance to the nearest bay that takes this cell (reach and neighbours ignored), so the whole list says
                # how far each cell is from a legal bay, not only that it has none within max_move_um
                tn = P.parts[n]["type"]
                bm = maps[tn]
                orient = "FS" if parts.flipped_y(n) else "N"
                u, v = parts.to_type_ll(n, *t)
                at = (round(u * 1000), round(v * 1000))

                def free(a, b):         # the bay itself is usable (occupancy, body rules, bay check) whatever the reach to the neighbours
                    q_ = parts.to_die_ll(n, a / 1000, b / 1000)
                    return occ.clear(q_) and (bay_ok is None or bay_ok(q_)) and (bay_check is None or bay_check(tn, a, b))
                far = bm.nearest(*at, orient=orient, max_um=FAILED_SEARCH_UM, accept=free)
                row["nearest_legal_bay_um"] = None if far is None else round(_man(parts.to_die_ll(n, far[0] / 1000, far[1] / 1000), t), 1)
                if far is None:
                    row["reason"] = "no_bay" if not budget_hit else "time"
                else:
                    q_far = parts.to_die_ll(n, far[0] / 1000, far[1] / 1000)
                    # the edges of that bay with their excess over the limit: what blocks it
                    row["edges"] = [dict(kind=k_, to=nm_, len_um=round(_man(q_far, pt_), 1), limit_um=round(m_, 1),
                                         excess_um=round(_man(q_far, pt_) - m_, 1))
                                    for k_, nm_, pt_, m_ in neighbours(c, xy) if _man(q_far, pt_) > m_ + 1e-6]
                    row["bay_at"] = [round(q_far[0], 3), round(q_far[1], 3)]
                    if not row["edges"] and row["reason"] == "reach":
                        row["reason"] = "occupied_or_pruned"
            failed.append(row)
            occ.add(t)
            continue
        occ.add(got)
        xy[c] = got
        placed.add(c)
        moves[rule[c]].append(_man(got, t))
    if failed:
        e = LegalError(f"OT_CLOCK_BAY_LEGAL: {len(failed)} clock cells without a legal site within {max_move_um:g} um and the "
                       f"{reach_um:g} um reach; ALL (cell, type, at, nearest legal bay um or None beyond {FAILED_SEARCH_UM:g}): "
                       + "; ".join(f"{f['cell']} {f['type']} {f['at']} {f.get('nearest_legal_bay_um')}" for f in failed[:FAILED_LIST_MAX])
                       + (f"; ... {len(failed) - FAILED_LIST_MAX} more in LegalError.failed" if len(failed) > FAILED_LIST_MAX else ""))
        e.failed = failed
        raise e
    bad = final_check(P, parts, place, xy, want, parent_of, tap_pins, maps, rule, home, reach_um, blocked, row_sites)
    if bad:
        e = LegalError(f"OT_CLOCK_BAY_LEGAL: final check failed on {len(bad)} items (an edge over its limit, overlapping bodies, a cell off "
                       f"its bay / row / partition); first: {bad[:5]}")
        e.failed = bad
        raise e
    dup = coincident_origins({c: xy[c] for c, _, _ in place})
    if dup:
        raise LegalError(f"OT_CLOCK_BAY_LEGAL: {sum(len(v) - 1 for v in dup.values())} clock cells share an origin with another cell "
                         f"(stacked bodies, M1 shorts) in {len(dup)} places; first: {list(dup.items())[:3]}")
    longest, over = 0.0, 0
    for c, p in parent_of.items():
        if c in xy and p in xy:
            d = _man(xy[c], xy[p])
            longest = max(longest, d)
            over += d > reach_um + 1e-6
    for c, qs in (tap_pins or {}).items():
        for q in qs:
            if c in xy:
                d = _man(xy[c], q)
                longest = max(longest, d)
                over += d > reach_um + 1e-6

    def q(v):
        v = sorted(v)
        return dict(n=len(v), p50=round(v[len(v) // 2], 3), p95=round(v[int(.95 * (len(v) - 1))], 3), max=round(v[-1], 3),
                    moved=sum(1 for d in v if d > 1e-6)) if v else dict(n=0)
    rep = dict(schema="ot_clock_bay_legal/1", cells=len(place), fixed=sum(1 for r in rule.values() if r == "fixed"),
               bay=q(moves["bay"]), row=q(moves["row"]), reach_um=reach_um, worst_edge_um=round(longest, 3), edges_over=over,
               edge_ends_over_before=over_before, over_edge_cells_relaxed=relaxed, row_sites=bool(row_sites),
               reuse_um=reuse_um, bays_reused=reused, joint_cells=joint_n, joint_neighbours_moved=len(joint_moved), cells_timed_out=timed_out, fixed_separated=fixed_sep, blocked_die_cells=len(blocked), union_bays={t: len(u.all) for t, u in sorted(used.items())},
               maps={t: dict(path=str(m.path), sha256=(m.d.get("source") or {}).get("sha256")) for t, m in maps.items()})
    return [(c, *xy[c]) for c, _, _ in place], rep


def final_check(P, parts, place, xy, want, parent_of, tap_pins, maps, rule, home, reach_um, blocked, row_sites):
    """DIE-QC2 12-23 (PR-REVIEW-4 on #828): the answer is checked on its own, whatever path built it.  [] or rows
    dict(kind, ...): edge (parent / child / tap longer than reach, or longer than the requested length + OVER_LAST_UM when the request
    was already over the reach), body (two clock bodies or a body and a blocked die cell overlap), bay (a bay-rule cell not on a free bay of its
    map), partition (a cell moved out of its partition)."""
    bad = []
    lim = lambda o: reach_um if o <= reach_um else o + OVER_LAST_UM
    for c, p in parent_of.items():
        if c in xy and p in xy:
            d = _man(xy[c], xy[p])
            if d > lim(_man(want[c], want[p])) + 1e-6:
                bad.append(dict(kind="edge", cell=c, to=p, len_um=round(d, 1), limit_um=round(lim(_man(want[c], want[p])), 1)))
    for c, qs in (tap_pins or {}).items():
        for q_ in qs:
            if c in xy:
                d = _man(xy[c], q_)
                if d > lim(_man(want[c], q_)) + 1e-6:
                    bad.append(dict(kind="edge", cell=c, to="tap", len_um=round(d, 1), limit_um=round(lim(_man(want[c], q_)), 1)))
    occ = Occupied(blocked=blocked)
    for c, _, _ in place:                  # a fixed cell is never moved by the legaliser (the old shared-origin check covers it)
        if rule[c] == "fixed":
            occ.add(xy[c])
    for c, _, _ in place:
        if rule[c] == "fixed":
            continue
        if not occ.clear(xy[c]):
            bad.append(dict(kind="body", cell=c, at=list(xy[c])))
        occ.add(xy[c])
        if rule[c] == "bay":
            n = home[c]
            tn = P.parts[n]["type"]
            u, v = parts.to_type_ll(n, *xy[c])
            if parts.at(*xy[c]) != n:
                bad.append(dict(kind="partition", cell=c, at=list(xy[c]), want_part=n))
            elif not maps[tn].free(round(u * 1000), round(v * 1000)):
                bad.append(dict(kind="bay", cell=c, at=list(xy[c]), type=tn))
        elif rule[c] == "row" and parts.at(*xy[c]) != home[c]:
            bad.append(dict(kind="partition", cell=c, at=list(xy[c]), want_part=home[c]))
    return bad


def tree_tap_pins(tree):
    sites, buf, out = tree["sites"], tree.get("node_buf", {}), collections.defaultdict(list)
    for t in tree.get("taps", []):
        d = t.get("driver", buf.get(str(t["node"]), buf.get(t["node"])))
        par = f"q{t['node']}_{t['port']}"
        if par in sites:
            d = par
        out[d].append(tuple(t["xy"]))
    return dict(out)


def snap_tree(P, tree, maps=None, row_sites=True, reach_um=405.0, legal=None, types=None, bay_ok=None, reuse_um=0.0,
              bay_check=None):
    """legalise an existing kit tree in place -> (tree, report); node xy follows its buffer, the site digest is re-frozen"""
    import clock_reach
    place = [(c, xy[0], xy[1]) for c, xy in tree["sites"].items()]
    new, rep = legalize(P, place, tree["parent_of"], tree_tap_pins(tree), maps, row_sites, reach_um, legal, types=types,
                        bay_ok=bay_ok, reuse_um=reuse_um, bay_check=bay_check)
    moved = {c: [x, y] for c, x, y in new if [x, y] != list(tree["sites"][c])}
    if moved:
        clock_reach.apply_moves(tree, moved, "clock_bay_legal: row / free-bay legal sites")
    for i, c in tree.get("node_buf", {}).items():
        n = tree["nodes"].get(str(i))
        if n is not None and c in moved:
            n["x"], n["y"] = moved[c]
    tree.setdefault("meta", {}).update(site_origin="lower-left", bay_legal=rep)
    return tree, rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("snap")
    s.add_argument("plan")
    s.add_argument("tree")
    s.add_argument("out")
    s.add_argument("--bay-maps")
    s.add_argument("--row-sites", action="store_true")
    s.add_argument("--reach-um", type=float, default=405.0)
    s.add_argument("--types", help="only cells in these partition types")
    s.add_argument("--bay-reuse-um", type=float, default=0.0)
    s.add_argument("--ctree-tcl", nargs=2, metavar=("IN", "OUT"), help="also rewrite the kit ctree.tcl place_inst lines")
    a = ap.parse_args(argv)
    if Path(a.out).exists():
        raise SystemExit(f"{a.out} exists: never overwritten")
    import schema as S
    P = S.Plan(S.load(a.plan), Path(a.plan))
    tree = json.loads(Path(a.tree).read_text())
    import die_trial as D
    legal, bay_ok = body_rules(D.SiteMap(P))
    tree, rep = snap_tree(P, tree, FB.load_maps(a.bay_maps) if a.bay_maps else None, a.row_sites, a.reach_um, legal=legal,
                          types=set(a.types.split(",")) if a.types else None, bay_ok=bay_ok, reuse_um=a.bay_reuse_um)
    Path(a.out).write_text(json.dumps(tree) + "\n")
    if a.ctree_tcl:
        with open(a.ctree_tcl[1], "x") as fh:
            fh.write(retcl(Path(a.ctree_tcl[0]).read_text(), tree["sites"]))
    print(json.dumps({k: v for k, v in rep.items() if k != "maps"}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
