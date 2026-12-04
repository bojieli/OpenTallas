#!/usr/bin/env python3
"""demand.py -- routing demand of one block BEFORE any place and route (DIECOMP T4). Stdlib only. An estimator, not a gate.

One model, one parameter set (P below), no per-type tuning:
  capacity  per tile and direction: routing tracks of M2..M8 (the case's track grids) minus PG straps (uniform area share per
            layer) minus hard-macro OBS (per layer area share over the macro footprint), times grt_derate (GRT's own
            "Resource" column over the PG-subtracted track capacity). Overflow = sum over tiles of max(0, demand - ceiling*cap),
            in GRT units (track x gcell edge).
  demand    every signal/clock net -> rectilinear spanning tree -> 2-pin segments; each segment spread over its L and Z
            patterns (half horizontal-vertical-horizontal, half vertical-horizontal-vertical, jog position uniform).
            Optional rebalance passes: each segment longer than a tile picks the cheapest of its own L/Z/short-detour
            patterns against the current map (pattern selection inside a bounded window; no maze search).
  place     --place own: std cells are placed here (macros and ports fixed): connectivity clustering, quadratic solve,
            bisection spreading of over-full regions to place_density. --place db: use the positions in the case (a placed
            database; this separates demand-model error from placement error).
  cuts      every cut_step um in both directions: crossing demand vs ceiling*capacity, and the outline growth that would
            bring the cut (and each hot region) under the ceiling.

Case input (text, optionally gzip), written by odb_dump.py or by hand / by a plan front end:
  DIE x0 y0 x1 y1 | TRK layer H|V n_tracks | PG layer um2 | OBS master layer um2 | MAS id name w h is_macro
  INS master_id llx lly urx ury status(2 = plan seat: fixed) | PIN name x y | NET C|S pin... (pin = i<ins index> | p<x>,<y>[,ins]) [*bits]

BACK-TEST (2026-12-03, backtest.py / backtest_table.py; headline = rebal map, passes 3, overflow read at sweep["1.0"]):
  NOT TRUSTED FOR SIZING in any mode.  34 S81 leaf kits with measured GRT:
  --place db  (post-CTS positions)  Spearman 0.74; fail(>=1000)/clean TP/FN/FP/TN 23/3/3/5 (holdout 18 kits 12/3/2/1);
              total within 1.5x on 3/26 (median 2.9x high); 94 % (mean) of measured overflow inside the top 1 % tiles.
  --place own (no P&R)              Spearman 0.04 at the headline setting (best of any setting 0.49); location 0.3.
  plan seats fixed + own placer     Spearman 0.48 (best 0.59); location 0.3.
  db blurred to 25 / 50 / 100 um    Spearman 0.78 / 0.59 / 0.45; totals 30x / 127x / 413x high.
  Use it only to LOCATE hot spots of an already placed database.

  demand.py CASE [--place db|own] [--passes N] [--json OUT] [--map OUT.tsv.gz] [--congestion congestion.rpt]
"""
import argparse
import glob
import gzip
import json
import math
import os
import random
import re
import sys
import time

P = dict(
    tile_um=5.7,          # demand tile (10 GRT gcells)
    gcell_um=0.57,        # GRT gcell (congestion.rpt bbox), unit of demand and overflow
    layers=("M2", "M3", "M4", "M5", "M6", "M7", "M8"),
    # usable share per layer of (tracks - PG straps - macro OBS): GRT's own "Resource" column over that quantity, constant to
    # about 1 % across 6 S81 leaf kits of the ORFS asap7 flow (M2 0.53 M3 0.54 M4/M5 0.58 M6 0.46-0.55 M7 0.616 M8 0.648).
    # A property of the routing flow (layer adjustments), not of a type; re-read it from one GRT log when the flow changes.
    derate="M2:0.53,M3:0.54,M4:0.575,M5:0.58,M6:0.53,M7:0.616,M8:0.648",
    ceiling=0.80,         # utilisation ceiling a tile may reach before it counts as overflow
    max_fanout=200,       # larger nets are buffered by the flow; skipped here
    passes=3,             # rebalance passes over multi-tile segments
    detour_tiles=3,       # how far outside its box a rebalanced segment may go
    place_density=0.25,   # PLACE_DENSITY of the S81 kits; bins above it are spread
    cluster_cells=24,     # cells per placement cluster
    place_iters=24,
    sweeps=12,
    anchor0=0.02,         # pseudo-anchor weight per spreading iteration (grows linearly)
    bin_um=17.1,          # spreading bin
    cut_step_um=20.0,
    coarse_um=0.0,        # --place db only, > 0: std cells are blurred to a random point of their coarse_um bin (plan seats and
                          # macros stay): measures how accurate a placement the demand model needs
    seed=1,
)


def opn(path, mode="rt"):
    return gzip.open(path, mode) if str(path).endswith(".gz") else open(path, mode)


class Case:
    def __init__(self, path):
        self.trk, self.pg, self.obs, self.mas, self.ins, self.nets = {}, {}, {}, [], [], []
        self.die = None
        with opn(path) as f:
            for line in f:
                a = line.split()
                if not a:
                    continue
                k = a[0]
                if k == "NET":
                    bits = 1
                    if a[-1].startswith("*"):
                        bits = int(a.pop()[1:])
                    pins = []
                    for t in a[2:]:
                        if t[0] == "i":
                            pins.append(int(t[1:]))
                        else:
                            v = t[1:].split(",")
                            pins.append((float(v[0]), float(v[1])))
                    self.nets.append((a[1], pins, bits))
                elif k == "INS":
                    self.ins.append((int(a[1]), float(a[2]), float(a[3]), float(a[4]), float(a[5]), int(a[6]) if len(a) > 6 else 1))
                elif k == "MAS":
                    self.mas.append((a[2], float(a[3]), float(a[4]), int(a[5])))
                elif k == "OBS":
                    self.obs.setdefault(a[1], {})[a[2]] = float(a[3])
                elif k == "TRK":
                    self.trk[a[1]] = (a[2], int(a[3]))
                elif k == "PG":
                    self.pg[a[1]] = float(a[2])
                elif k == "DIE":
                    self.die = tuple(map(float, a[1:5]))
        self.macros = [(self.mas[m][0], x0, y0, x1, y1) for m, x0, y0, x1, y1, _ in self.ins if self.mas[m][3]]


