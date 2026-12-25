#!/usr/bin/env python3
"""routecut.py -- CHECK-ROUTECUT: per-type routing supply-versus-demand check on a PLACED database (minutes, numpy only).

    routecut.py --odb 3_place.odb --out DIR [--max-layer M8] [--image openroad/orfs:asap7lock]   dumps (container), then analyses
    routecut.py --dump dump.npz --out DIR                                                          analyses an existing dump
    --openroad BIN          dump with this openroad binary (inside the kit container, routecut.tcl) instead of docker
    --mode report|stop      stop: exit 3 when the verdict is FAIL (default report: exit 0 always)

Why it exists beside adv_route_demand.py / route_supply.py: those read the PLAN, spread each planned wire over its bounding box
(RUDY) and average over a detour window, so they see neither the netlist the kit really placed (pads, relays, repair buffers,
core pins) nor a narrow cut line.  This one takes the placed pins of every net.

Model
  supply  per bin and direction, summed over M2..max layer: open-area tracks/um (derated and PG-cut, from GRT resource tables) x
          the share of tracks not hit by a macro LEF OBS rect; a layer whose lower layer is obstructed in the bin keeps half
          (GRT adjustTransitionLayers).
  demand  every signal net as a tree of 2-pin segments between bins, routed by a negotiated-congestion L/Z pattern router that may
          leave the segment's bounding box by --margin um (so wires detour as GRT would: over a core on a free layer, round a macro).
  cut     where demand still exceeds supply, the worst grid line is extended to the macro / die edges that bound it (the street),
          with its crossing bits against its tracks, the buses on it, the spare capacity beside it and a named fix.
Report only by default (owner: estimators are not die-plan gates); a FAIL concerns the one type checked, nothing else: a kit with
'export OT_ROUTECUT = stop' ends before CTS with the fix named, OT_ROUTECUT=0 skips the check.

CALIBRATION 11-29/30 (placed DBs of the kits whose GRT overflow was reviewed that night, and of routed kits with GRT overflow 0):
  FAIL on KV pv / pve / v6ne / v4e (GRT 0.12-3.8M), QC slw_su_c (84k) and sle_ctl, S81 dsdv c1x t9 / lepw (116-223k); 73-100 % of
  the GRT report's overflow lies within 25 um of an estimated overflowed edge.  49 routed zero-overflow kits: 48 PASS, 1 WARN
  (slw_su_l0), no FAIL.  WARN (cuts below the FAIL thresholds, e.g. the cbn_q00 pad pile, GRT 6.9k) is a where-to-look note."""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SCHEMA = "opentallas.routecut.v1"
# name: (direction, track pitch um, open-area usable tracks/um after GRT derates and PG; QC kit GRT-0053 tables, 11-29)
LAYERS = {"M2": ("H", 0.036, 14.3), "M3": ("V", 0.036, 15.7), "M4": ("H", 0.048, 15.5), "M5": ("V", 0.048, 13.5),
          "M6": ("H", 0.064, 9.1), "M7": ("V", 0.064, 9.7), "M8": ("H", 0.080, 8.6), "M9": ("V", 0.080, 0.0),
          "M10": ("H", 0.124, 17503279 / 26816315 / 0.124), "M11": ("V", 0.124, 17444959 / 26718572 / 0.124)}
ORDER = list(LAYERS)
GCELL_UM = 0.81             # length of track one obstruction rect cuts at least (calibrated)
T0 = time.time()


def log(*a):
    print("[routecut %6.1fs]" % (time.time() - T0), *a, flush=True)


# ---------------------------------------------------------------- supply
class LayerError(ValueError):
    """The requested routing stack cannot be evaluated from this input."""


def check_layer(max_layer):
    if max_layer not in LAYERS:
        raise LayerError(f"unsupported routing ceiling {max_layer!r}, expected M2 through M11")


def densities(max_layer):
    check_layer(max_layer)
    dens = {n: v[2] for n, v in LAYERS.items()}
    if max_layer in ("M10", "M11"):
        # S81 T72 GRT-0053 derated/original resources divided by GRT-0088 pitch:
        # M9 29795306/41453539/.080, M10 17503279/26816315/.124, M11 17444959/26718572/.124.
        # Keep the legacy M9 ceiling model unchanged.
        dens["M9"] = 29795306 / 41453539 / 0.080
    return dens