def lef_obs(case, paths):
    """replace the case's OBS shares by the track-blocked union of each master's LEF OBS: a track is blocked where an
    OBS rect lies within half a pitch of it; overlapping rects count once"""
    x0, y0, x1, y1 = case.die
    pitch = {ly: ((y1 - y0) if d == "H" else (x1 - x0)) / n for ly, (d, n) in case.trk.items() if n}
    names = {m[0] for m in case.mas if m[3]}
    done = 0
    for path in paths:
        mac = size = layer = None
        inobs = False
        rects = {}
        for line in opn(path):
            a = line.split()
            if not a:
                continue
            if a[0] == "MACRO":
                mac, rects, inobs = a[1], {}, False
            elif mac not in names:
                continue
            elif a[0] == "SIZE":
                size = (float(a[1]), float(a[3]))
            elif a[0] == "OBS":
                inobs = True
            elif inobs and a[0] == "LAYER":
                layer = a[1]
            elif inobs and a[0] == "RECT":
                v = [float(q) for q in a[1:] if q not in (";", "MASK")][-4:]
                rects.setdefault(layer, []).append(v)
            elif a[0] == "END" and len(a) > 1 and a[1] == mac:
                w, h = size
                out = {}
                for ly, rr in rects.items():
                    if ly not in pitch or ly not in case.trk:
                        continue
                    hor = case.trk[ly][0] == "H"
                    pt = pitch[ly]
                    cross, along = (h, w) if hor else (w, h)
                    n = max(1, int(cross / pt))
                    tr = [[] for _ in range(n)]
                    for rx0, ry0, rx1, ry1 in rr:
                        c0, c1, a0, a1 = (ry0, ry1, rx0, rx1) if hor else (rx0, rx1, ry0, ry1)
                        for k in range(max(0, int((c0 - pt) / pt)), min(n, int((c1 + pt) / pt) + 1)):
                            y = (k + 0.5) * pt
                            if c0 - pt / 2 < y < c1 + pt / 2:
                                tr[k].append((max(0.0, a0), min(along, a1)))
                    tot = 0.0
                    for iv in tr:
                        iv.sort()
                        end = 0.0
                        for s0, s1 in iv:
                            if s1 > end:
                                tot += s1 - max(s0, end)
                                end = s1
                    out[ly] = tot / (n * along) * w * h
                case.obs[mac] = out
                done += 1
                mac = None
    return done