def free_share(rects, direction, pitch, die, G, nx, ny, spacing):
    """share of the tracks of each bin not touched by an obstruction rect of this layer -> [nx, ny] float"""
    if direction == "V":                                     # swap axes: same code
        r = rects[:, [1, 0, 3, 2]] if len(rects) else rects
        d = (die[1], die[0], die[3], die[2])
        return free_share(r, "H", pitch, d, G, ny, nx, spacing).T
    per = max(1, int(round(G / pitch)))
    step = G / per
    sub = max(1, int(round(G / GCELL_UM)))                    # along the track: GRT cuts an obstructed track gcell by gcell, not bin by bin
    sx = G / sub
    blocked = np.zeros((nx * sub, ny * per), bool)
    for x0, y0, x1, y1 in rects:
        k0 = max(0, int(np.floor((y0 - spacing - die[1]) / step + 0.5)))
        k1 = min(ny * per, int(np.floor((y1 + spacing - die[1]) / step + 0.5)))
        i0 = max(0, int(np.floor((x0 - die[0]) / sx + 0.25)))
        i1 = min(nx * sub, int(np.ceil((x1 - die[0]) / sx - 0.25)))
        if k1 > k0 and i1 > i0:
            blocked[i0:i1, k0:k1] = True
    return 1.0 - blocked.reshape(nx, sub, ny, per).mean(axis=(1, 3))


def supply(z, die, G, nx, ny, max_layer, dens):
    """-> (cap_h[nx,ny], cap_v[nx,ny] tracks crossing a bin, per-layer dict)"""
    top = ORDER.index(max_layer)
    caps, free = {}, {}
    for li, name in enumerate(ORDER[: top + 1]):
        direction, pitch, _ = LAYERS[name]
        rects = z["obs_" + name].astype(float)
        f = free_share(rects, direction, pitch, die, G, nx, ny, pitch / 2) if len(rects) else np.ones((nx, ny))
        free[name] = f
        c = f * dens[name] * G
        if li >= 1:                                          # M3 and above lose half over an obstruction on the layer below
            under = free.get(ORDER[li - 1])
            c = np.where((under < 0.3) & (f > 0.3), 0.5 * c, c)
        caps[name] = c
    h = sum(c for n, c in caps.items() if LAYERS[n][0] == "H")
    v = sum(c for n, c in caps.items() if LAYERS[n][0] == "V")
    return h, v, caps


# ---------------------------------------------------------------- demand
def segments(z, die, G, nx, ny):
    """2-pin bin segments of every net: (x1, y1, x2, y2, label) int arrays"""
    ptr = z["ptr"]
    bx = np.clip(((z["px"] - die[0]) / G).astype(np.int64), 0, nx - 1)
    by = np.clip(((z["py"] - die[1]) / G).astype(np.int64), 0, ny - 1)
    n = len(ptr) - 1
    net_of = np.repeat(np.arange(n), np.diff(ptr))
    key = net_of * (nx * ny) + bx * ny + by
    u = np.unique(key)                                       # distinct bins per net
    unet = u // (nx * ny)
    ux = (u % (nx * ny)) // ny
    uy = (u % (nx * ny)) % ny
    cnt = np.bincount(unet, minlength=n)
    start = np.concatenate(([0], np.cumsum(cnt)[:-1]))
    out = []
    two = np.nonzero(cnt == 2)[0]
    a, b = start[two], start[two] + 1
    out.append(np.stack([ux[a], uy[a], ux[b], uy[b], two], 1))
    three = np.nonzero(cnt == 3)[0]
    if len(three):                                           # Steiner point = median
        idx = start[three][:, None] + np.arange(3)
        mx, my = np.median(ux[idx], 1).astype(np.int64), np.median(uy[idx], 1).astype(np.int64)
        for k in range(3):
            i = idx[:, k]
            keep = (ux[i] != mx) | (uy[i] != my)
            out.append(np.stack([ux[i][keep], uy[i][keep], mx[keep], my[keep], three[keep]], 1))
    rows = []
    for net in np.nonzero(cnt > 3)[0]:
        s, k = start[net], cnt[net]
        X, Y = ux[s:s + k], uy[s:s + k]
        if k > 200:
            o = np.lexsort((Y, X // 4))
            for i, j in zip(o[:-1], o[1:]):
                rows.append((X[i], Y[i], X[j], Y[j], net))
            continue
        d = np.abs(X - X[0]) + np.abs(Y - Y[0])              # Prim
        par = np.zeros(k, np.int64)
        done = np.zeros(k, bool)
        done[0] = True
        for _ in range(k - 1):
            j = int(np.argmin(np.where(done, 1 << 30, d)))
            done[j] = True
            rows.append((X[par[j]], Y[par[j]], X[j], Y[j], net))
            nd = np.abs(X - X[j]) + np.abs(Y - Y[j])
            upd = (~done) & (nd < d)
            d = np.where(upd, nd, d)
            par = np.where(upd, j, par)
    if rows:
        out.append(np.array(rows, np.int64))
    s = np.concatenate(out) if out else np.zeros((0, 5), np.int64)
    return s[:, 0], s[:, 1], s[:, 2], s[:, 3], z["lab"][s[:, 4]]


class Router:
    """negotiated-congestion L/Z router on edges: He[nx-1, ny] (x to x+1), Ve[nx, ny-1] (y to y+1)"""

    def __init__(self, cap_h, cap_v, x1, y1, x2, y2, margin, seed=1):
        self.nx, self.ny = cap_h.shape
        self.ch = np.minimum(cap_h[:-1, :], cap_h[1:, :])
        self.cv = np.minimum(cap_v[:, :-1], cap_v[:, 1:])
        self.x1, self.y1, self.x2, self.y2 = x1, y1, x2, y2
        self.n = len(x1)
        self.dh = np.zeros_like(self.ch)
        self.dv = np.zeros_like(self.cv)
        self.hist_h = np.zeros_like(self.ch)
        self.hist_v = np.zeros_like(self.cv)
        self.margin = margin
        self.rng = np.random.default_rng(seed)
        # state: kind 0 = H-V-H with middle column mid; 1 = V-H-V with middle row mid
        self.kind = (self.rng.random(self.n) < 0.5).astype(np.int8)
        self.mid = np.where(self.kind == 0, x2, y2).copy()

    def _runs(self, idx, kind, mid):
        """the three straight runs of each segment: H runs (a, b, row), V runs (a, b, col)"""
        x1, y1, x2, y2 = self.x1[idx], self.y1[idx], self.x2[idx], self.y2[idx]
        k0 = kind == 0
        h = [(np.where(k0, x1, x1), np.where(k0, mid, x2), np.where(k0, y1, mid), None),
             (np.where(k0, mid, 0), np.where(k0, x2, 0), np.where(k0, y2, 0), k0)]
        v = [(np.where(k0, y1, y1), np.where(k0, y2, mid), np.where(k0, mid, x1), None),
             (np.where(k0, 0, mid), np.where(k0, 0, y2), np.where(k0, 0, x2), ~k0)]
        return h, v

    def add(self, idx, sign):
        h, v = self._runs(idx, self.kind[idx], self.mid[idx])
        for runs, D, axis in ((h, self.dh, 0), (v, self.dv, 1)):
            nlen = self.nx if axis == 0 else self.ny
            nother = self.ny if axis == 0 else self.nx
            diff = np.zeros(nlen * nother)
            for a, b, line, mask in runs:
                if mask is not None:
                    a, b, line = a[mask], b[mask], line[mask]
                lo, hi = np.minimum(a, b), np.maximum(a, b)
                diff += np.bincount(lo * nother + line, minlength=nlen * nother)
                diff -= np.bincount(hi * nother + line, minlength=nlen * nother)
            acc = np.cumsum(diff.reshape(nlen, nother), axis=0)[:-1]
            D += sign * (acc if axis == 0 else acc.T)

    @staticmethod
    def _prefix(cost, axis):
        shape = list(cost.shape)
        shape[axis] += 1
        out = np.zeros(shape)
        if axis == 0:
            out[1:, :] = np.cumsum(cost, axis=0)
        else:
            out[:, 1:] = np.cumsum(cost, axis=1)
        return out

    def costs(self, pres):
        def c(d, cap, hist):
            u = (d + 1.0) / np.maximum(cap, 0.25)
            return 1.0 + hist + pres * np.clip(u - 0.9, 0, 4.0) * 10 + np.where(cap < 1.0, 20.0, 0.0)
        return self._prefix(c(self.dh, self.ch, self.hist_h), 0), self._prefix(c(self.dv, self.cv, self.hist_v), 1)

    def choose(self, idx, ph, pv):
        x1, y1, x2, y2 = self.x1[idx], self.y1[idx], self.x2[idx], self.y2[idx]
        best = np.full(len(idx), np.inf)
        bk = np.zeros(len(idx), np.int8)
        bm = np.zeros(len(idx), x1.dtype)
        m = self.margin
        for kind in (0, 1):
            a, b, lim = (x1, x2, self.nx) if kind == 0 else (y1, y2, self.ny)
            lo, hi = np.minimum(a, b), np.maximum(a, b)
            span = hi - lo
            cands = [a, b] + [lo + (span * f).astype(np.int64) for f in (0.25, 0.5, 0.75)]
            cands += [lo - k for k in (1, max(1, m // 3), max(1, 2 * m // 3), m)] + [hi + k for k in (1, max(1, m // 3), max(1, 2 * m // 3), m)]
            for _ in range(4):                                # random mid lines, so a bundle spreads over every free column
                cands.append(lo - m + (self.rng.random(len(idx)) * (span + 2 * m + 1)).astype(np.int64))
            for c in cands:
                mid = np.clip(c, 0, lim - 1)
                if kind == 0:
                    cost = np.abs(ph[mid, y1] - ph[x1, y1]) + np.abs(pv[mid, y2] - pv[mid, y1]) + np.abs(ph[x2, y2] - ph[mid, y2])
                else:
                    cost = np.abs(pv[x1, mid] - pv[x1, y1]) + np.abs(ph[x2, mid] - ph[x1, mid]) + np.abs(pv[x2, y2] - pv[x2, mid])
                cost = cost + self.rng.random(len(idx)) * 0.5
                better = cost < best
                best = np.where(better, cost, best)
                bk = np.where(better, kind, bk)
                bm = np.where(better, mid, bm)
        self.kind[idx] = bk
        self.mid[idx] = bm

    def overflow(self):
        return float(np.clip(self.dh - self.ch, 0, None).sum()), float(np.clip(self.dv - self.cv, 0, None).sum())

    def touching(self, idx):
        """segments whose current path uses a nearly full edge"""
        ph = self._prefix((self.dh > 0.95 * self.ch).astype(float), 0)
        pv = self._prefix((self.dv > 0.95 * self.cv).astype(float), 1)
        h, v = self._runs(idx, self.kind[idx], self.mid[idx])
        hit = np.zeros(len(idx))
        for a, b, line, mask in h:
            val = np.abs(ph[b, line] - ph[a, line])
            hit += val if mask is None else np.where(mask, val, 0)
        for a, b, line, mask in v:
            val = np.abs(pv[line, b] - pv[line, a])
            hit += val if mask is None else np.where(mask, val, 0)
        return idx[hit > 0]

    def route(self, iters, batch=20000, verbose=True):
        order = self.rng.permutation(self.n)
        nb = max(8, min(60, self.n // batch + 1))
        batches = np.array_split(order, nb)
        for k, b in enumerate(batches):                      # initial: congestion-aware, one batch at a time
            ph, pv = self.costs(0.3)
            self.choose(b, ph, pv)
            self.add(b, 1)
        best = None
        history = []
        for it in range(iters):
            oh, ov = self.overflow()
            history.append(oh + ov)
            if verbose and it % 5 == 0:
                log(f"iteration {it}: overflow H {oh:.0f} V {ov:.0f}")
            if oh + ov < 1 or (it >= 12 and history[-1] > 0.99 * history[-6]):
                break
            pres = min(4.0, 0.5 * 1.2 ** it)
            for b in np.array_split(self.rng.permutation(self.n), nb):
                t = self.touching(b)
                if not len(t):
                    continue
                self.add(t, -1)
                ph, pv = self.costs(pres)
                self.choose(t, ph, pv)
                self.add(t, 1)
            self.hist_h += 0.3 * (self.dh > self.ch)
            self.hist_v += 0.3 * (self.dv > self.cv)
        return self.overflow()

    def users(self, direction, line, lo, hi):
        """segments whose path crosses grid line `line` (between line and line+1) with the other coordinate in [lo, hi)"""
        idx = np.arange(self.n)
        h, v = self._runs(idx, self.kind, self.mid)
        runs = v if direction == "V" else h
        hit = np.zeros(self.n, bool)
        for a, b, other, mask in runs:
            c = (np.minimum(a, b) <= line) & (np.maximum(a, b) > line) & (other >= lo) & (other < hi)
            hit |= c if mask is None else (c & mask)
        return idx[hit]


# ---------------------------------------------------------------- cuts
def clusters(over):
    """connected components (8-neighbour) of True cells -> list of index arrays"""
    todo = set(zip(*np.nonzero(over)))
    out = []
    while todo:
        st = [todo.pop()]
        cells = []
        while st:
            a, b = st.pop()
            cells.append((a, b))
            for da in (-2, -1, 0, 1, 2):
                for db in (-2, -1, 0, 1, 2):
                    q = (a + da, b + db)
                    if q in todo:
                        todo.remove(q)
                        st.append(q)
        out.append(np.array(cells))
    return out


def short(n):
    return re.sub(r"\.u_view|\.g_[a-z0-9_]+\[\]", "", n)[-60:]


def find_cuts(R, die, G, macros, mnames, vocab, lab, min_excess, min_ratio):
    out = []
    for direction in ("V", "H"):                             # V = vertical wires crossing a horizontal line
        D, C = (R.dv, R.cv) if direction == "V" else (R.dh.T, R.ch.T)
        # frame: D[along, line]; `along` runs along the cut line, `line` indexes the grid line crossed
        over = D - C > np.maximum(1.0, 0.02 * C)
        for cl in clusters(over):
            ex = {}
            for a, l in cl:
                ex[l] = ex.get(l, 0.0) + D[a, l] - C[a, l]
            top_ex = max(ex.values())
            near = sorted(l for l in ex if ex[l] >= 0.95 * top_ex)
            line = int(near[len(near) // 2])                  # the middle of the pinched run, not its first line
            al = sorted(int(a) for a, l in cl if l == line)
            lo, hi = al[0], al[-1] + 1
            excess = float(ex[line])
            if excess < min_excess:
                continue
            dem, cap = float(D[lo:hi, line].sum()), float(C[lo:hi, line].sum())
            ratio = dem / max(cap, 1.0)
            if ratio < min_ratio:
                continue
            ia, ib = (0, 1) if direction == "V" else (1, 0)  # along axis, line axis in die coordinates
            pos = die[ib] + (line + 1) * G
            u0, u1 = die[ia] + lo * G, die[ia] + hi * G
            # the street: extend along the cut line to the nearest macro / die edge either side
            left, lname, right, rname = die[ia], "die edge", die[ia + 2], "die edge"
            mid = (u0 + u1) / 2
            inside = None
            for m, nm in zip(macros, mnames):
                if not (m[ib] - G / 2 <= pos <= m[ib + 2] + G / 2):
                    continue
                if m[ia] <= mid <= m[ia + 2]:
                    inside = (nm, m)
                elif m[ia + 2] <= mid and m[ia + 2] > left:
                    left, lname = m[ia + 2], nm
                elif m[ia] >= mid and m[ia] < right:
                    right, rname = m[ia], nm
            # a hot run that spills over a core can still be a street problem: take the narrow gap inside the run when it is itself over
            spans = sorted((m[ia], m[ia + 2]) for m in macros if m[ib] - G / 2 <= pos <= m[ib + 2] + G / 2)
            gaps, at = [], die[ia]
            for s0, s1 in spans:
                if s0 - at > G:
                    gaps.append((at, s0))
                at = max(at, s1)
            if die[ia + 2] - at > G and spans:
                gaps.append((at, die[ia + 2]))
            for g0, g1 in gaps:
                a0, a1 = int(round((g0 - die[ia]) / G)), int(round((g1 - die[ia]) / G))
                if g1 - g0 <= 160 and min(g1, u1) - max(g0, u0) >= 0.5 * (g1 - g0) and D[a0:a1, line].sum() > C[a0:a1, line].sum():
                    inside = None
                    left, right = g0, g1
                    lname = next((str(n) for m, n in zip(macros, mnames) if abs(m[ia + 2] - g0) < 1e-3 and m[ib] - G / 2 <= pos <= m[ib + 2] + G / 2), "die edge")
                    rname = next((str(n) for m, n in zip(macros, mnames) if abs(m[ia] - g1) < 1e-3 and m[ib] - G / 2 <= pos <= m[ib + 2] + G / 2), "die edge")
                    break
            if inside:
                kind = "over-core"
                left, right = inside[1][ia], inside[1][ia + 2]
                lname = rname = inside[0]
            else:
                width = right - left
                kind = "open" if (width > 160 or (lname == rname == "die edge")) else ("edge-strip" if "die edge" in (lname, rname) else "street")
            sa, sb = int(max(0, (left - die[ia]) // G)), int(min(D.shape[0], np.ceil((right - die[ia]) / G)))
            if kind == "open":
                sa, sb = lo, hi
            sdem, scap = float(D[sa:sb, line].sum()), float(C[sa:sb, line].sum())
            reach = int(round(200 / G))
            beside = np.concatenate((np.arange(max(0, sa - reach), sa), np.arange(sb, min(D.shape[0], sb + reach))))
            spare = float(np.clip(0.9 * C[beside, line] - D[beside, line], 0, None).sum()) if len(beside) else 0.0
            seg = R.users(direction, line, lo, hi)
            top = Counter(vocab[lab[seg]].tolist()).most_common(6)
            out.append(dict(direction=direction, kind=kind, line_um=round(float(pos), 2), span_um=[round(float(u0), 1), round(float(u1), 1)],
                            street_um=[round(float(left), 2), round(float(right), 2)], between=[str(lname), str(rname)],
                            excess_tracks=round(excess), cut_bits=round(sdem), cut_tracks=round(scap), cut_ratio=round(sdem / max(scap, 1), 3),
                            hot_bits=round(dem), hot_tracks=round(cap), hot_ratio=round(ratio, 3), spare_beside=round(spare),
                            buses=[[short(n), int(c)] for n, c in top]))
    out.sort(key=lambda c: -c["excess_tracks"])
    return out


def name_fix(c, die, macros, mnames, max_layer, dens):
    """the named fix and, for a street / edge strip with room behind the core, a proposed plan row (never applied here)"""
    d = c["direction"]
    ia = 0 if d == "V" else 1
    perum = sum(dens[n] for n in ORDER[: ORDER.index(max_layer) + 1] if LAYERS[n][0] == d)
    bus = ", ".join(n for n, _ in c["buses"][:3])
    need = max(c["excess_tracks"], c["cut_bits"] - 0.9 * c["cut_tracks"] if c["kind"] in ("street", "edge-strip") else 0)
    width_um = round(float(np.ceil(need / perum / 2.16) * 2.16), 2)
    row = None
    parts = []
    if c["kind"] in ("street", "edge-strip"):
        core = c["between"][1] if c["between"][1] != "die edge" else c["between"][0]
        sign = 1 if core == c["between"][1] else -1
        parts.append(f"{c['kind']} {c['street_um'][1] - c['street_um'][0]:.1f} um between {c['between'][0]} and {c['between'][1]}: {c['cut_bits']} bits vs {c['cut_tracks']} tracks")
        if c["spare_beside"] >= need:
            parts.append(f"re-route over core: {c['spare_beside']} tracks free within 200 um beside the cut; re-seat the stations of {bus} over {core} (0 cycles, hops <= 405 um)")
        m = {str(n): b for n, b in zip(mnames, macros)}.get(core)
        if m is not None:
            lo, hi = m[ia], m[ia + 2]
            ib = 1 - ia
            room = die[ia + 2] - hi if sign > 0 else lo - die[ia]
            for o, nm in zip(macros, mnames):
                if str(nm) == core or o[ib + 2] <= m[ib] or o[ib] >= m[ib + 2]:
                    continue
                gap = o[ia] - hi if sign > 0 else lo - o[ia + 2]
                if gap >= 0:
                    room = min(room, gap)
            safe = room - width_um >= 20.0
            parts.append(f"or shift core {core} {width_um} um {'+' if sign > 0 else '-'}{'x' if ia == 0 else 'y'} to widen the street ({room:.1f} um behind it{'' if safe else ': NOT enough, move the neighbour too or grow the outline'}); core shape unchanged")
            if safe:
                row = dict(action="shift_core", inst=core, axis="x" if ia == 0 else "y", delta_um=sign * width_um, cycles=0,
                           reason=f"routecut {d} cut at {c['line_um']} um: {c['cut_bits']}/{c['cut_tracks']}", buses=[n for n, _ in c["buses"][:3]])
        else:
            parts.append(f"or widen the street by {width_um} um")
    elif c["kind"] == "over-core":
        parts.append(f"pinch over core {c['between'][0]}: {c['hot_bits']} bits vs {c['hot_tracks']} tracks")
        if max_layer == "M7":
            parts.append("grant M8 over the core (type max layer is M7)")
        parts.append(f"move the legs of {bus} off the core into the widest street" + (f" ({c['spare_beside']} tracks free beside)" if c["spare_beside"] else ""))
    else:
        parts.append(f"open-area pinch: {c['hot_bits']} bits vs {c['hot_tracks']} tracks; spread / re-site the cells of {bus} (pad or region row), no outline change")
    c["fix"] = "; ".join(parts)
    c["plan_row"] = row
    return c


# ---------------------------------------------------------------- analysis
def analyse(dump, G=5.0, margin_um=150.0, iters=80, max_layer=None, grt_log=None, min_excess=60.0, min_ratio=1.05,
            fail_excess=150.0, fail_total=1500.0, png=None, save_maps=None):
    z = np.load(dump)
    die = z["die"]
    max_layer = max_layer or str(z["max_layer"])
    nx, ny = int(np.ceil((die[2] - die[0]) / G)), int(np.ceil((die[3] - die[1]) / G))
    dens = densities(max_layer)
    for layer in ORDER[:ORDER.index(max_layer) + 1]:
        if "obs_" + layer not in z.files:
            raise LayerError(f"dump missing obs_{layer} for {max_layer}, regenerate from the placed ODB")
    cap_h, cap_v, _ = supply(z, die, G, nx, ny, max_layer, dens)
    x1, y1, x2, y2, lab = segments(z, die, G, nx, ny)
    log(f"grid {nx}x{ny} bins of {G} um, {len(x1)} segments, max layer {max_layer}")
    R = Router(cap_h, cap_v, x1, y1, x2, y2, max(1, int(round(margin_um / G))))
    oh, ov = R.route(iters)
    wl = float(R.dh.sum() + R.dv.sum())
    usage = wl / float(R.ch.sum() + R.cv.sum())
    log(f"routed: overflow H {oh:.0f} V {ov:.0f}, usage {usage:.3f}")
    macros, mnames, vocab = z["macros"], z["mnames"], z["vocab"]
    cuts = find_cuts(R, die, G, macros, mnames, vocab, lab, min_excess, min_ratio)
    for c in cuts:
        name_fix(c, die, macros, mnames, max_layer, dens)
    total = oh + ov
    worst = cuts[0]["excess_tracks"] if cuts else 0
    verdict = "FAIL" if (worst >= fail_excess and total >= fail_total) else ("WARN" if cuts else "PASS")
    res = dict(schema=SCHEMA, design=str(z["design"]), die_um=[float(v) for v in die], max_layer=max_layer, bin_um=G, margin_um=margin_um,
               segments=int(len(x1)), usage=round(usage, 4), overflow_h=round(oh), overflow_v=round(ov), worst_cut_excess=worst,
               n_cuts=len(cuts), verdict=verdict, thresholds=dict(min_excess=min_excess, min_ratio=min_ratio, fail_excess=fail_excess,
                                                                  fail_total=fail_total), cuts=cuts[:40], seconds=round(time.time() - T0, 1))
    if save_maps:
        np.savez_compressed(save_maps, die=die, G=G, dh=R.dh.astype(np.float32), dv=R.dv.astype(np.float32), ch=R.ch.astype(np.float32), cv=R.cv.astype(np.float32))
    if png:
        try:
            render(R, die, G, macros, png)
        except Exception as e:  # noqa: BLE001 the picture is optional
            log("no image:", e)
    return res


def render(R, die, G, macros, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    fig, ax = plt.subplots(1, 2, figsize=(14, 8))
    for a, (name, D, C) in zip(ax, (("H use", R.dh, R.ch), ("V use", R.dv, R.cv))):
        a.imshow((D / np.maximum(C, 1)).T, origin="lower", vmin=0, vmax=1.3, cmap="inferno",
                 extent=[die[0], die[0] + D.shape[0] * G, die[1], die[1] + D.shape[1] * G])
        for m in macros:
            a.add_patch(Rectangle((m[0], m[1]), m[2] - m[0], m[3] - m[1], fill=False, ec="cyan", lw=0.5))
        a.set_title(name)
    fig.savefig(path, dpi=110)
    plt.close(fig)


def text_report(res):
    out = [f"ROUTECUT {res['design']}: {res['verdict']} (overflow H {res['overflow_h']} V {res['overflow_v']}, usage {res['usage']:.1%}, "
           f"max layer {res['max_layer']}, {res['n_cuts']} cuts, {res['seconds']:.0f} s)"]
    for i, c in enumerate(res["cuts"][:8], 1):
        axis = "y" if c["direction"] == "V" else "x"
        out.append(f"  {i}. {c['direction']} wires at {axis}={c['line_um']} over {c['span_um'][0]}-{c['span_um'][1]} um: +{c['excess_tracks']} tracks "
                   f"({c['hot_ratio']:.0%}); {c['fix']}")
        out.append("     buses: " + ", ".join(f"{n} {k}" for n, k in c["buses"][:5]))
    return "\n".join(out)


def dump_odb(odb, out, max_layer, image, openroad=None):
    """run the dump in the ORFS container (the DB mounted read only), or with `openroad` when already inside one"""
    odb, out = Path(odb).resolve(), Path(out).resolve()
    if openroad:
        env = dict(os.environ, OT_ODB=str(odb), OT_OUT=str(out / "dump.npz"), OT_MAX_LAYER=max_layer)
        subprocess.run([openroad, "-python", "-no_splash", "-exit", str(HERE / "routecut_dump.py")], check=True, env=env)
        return out / "dump.npz"
    cmd = ["docker", "run", "--rm", "--user", f"{os.getuid()}:{os.getgid()}", "-v", f"{odb.parent}:/in:ro", "-v", f"{out}:/out",
           "-v", f"{HERE}:/tool:ro", "-e", f"OT_ODB=/in/{odb.name}", "-e", "OT_OUT=/out/dump.npz", "-e", f"OT_MAX_LAYER={max_layer}",
           image, "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", "-python", "-no_splash", "-exit", "/tool/routecut_dump.py"]
    subprocess.run(cmd, check=True)
    return out / "dump.npz"


def max_layer_of(odb):
    """MAX_ROUTING_LAYER of the kit that owns this DB (<kit>/run/results/... -> <kit>/config.mk)"""
    p = str(Path(odb).resolve())
    for cfg in [Path(p.split("/run/results/")[0]) / "config.mk" if "/run/results/" in p else None, Path(p).parent / "config.mk"]:
        if cfg is not None and cfg.exists():
            # Keep Make variable references unresolved as before. Validate the whole last
            # literal, including malformed suffixes, rather than accepting a layer prefix.
            assignments = re.findall(r"^[ \t]*(?:override\s+)?export\s+MAX_ROUTING_LAYER\s*[:?]?=([^#\n]*)",
                                     cfg.read_text(), re.M)
            for value in reversed(assignments):
                value = value.strip()
                if value and "$" not in value:
                    return value
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--odb")
    ap.add_argument("--dump")
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-layer")
    ap.add_argument("--openroad")
    ap.add_argument("--image", default=os.environ.get("OT_ORFS_IMAGE", "openroad/orfs:asap7lock"))
    ap.add_argument("--bin", type=float, default=5.0)
    ap.add_argument("--margin", type=float, default=150.0)
    ap.add_argument("--iters", type=int, default=80)
    ap.add_argument("--mode", choices=("report", "stop"), default=os.environ.get("OT_ROUTECUT", "report"))
    ap.add_argument("--no-png", action="store_true")
    ap.add_argument("--maps", action="store_true", help="also write maps.npz (demand and capacity per bin edge)")
    ap.add_argument("--keep-dump", action="store_true")
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    dump = a.dump
    ml = a.max_layer
    try:
        if not dump:
            if not a.odb:
                ap.error("give --odb or --dump")
            ml = ml or max_layer_of(a.odb) or "M7"
            check_layer(ml)
            dump = dump_odb(a.odb, out, ml, a.image, a.openroad)
        res = analyse(str(dump), G=a.bin, margin_um=a.margin, iters=a.iters, max_layer=ml, png=None if a.no_png else str(out / "routecut.png"), save_maps=out / "maps.npz" if a.maps else None)
    except LayerError as exc:
        ap.error(str(exc))
    if not a.dump and not a.keep_dump:
        Path(dump).unlink(missing_ok=True)
    (out / "routecut.json").write_text(json.dumps(res, indent=1) + "\n")
    rows = [c["plan_row"] for c in res["cuts"] if c["plan_row"]]
    (out / "routecut_rows.json").write_text(json.dumps(dict(schema=SCHEMA + ".rows", design=res["design"], applied=False, rows=rows), indent=1) + "\n")
    text = text_report(res)
    (out / "routecut.txt").write_text(text + "\n")
    print(text)
    return 3 if (a.mode == "stop" and res["verdict"] == "FAIL") else 0


if __name__ == "__main__":
    sys.exit(main())