class Grid:
    def __init__(self, case, p):
        self.p = p
        x0, y0, x1, y1 = case.die
        self.x0, self.y0, self.W, self.H = x0, y0, x1 - x0, y1 - y0
        T = p["tile_um"]
        self.T = T
        self.nx, self.ny = int(math.ceil(self.W / T)), int(math.ceil(self.H / T))
        self.cap = self.capacity(case)

    def capacity(self, case):
        p, T, g = self.p, self.T, self.p["gcell_um"]
        area = self.W * self.H
        derate = {kv.split(":")[0]: float(kv.split(":")[1]) for kv in p["derate"].split(",")}
        per = {}     # layer -> (dir, usable tracks per um of cross-section after PG and derate)
        for ly in p["layers"]:
            if ly not in case.trk:
                continue
            d, n = case.trk[ly]
            tpu = n / (self.H if d == "H" else self.W)
            pg = min(0.9, case.pg.get(ly, 0.0) / area)
            per[ly] = (d, tpu * (1.0 - pg) * derate.get(ly, 0.55))
        self.per = per
        cap = {}
        for d in "HV":
            base = sum(t for dd, t in per.values() if dd == d) * T * T / g
            cap[d] = [base] * (self.nx * self.ny)
        for name, x0, y0, x1, y1 in case.macros:
            a = (x1 - x0) * (y1 - y0)
            ob = case.obs.get(name, {})
            lost = {d: sum(t * min(1.0, ob.get(ly, 0.0) / a) for ly, (dd, t) in per.items() if dd == d) for d in "HV"}
            for i, j, ov in self.overlap(x0, y0, x1, y1):
                for d in "HV":
                    cap[d][j * self.nx + i] -= lost[d] * ov / g
        for d in "HV":
            cap[d] = [max(0.0, c) for c in cap[d]]
        return cap

    def overlap(self, x0, y0, x1, y1):
        T = self.T
        x0, x1, y0, y1 = x0 - self.x0, x1 - self.x0, y0 - self.y0, y1 - self.y0
        for j in range(max(0, int(y0 // T)), min(self.ny, int(y1 // T) + 1)):
            oy = min(y1, (j + 1) * T) - max(y0, j * T)
            if oy <= 0:
                continue
            for i in range(max(0, int(x0 // T)), min(self.nx, int(x1 // T) + 1)):
                ox = min(x1, (i + 1) * T) - max(x0, i * T)
                if ox > 0:
                    yield i, j, ox * oy


# ------------------------------------------------------------------ nets -> segments
def tree(pts):
    n = len(pts)
    if n == 2:
        return [(pts[0], pts[1])]
    if n == 3:
        xs, ys = sorted(q[0] for q in pts), sorted(q[1] for q in pts)
        m = (xs[1], ys[1])
        return [(q, m) for q in pts if q != m]
    rest = list(range(1, n))
    dist = [abs(pts[i][0] - pts[0][0]) + abs(pts[i][1] - pts[0][1]) for i in range(n)]
    near = [0] * n
    out = []
    while rest:
        k = min(rest, key=dist.__getitem__)
        rest.remove(k)
        out.append((pts[near[k]], pts[k]))
        kx, ky = pts[k]
        for i in rest:
            d = abs(pts[i][0] - kx) + abs(pts[i][1] - ky)
            if d < dist[i]:
                dist[i], near[i] = d, k
    return out


def segments(case, pos, p):
    segs, skipped = [], 0
    for _, pins, bits in case.nets:
        if len(pins) > p["max_fanout"]:
            skipped += 1
            continue
        pts = list({(pos[q] if isinstance(q, int) else q) for q in pins})
        if len(pts) < 2:
            continue
        for a, b in tree(pts):
            segs.append((a, b, bits))
    return segs, skipped


# ------------------------------------------------------------------ demand
class Demand:
    def __init__(self, G):
        self.G = G
        n = G.nx * G.ny
        self.h, self.v = [0.0] * n, [0.0] * n
        self.dh = [0.0] * ((G.nx + 1) * (G.ny + 1))   # 2-D difference arrays for uniformly spread jogs
        self.dv = [0.0] * ((G.nx + 1) * (G.ny + 1))

    def cells(self, a, b):
        """[(tile index, length inside)] of the interval a..b along one axis (tile units of um)"""
        T = self.G.T
        if a > b:
            a, b = b, a
        i0, i1 = int(a // T), int(b // T)
        if i0 == i1:
            return [(i0, b - a)]
        out = [(i0, (i0 + 1) * T - a)]
        out.extend((i, T) for i in range(i0 + 1, i1))
        out.append((i1, b - i1 * T))
        return out

    def hline(self, y, xa, xb, w):
        G = self.G
        j = min(G.ny - 1, int(y // G.T))
        k = j * G.nx
        for i, l in self.cells(xa, xb):
            self.h[k + min(i, G.nx - 1)] += l * w

    def vline(self, x, ya, yb, w):
        G = self.G
        i = min(G.nx - 1, int(x // G.T))
        for j, l in self.cells(ya, yb):
            self.v[min(j, G.ny - 1) * G.nx + i] += l * w

    def rect(self, d, i0, i1, j0, j1, val):
        W = self.G.nx + 1
        d[j0 * W + i0] += val
        d[j0 * W + i1 + 1] -= val
        d[(j1 + 1) * W + i0] -= val
        d[(j1 + 1) * W + i1 + 1] += val

    def spread(self, a, b, bits):
        """L/Z spread of one 2-pin segment; coordinates relative to the die origin"""
        G, T = self.G, self.G.T
        (xa, ya), (xb, yb) = a, b
        ia, ib = sorted((min(G.nx - 1, int(xa // T)), min(G.nx - 1, int(xb // T))))
        ja, jb = sorted((min(G.ny - 1, int(ya // T)), min(G.ny - 1, int(yb // T))))
        if ia == ib or ja == jb:                       # straight at tile resolution: one L each way
            self.hline(ya, xa, xb, bits / 2.0)
            self.hline(yb, xa, xb, bits / 2.0)
            self.vline(xa, ya, yb, bits / 2.0)
            self.vline(xb, ya, yb, bits / 2.0)
            return
        # H-V-H: jog column uniform in x; the leg in row ya covers xa..jog, the leg in row yb jog..xb
        span = abs(xb - xa)
        for y, near in ((ya, xa), (yb, xb)):
            far = xb if near == xa else xa
            j = min(G.ny - 1, int(y // T))
            lo = min(near, far)
            pos = lo
            for i, l in self.cells(xa, xb):
                mid = pos + l / 2.0
                frac = 1.0 - abs(mid - near) / span    # probability the jog lies beyond this point
                self.h[j * G.nx + min(i, G.nx - 1)] += l * frac * bits / 2.0
                pos += l
        self.rect(self.dv, ia, ib, ja, jb, abs(yb - ya) / (jb - ja + 1) / (ib - ia + 1) * bits / 2.0)
        # V-H-V
        span = abs(yb - ya)
        for x, near in ((xa, ya), (xb, yb)):
            i = min(G.nx - 1, int(x // T))
            pos = min(ya, yb)
            for j, l in self.cells(ya, yb):
                mid = pos + l / 2.0
                frac = 1.0 - abs(mid - near) / span
                self.v[min(j, G.ny - 1) * G.nx + i] += l * frac * bits / 2.0
                pos += l
        self.rect(self.dh, ia, ib, ja, jb, span and abs(xb - xa) / (ia - ib - 1) * -1.0 / (jb - ja + 1) * bits / 2.0)

    def finish(self):
        """um -> gcell-edge units, difference arrays folded in"""
        G = self.G
        for lin, d in ((self.h, self.dh), (self.v, self.dv)):
            W = G.nx + 1
            col = [0.0] * W
            for j in range(G.ny):
                run = 0.0
                for i in range(G.nx):
                    col[i] += d[j * W + i]
                    run += col[i]
                    lin[j * G.nx + i] += run
        g = G.p["gcell_um"]
        self.h = [x / g for x in self.h]
        self.v = [x / g for x in self.v]
        return self


def overflow(G, h, v):
    c = G.p["ceiling"]
    oh = [max(0.0, d - c * k) for d, k in zip(h, G.cap["H"])]
    ov = [max(0.0, d - c * k) for d, k in zip(v, G.cap["V"])]
    return oh, ov


# ------------------------------------------------------------------ rebalance (pattern selection)
def rebalance(G, segs, p, passes):
    """each segment starts on one L; multi-tile segments are re-chosen among L, Z and short detours against the live map"""
    T, nx, ny, g = G.T, G.nx, G.ny, p["gcell_um"]
    c = p["ceiling"]
    capH = [max(1e-6, c * k) for k in G.cap["H"]]
    capV = [max(1e-6, c * k) for k in G.cap["V"]]
    h, v = [0.0] * (nx * ny), [0.0] * (nx * ny)
    long_, rng = [], random.Random(p["seed"])
    per = T / g

    def path(i0, j0, i1, j1, kind, k):
        # kind 0: H-V-H with jog column k; 1: V-H-V with jog row k; returns (h tiles, v tiles) with tile-centre weights
        hs, vs = [], []

        def hrun(j, a, b):
            if a == b:
                return
            lo, hi = (a, b) if a < b else (b, a)
            base = j * nx
            hs.append((base + lo, 0.5))
            hs.extend((base + i, 1.0) for i in range(lo + 1, hi))
            hs.append((base + hi, 0.5))

        def vrun(i, a, b):
            if a == b:
                return
            lo, hi = (a, b) if a < b else (b, a)
            vs.append((lo * nx + i, 0.5))
            vs.extend((j * nx + i, 1.0) for j in range(lo + 1, hi))
            vs.append((hi * nx + i, 0.5))

        if kind == 0:
            hrun(j0, i0, k)
            vrun(k, j0, j1)
            hrun(j1, k, i1)
        else:
            vrun(i0, j0, k)
            hrun(k, i0, i1)
            vrun(i1, k, j1)
        return hs, vs

    def apply(pt, w):
        for t, f in pt[0]:
            h[t] += f * w
        for t, f in pt[1]:
            v[t] += f * w

    def cost(pt, w, hist_h, hist_v):
        s = 0.0
        for arr, cap, hist, run in ((h, capH, hist_h, pt[0]), (v, capV, hist_v, pt[1])):
            for t, f in run:
                u = (arr[t] + f * w) / cap[t]
                s += f * (1.0 + (20.0 * (u - 0.9) if u > 0.9 else 0.0) + hist[t])
        return s

    for a, b, bits in segs:
        i0, j0 = min(nx - 1, int(a[0] // T)), min(ny - 1, int(a[1] // T))
        i1, j1 = min(nx - 1, int(b[0] // T)), min(ny - 1, int(b[1] // T))
        if i0 == i1 and j0 == j1:
            k = j0 * nx + i0
            h[k] += abs(a[0] - b[0]) / g * bits
            v[k] += abs(a[1] - b[1]) / g * bits
            continue
        # sub-tile remainder of the length stays at the end tiles so that wirelength is exact
        rx = abs(a[0] - b[0]) / g - abs(i1 - i0) * per
        ry = abs(a[1] - b[1]) / g - abs(j1 - j0) * per
        h[j0 * nx + i0] = max(0.0, h[j0 * nx + i0] + rx * bits)
        v[j1 * nx + i1] = max(0.0, v[j1 * nx + i1] + ry * bits)
        w = per * bits
        pt = path(i0, j0, i1, j1, 0, i1 if rng.random() < 0.5 else i0)
        apply(pt, w)
        long_.append([i0, j0, i1, j1, w, pt])
    hh, hv = [0.0] * (nx * ny), [0.0] * (nx * ny)
    trace = []
    D = p["detour_tiles"]
    for it in range(passes):
        moved = 0
        for s in long_:
            i0, j0, i1, j1, w, pt = s
            if it and not (any(h[t] > capH[t] for t, _ in pt[0]) or any(v[t] > capV[t] for t, _ in pt[1])):
                continue
            apply(pt, -w)
            best, bp = cost(pt, w, hh, hv), pt
            lo, hi = min(i0, i1), max(i0, i1)
            lj, hj = min(j0, j1), max(j0, j1)
            cands = set()
            for kind, a_, b_, n_ in ((0, lo, hi, nx), (1, lj, hj, ny)):
                step = max(1, (b_ - a_) // 6)
                for k in list(range(a_, b_ + 1, step)) + [a_, b_] + [a_ - D, a_ - 1, b_ + 1, b_ + D]:
                    if 0 <= k < n_:
                        cands.add((kind, k))
            for kind, k in sorted(cands):
                q = path(i0, j0, i1, j1, kind, k)
                z = cost(q, w, hh, hv)
                if z < best - 1e-9:
                    best, bp = z, q
            apply(bp, w)
            if bp is not pt:
                s[5] = bp
                moved += 1
        for arr, cap, hist in ((h, capH, hh), (v, capV, hv)):
            for t in range(nx * ny):
                if arr[t] > cap[t]:
                    hist[t] += 1.0
        oh, ov = overflow(G, h, v)
        trace.append((moved, round(sum(oh) + sum(ov))))
        print("  pass %d moved %d overflow %d" % (it + 1, moved, trace[-1][1]), file=sys.stderr)
    return h, v, trace


# ------------------------------------------------------------------ own placement
def place(case, G, p):
    """std cells placed from connectivity with macros and ports fixed; returns {ins index: (x, y)} (die-relative)"""
    rng = random.Random(p["seed"])
    x0, y0 = G.x0, G.y0
    used = {q for _, pins, _b in case.nets for q in pins if isinstance(q, int)}
    seat = {i for i in used if case.ins[i][5] == 2}                       # plan-seated cells stay where the plan puts them
    mov = sorted(i for i in used if not case.mas[case.ins[i][0]][3] and i not in seat)      # tap / fill cells carry no net
    area = {i: case.mas[case.ins[i][0]][1] * case.mas[case.ins[i][0]][2] for i in mov}
    nets = []
    adj = {}
    for _, pins, bits in case.nets:
        if len(pins) > p["max_fanout"]:
            continue
        ids = [q for q in pins if isinstance(q, int) and not case.mas[case.ins[q][0]][3] and q not in seat]
        fx = [(q[0] - x0, q[1] - y0) for q in pins if not isinstance(q, int)]
        fx += [((case.ins[q][1] + case.ins[q][3]) / 2 - x0, (case.ins[q][2] + case.ins[q][4]) / 2 - y0) for q in pins if isinstance(q, int) and q in seat]
        nets.append((ids, fx, bits))
        if 2 <= len(ids) <= 6:
            w = bits / (len(ids) - 1.0)
            for a in ids:
                d = adj.setdefault(a, {})
                for b in ids:
                    if a != b:
                        d[b] = d.get(b, 0.0) + w
    # clustering: repeated heavy-edge matching until the mean cluster holds cluster_cells cells
    cl = {i: i for i in adj}
    size = {i: 1 for i in adj}
    cur = adj
    while cur and len(adj) / max(1, len(cur)) < p["cluster_cells"]:
        order = list(cur)
        rng.shuffle(order)
        order.sort(key=lambda a: size[a])
        merge, done = {}, set()
        for a in order:
            if a in done:
                continue
            best, bs = None, 0.0
            for b, w in cur[a].items():
                if b not in done and size[a] + size[b] <= p["cluster_cells"] * 2:
                    s = w / (size[a] * size[b])
                    if s > bs:
                        best, bs = b, s
            done.add(a)
            if best is not None:
                done.add(best)
                merge[best] = a
        if len(merge) < 0.02 * len(cur):
            break
        for b, a in merge.items():
            size[a] += size.pop(b)
        new = {}
        for a, d in cur.items():
            ra = merge.get(a, a)
            nd = new.setdefault(ra, {})
            for b, w in d.items():
                rb = merge.get(b, b)
                if rb != ra:
                    nd[rb] = nd.get(rb, 0.0) + w
        cur = new
        for i in cl:
            cl[i] = merge.get(cl[i], cl[i])
    idx = {}
    cid = {}
    for i in mov:
        r = cl.get(i, i)
        cid[i] = idx.setdefault(r, len(idx))
    n = len(idx)
    carea = [0.0] * n
    for i in mov:
        carea[cid[i]] += area[i]
    cnets = []
    pinsof = [[] for _ in range(n)]
    for ids, fx, bits in nets:
        cs = list({cid[i] for i in ids})
        k = len(cs) + len(fx)
        if k < 2 or not cs:
            continue
        w = bits * 2.0 / k
        e = len(cnets)
        cnets.append((cs, sum(q[0] for q in fx), sum(q[1] for q in fx), len(fx), w, k))
        for c in cs:
            pinsof[c].append(e)
    W, H = G.W, G.H
    X = [W / 2 + rng.uniform(-1, 1) for _ in range(n)]
    Y = [H / 2 + rng.uniform(-1, 1) for _ in range(n)]
    # initial positions: breadth-first from the fixed pins
    SX = [fsx + sum(X[c] for c in cs) for cs, fsx, fsy, nf, w, k in cnets]
    SY = [fsy + sum(Y[c] for c in cs) for cs, fsx, fsy, nf, w, k in cnets]
    seen = [False] * n
    front = []
    for c in range(n):
        s = [0.0, 0.0, 0]
        for e in pinsof[c]:
            cs, fsx, fsy, nf, w, k = cnets[e]
            if nf:
                s[0] += fsx
                s[1] += fsy
                s[2] += nf
        if s[2]:
            X[c], Y[c], seen[c] = s[0] / s[2], s[1] / s[2], True
            front.append(c)
    while front:
        nxt = []
        for c in front:
            for e in pinsof[c]:
                for d in cnets[e][0]:
                    if not seen[d]:
                        X[d], Y[d], seen[d] = X[c] + rng.uniform(-1, 1), Y[c] + rng.uniform(-1, 1), True
                        nxt.append(d)
        front = nxt
    AX, AY = list(X), list(Y)
    # spreading bins: free area
    B = p["bin_um"]
    bx, by = int(math.ceil(W / B)), int(math.ceil(H / B))
    free = [[max(0.0, min(B, W - i * B)) * max(0.0, min(B, H - j * B)) for i in range(bx)] for j in range(by)]
    for _, mx0, my0, mx1, my1 in case.macros:
        mx0, my0, mx1, my1 = mx0 - x0 - 1.0, my0 - y0 - 1.0, mx1 - x0 + 1.0, my1 - y0 + 1.0
        for j in range(max(0, int(my0 // B)), min(by, int(my1 // B) + 1)):
            for i in range(max(0, int(mx0 // B)), min(bx, int(mx1 // B) + 1)):
                ov = max(0.0, min(mx1, (i + 1) * B) - max(mx0, i * B)) * max(0.0, min(my1, (j + 1) * B) - max(my0, j * B))
                free[j][i] = max(0.0, free[j][i] - ov)
    cap = [[f * p["place_density"] for f in row] for row in free]
    total_need = sum(carea) / max(1e-9, sum(map(sum, cap)))
    if total_need > 0.95:
        cap = [[c * total_need / 0.95 for c in row] for row in cap]

    def solve(alpha, sweeps):
        SX = [fsx + sum(X[c] for c in cs) for cs, fsx, fsy, nf, w, k in cnets]
        SY = [fsy + sum(Y[c] for c in cs) for cs, fsx, fsy, nf, w, k in cnets]
        for _ in range(sweeps):
            for c in range(n):
                num_x = num_y = den = 0.0
                ox, oy = X[c], Y[c]
                for e in pinsof[c]:
                    _, _, _, _, w, k = cnets[e]
                    # bound-to-bound-like: linearised weight by the distance to the net centroid
                    dx, dy = SX[e] / k, SY[e] / k
                    lw = w / (1.0 + (abs(dx - ox) + abs(dy - oy)) / 10.0)
                    num_x += lw * (SX[e] - ox) / (k - 1)
                    num_y += lw * (SY[e] - oy) / (k - 1)
                    den += lw
                a = alpha * (den if den else 1.0)
                if den + a <= 0:
                    continue
                nx_ = (num_x + a * AX[c]) / (den + a)
                ny_ = (num_y + a * AY[c]) / (den + a)
                nx_ = ox + 1.6 * (nx_ - ox)
                ny_ = oy + 1.6 * (ny_ - oy)
                nx_ = min(W - 0.1, max(0.1, nx_))
                ny_ = min(H - 0.1, max(0.1, ny_))
                for e in pinsof[c]:
                    SX[e] += nx_ - ox
                    SY[e] += ny_ - oy
                X[c], Y[c] = nx_, ny_

    def bisect(cells, i0, i1, j0, j1, out):
        if not cells:
            return
        if (i1 - i0 == 1 and j1 - j0 == 1) or len(cells) == 1:
            x_lo, x_hi, y_lo, y_hi = i0 * B, min(W, i1 * B), j0 * B, min(H, j1 * B)
            xs = sorted(cells, key=X.__getitem__)
            ys = sorted(cells, key=Y.__getitem__)
            m = len(cells)
            for r, c in enumerate(xs):
                out[c] = [x_lo + (r + 0.5) / m * (x_hi - x_lo), 0.0]
            for r, c in enumerate(ys):
                out[c][1] = y_lo + (r + 0.5) / m * (y_hi - y_lo)
            return
        horiz = (i1 - i0) >= (j1 - j0)
        if horiz:
            weights = [sum(cap[j][i] for j in range(j0, j1)) for i in range(i0, i1)]
        else:
            weights = [sum(cap[j][i] for i in range(i0, i1)) for j in range(j0, j1)]
        tot = sum(weights)
        half, acc, cut = tot / 2, 0.0, 1
        for t, wv in enumerate(weights[:-1]):
            acc += wv
            cut = t + 1
            if acc >= half:
                break
        left = sum(weights[:cut]) / tot if tot else 0.5
        srt = sorted(cells, key=(X if horiz else Y).__getitem__)
        a_tot = sum(carea[c] for c in srt)
        acc, s = 0.0, 0
        while s < len(srt) and acc + carea[srt[s]] / 2 <= left * a_tot:
            acc += carea[srt[s]]
            s += 1
        if horiz:
            bisect(srt[:s], i0, i0 + cut, j0, j1, out)
            bisect(srt[s:], i0 + cut, i1, j0, j1, out)
        else:
            bisect(srt[:s], i0, i1, j0, j0 + cut, out)
            bisect(srt[s:], i0, i1, j0 + cut, j1, out)

    def spread():
        use = [[0.0] * bx for _ in range(by)]
        members = [[[] for _ in range(bx)] for _ in range(by)]
        for c in range(n):
            i, j = min(bx - 1, int(X[c] // B)), min(by - 1, int(Y[c] // B))
            use[j][i] += carea[c]
            members[j][i].append(c)
        over = sorted(((use[j][i] - cap[j][i], i, j) for j in range(by) for i in range(bx) if use[j][i] > cap[j][i] + 1e-9), reverse=True)
        taken = [[False] * bx for _ in range(by)]
        regions = []
        for _, i, j in over:
            if taken[j][i]:
                continue
            i0, i1, j0, j1 = i, i + 1, j, j + 1
            while True:
                u = sum(use[b][a] for b in range(j0, j1) for a in range(i0, i1))
                k = sum(cap[b][a] for b in range(j0, j1) for a in range(i0, i1))
                if u <= k or (i0 == 0 and j0 == 0 and i1 == bx and j1 == by):
                    break
                i0, i1, j0, j1 = max(0, i0 - 1), min(bx, i1 + 1), max(0, j0 - 1), min(by, j1 + 1)
            regions.append([i0, i1, j0, j1])
            for b in range(j0, j1):
                for a in range(i0, i1):
                    taken[b][a] = True
        merged = True
        while merged:
            merged = False
            for r in range(len(regions)):
                for s in range(r + 1, len(regions)):
                    a, b = regions[r], regions[s]
                    if a[0] < b[1] and b[0] < a[1] and a[2] < b[3] and b[2] < a[3]:
                        regions[r] = [min(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), max(a[3], b[3])]
                        del regions[s]
                        merged = True
                        break
                if merged:
                    break
        out = {}
        for i0, i1, j0, j1 in regions:
            cells = [c for b in range(j0, j1) for a in range(i0, i1) for c in members[b][a]]
            bisect(cells, i0, i1, j0, j1, out)
        return out, sum(o[0] for o in over) / max(1e-9, sum(carea))

    solve(0.0, p["sweeps"] * 4)
    for it in range(p["place_iters"]):
        out, frac = spread()
        for c in range(n):
            AX[c], AY[c] = out.get(c, (X[c], Y[c]))
        if it == p["place_iters"] - 1:
            break
        solve(p["anchor0"] * (it + 1), p["sweeps"])
    X, Y = AX, AY
    print("  placed %d cells as %d clusters; over-density share before last spread %.3f" % (len(mov), n, frac), file=sys.stderr)
    pos = {}
    for i in mov:
        c = cid[i]
        r = math.sqrt(max(carea[c], 0.01) / p["place_density"]) / 2
        pos[i] = (min(W - 0.01, max(0.0, X[c] + rng.uniform(-r, r))), min(H - 0.01, max(0.0, Y[c] + rng.uniform(-r, r))))
    return pos


def db_positions(case, G):
    return {i: (min(G.W - 0.01, max(0.0, (r[1] + r[3]) / 2 - G.x0)), min(G.H - 0.01, max(0.0, (r[2] + r[4]) / 2 - G.y0)))
            for i, r in enumerate(case.ins)}


# ------------------------------------------------------------------ reports
def cuts(G, h, v, p):
    """cut lines every cut_step: crossing demand vs ceiling*capacity (tracks) and the growth that closes it"""
    out = []
    per = G.T / p["gcell_um"]
    c = p["ceiling"]
    for axis, n_along, n_cross, dem, cap, size in (("x", G.nx, G.ny, h, G.cap["H"], G.H), ("y", G.ny, G.nx, v, G.cap["V"], G.W)):
        step = max(1, int(round(p["cut_step_um"] / G.T)))
        for a in range(step // 2, n_along, step):
            ids = [(j * G.nx + a) if axis == "x" else (a * G.nx + j) for j in range(n_cross)]
            d = sum(dem[t] for t in ids) / per
            k = sum(cap[t] for t in ids) / per
            ex = sum(max(0.0, dem[t] - c * cap[t]) for t in ids) / per
            tpu = sum(t for dd, t in G.per.values() if dd == ("H" if axis == "x" else "V"))
            out.append(dict(axis=axis, at_um=round((a + 0.5) * G.T, 1), demand_tracks=round(d), cap_tracks=round(k),
                            util=round(d / max(1.0, k), 3), local_excess_tracks=round(ex),
                            growth_um=round(max(0.0, d - c * k) / (c * tpu), 1)))
    return out


def regions(G, oh, ov, p, top=8):
    """connected hot tiles (gap <= 1) -> bbox, overflow, and the extra channel width that holds the worst cut inside it"""
    nx, ny = G.nx, G.ny
    hot = {t for t in range(nx * ny) if oh[t] + ov[t] > 0}
    seen, out = set(), []
    for s in hot:
        if s in seen:
            continue
        stack, mem = [s], []
        seen.add(s)
        while stack:
            t = stack.pop()
            mem.append(t)
            j, i = divmod(t, nx)
            for b in range(max(0, j - 2), min(ny, j + 3)):
                for a in range(max(0, i - 2), min(nx, i + 3)):
                    q = b * nx + a
                    if q in hot and q not in seen:
                        seen.add(q)
                        stack.append(q)
        I = [t % nx for t in mem]
        J = [t // nx for t in mem]
        need = {}
        for d, arr, along, name in (("H", oh, I, "grow_height_um"), ("V", ov, J, "grow_width_um")):
            col = {}
            for t, a in zip(mem, along):
                col[a] = col.get(a, 0.0) + arr[t]
            worst = max(col.values()) if col else 0.0
            tpu = sum(t for dd, t in G.per.values() if dd == d)
            need[name] = round(worst * p["gcell_um"] / G.T / (p["ceiling"] * tpu), 1)
        out.append(dict(bbox_um=[round(min(I) * G.T, 1), round(min(J) * G.T, 1), round((max(I) + 1) * G.T, 1), round((max(J) + 1) * G.T, 1)],
                        overflow=round(sum(oh[t] + ov[t] for t in mem)), H=round(sum(oh[t] for t in mem)), V=round(sum(ov[t] for t in mem)), **need))
    return sorted(out, key=lambda r: -r["overflow"])[:top]


def measured(path, G):
    """per-tile overflow of an OpenROAD GRT congestion report"""
    mh, mv = [0.0] * (G.nx * G.ny), [0.0] * (G.nx * G.ny)
    kind, over = None, 0
    with opn(path) as f:
        lines = f.readlines()
    for line in lines:
        s = line.strip()
        if s.startswith("violation type"):
            kind = "H" if "Horizontal" in s else "V"
        elif s.startswith("comment:"):
            m = re.search(r"(?:overflow|congestion):\s*(\d+)", s)
            over = int(m.group(1)) if m else 0
        elif s.startswith("bbox") and over:
            b = [float(x) for x in re.findall(r"-?\d+\.\d+", s)][:4]
            i = min(G.nx - 1, max(0, int(((b[0] + b[2]) / 2 - G.x0) // G.T)))
            j = min(G.ny - 1, max(0, int(((b[1] + b[3]) / 2 - G.y0) // G.T)))
            (mh if kind == "H" else mv)[j * G.nx + i] += over
            over = 0
    return mh, mv


def compare(G, h, v, mh, mv, rad=2):
    """location agreement. flagged = tiles with predicted overflow; also a size-matched top set so a smeared map cannot score"""
    nx, ny = G.nx, G.ny
    mt = [a + b for a, b in zip(mh, mv)]
    total = sum(mt)
    if not total:
        return dict(measured_listed=0)
    util = [max(a / max(1.0, G.cap["H"][t]), b / max(1.0, G.cap["V"][t])) for t, (a, b) in enumerate(zip(h, v))]
    res = dict(measured_listed=round(total))

    def dil(s):
        out = set()
        for t in s:
            j, i = divmod(t, nx)
            for b in range(max(0, j - rad), min(ny, j + rad + 1)):
                for a in range(max(0, i - rad), min(nx, i + rad + 1)):
                    out.add(b * nx + a)
        return out

    order = sorted(range(nx * ny), key=lambda t: -util[t])
    for frac in (0.01, 0.03):
        s = dil(order[:max(1, int(frac * nx * ny))])
        res["ovf_within_top%d%%" % round(frac * 100)] = round(sum(mt[t] for t in s) / total, 2)
        res["area_top%d%%" % round(frac * 100)] = round(len(s) / (nx * ny), 3)
    mtop = sorted((t for t in range(nx * ny) if mt[t]), key=lambda t: -mt[t])[:20]
    pr = dil(order[:max(1, int(0.01 * nx * ny))])
    res["meas_top20_tiles_hit"] = round(sum(t in pr for t in mtop) / len(mtop), 2)
    ptop = order[:20]
    md = dil({t for t in range(nx * ny) if mt[t]})
    res["pred_top20_tiles_hit"] = round(sum(t in md for t in ptop) / 20, 2)
    res["meas_H_share"] = round(sum(mh) / total, 2)
    j, i = divmod(mtop[0], nx)
    res["meas_hottest_um"] = [round((i + 0.5) * G.T), round((j + 0.5) * G.T)]
    j, i = divmod(order[0], nx)
    res["pred_hottest_um"] = [round((i + 0.5) * G.T), round((j + 0.5) * G.T)]
    return res


def run(case, p, mode, congestion=None, mapout=None):
    t0 = time.time()
    G = Grid(case, p)
    pos = db_positions(case, G)
    if mode == "db" and p["coarse_um"] > 0:
        rng, B = random.Random(p["seed"]), p["coarse_um"]
        for i, r in enumerate(case.ins):
            if not case.mas[r[0]][3] and r[5] != 2:
                x, y = pos[i]
                pos[i] = (min(G.W - 0.01, (int(x // B) + rng.random()) * B), min(G.H - 0.01, (int(y // B) + rng.random()) * B))
    if mode == "own":
        pos.update(place(case, G, p))
    ox, oy = G.x0, G.y0

    class Pos(dict):
        pass
    segs = []
    skipped = 0
    for _, pins, bits in case.nets:
        if len(pins) > p["max_fanout"]:
            skipped += 1
            continue
        pts = list({(pos[q] if isinstance(q, int) else (min(G.W - 0.01, max(0.0, q[0] - ox)), min(G.H - 0.01, max(0.0, q[1] - oy)))) for q in pins})
        if len(pts) < 2:
            continue
        segs.extend((a, b, bits) for a, b in tree(pts))
    wl = sum((abs(a[0] - b[0]) + abs(a[1] - b[1])) * k for a, b, k in segs)
    D = Demand(G)
    for a, b, k in segs:
        D.spread(a, b, k)
    D.finish()
    res = dict(place=mode, nets=len(case.nets), skipped_fanout=skipped, wirelength_um=round(wl),
               demand_gcell=round(sum(D.h) + sum(D.v)), capacity_gcell=round(sum(G.cap["H"]) + sum(G.cap["V"])),
               capacity_by_layer={ly: round(t * G.W * G.H / p["gcell_um"]) for ly, (d, t) in G.per.items()},
               grid=[G.nx, G.ny])
    maps = {"spread": (D.h, D.v)}
    if p["passes"]:
        h, v, trace = rebalance(G, segs, p, p["passes"])
        maps["rebal"] = (h, v)
        res["rebalance_trace"] = trace
    mm = measured(congestion, G) if congestion else None
    for name, (h, v) in maps.items():
        oh, ov = overflow(G, h, v)
        r = dict(overflow=round(sum(oh) + sum(ov)), H=round(sum(oh)), V=round(sum(ov)),
                 hot_tiles=sum(1 for a, b in zip(oh, ov) if a + b > 0), regions=regions(G, oh, ov, p),
                 sweep={str(c): round(sum(max(0.0, d - c * k) for d, k in zip(h, G.cap["H"])) + sum(max(0.0, d - c * k) for d, k in zip(v, G.cap["V"])))
                        for c in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1)})
        cl = cuts(G, h, v, p)
        r["worst_cuts"] = sorted(cl, key=lambda c_: -c_["util"])[:5]
        r["cut_growth_um"] = dict(width=max((c_["growth_um"] for c_ in cl if c_["axis"] == "y"), default=0),
                                  height=max((c_["growth_um"] for c_ in cl if c_["axis"] == "x"), default=0))
        if mm:
            r["vs_measured"] = compare(G, h, v, *mm)
        res[name] = r
    if mapout:
        with opn(mapout, "wt") as f:
            f.write("i\tj\tcapH\tcapV\t" + "\t".join("%s_H\t%s_V" % (n, n) for n in maps) + ("\tmeasH\tmeasV" if mm else "") + "\n")
            for t in range(G.nx * G.ny):
                row = [t % G.nx, t // G.nx, round(G.cap["H"][t]), round(G.cap["V"][t])]
                for h, v in maps.values():
                    row += [round(h[t]), round(v[t])]
                if mm:
                    row += [round(mm[0][t]), round(mm[1][t])]
                f.write("\t".join(map(str, row)) + "\n")
    res["seconds"] = round(time.time() - t0)
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("case")
    ap.add_argument("--place", choices=("db", "own"), default="own")
    ap.add_argument("--congestion", help="measured GRT congestion.rpt to compare with")
    ap.add_argument("--map")
    ap.add_argument("--lef", action="append", default=[], help="macro LEF(s) / directory: OBS blockage from their geometry")
    ap.add_argument("--json")
    ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE", help="override a model parameter (recorded in the output)")
    ap.add_argument("--passes", type=int)
    a = ap.parse_args(argv)
    p = dict(P)
    for kv in a.set:
        k, v = kv.split("=", 1)
        p[k] = type(P[k])(v)
    if a.passes is not None:
        p["passes"] = a.passes
    t = time.time()
    case = Case(a.case)
    print("  read %d nets %d insts in %.0f s" % (len(case.nets), len(case.ins), time.time() - t), file=sys.stderr)
    if a.lef:
        files = []
        for q in a.lef:
            files += sorted(glob.glob(os.path.join(q, "*.lef"))) if os.path.isdir(q) else [q]
        print("  LEF OBS for %d macro masters" % lef_obs(case, files), file=sys.stderr)
    res = run(case, p, a.place, a.congestion, a.map)
    res["params"] = {k: v for k, v in p.items() if k != "layers"}
    res["case"] = a.case
    s = json.dumps(res, indent=1)
    if a.json:
        open(a.json, "w").write(s + "\n")
    print(s)


if __name__ == "__main__":
    main()
