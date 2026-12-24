#!/usr/bin/env python3
"""SPREAD-TOOL: spread the hard macros of ONE partition type over the whole type outline.

    python3 -I tools/die_plan/spread_type.py PLAN.json TYPE OUT.json [--floor 60] [--min-gap 4.32] [--margin 34.56]
            [--demand DEMAND.json] [--hot-factor 1.25] [--png-prefix P] [--report R.json] [--grow-x UM] [--grow-y UM]

Geometry (outline unchanged unless --grow-x/--grow-y is given):
  * macros = contents + hard_cores entries with origin_um/outline_um (macro size and orient never change);
  * per axis (x then y) the macro order is kept: for every pair whose spans overlap in the other axis the original
    order is a constraint  x_j >= x_i + w_i + gap_ij  (so no crossing and no overlap, proven by verify());
  * gap_ij = floor (default 60 um) for a pair that faces (channel presumed to carry nets), else min-gap;
    demand file {"x"|"y": [{"a":inst,"b":inst,"demand":D,"capacity":C} ...]} makes a hot pair gap =
    max(floor, current_gap * D/C * hot_factor).  When the floors do not fit the free space they are scaled down
    uniformly (bisection on the quantised packing) and the scale is reported;
  * targets: origins are stretched over [margin, size-margin]; the legal position closest to the target is taken
    (forward pass with a backward feasibility clamp), moves are multiples of the 8.64 um die lattice so every macro keeps
    its own row / site / PG phase;
  * followers (clock taps, added taps, sink sites, reach-fix sinks, collector relays/core resets, count-strap sites;
    ft_slot regs_um that land on a moved macro move to the nearest free site with both chain hops <= max(405, original hop)) are moved by the displacement of the macro nearest to them, then tap legality is repaired
    (nearest legal 1.08 um site).  Block pins (buses, ft windows) are never touched.
"""
import argparse
import copy
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cland_band_gate as _bands

LATTICE = 8.64
EPS = 1e-6
BAND_BUSES = None          # None = every landing band is keep-clear and gated; --band-buses restricts both


def macros_of(t):
    out = []
    seen = set()
    for key in ("hard_cores", "contents"):
        for m in t.get(key, []):
            if "origin_um" in m and "outline_um" in m and m.get("inst") not in seen:
                seen.add(m["inst"])
                out.append(m)
    return out


def rect(m):
    x, y = m["origin_um"]
    w, h = m["outline_um"]
    return (x, y, x + w, y + h)


def overlap_pairs(rs):
    n = len(rs)
    return [(i, j) for i in range(n) for j in range(i + 1, n)
            if rs[i][0] < rs[j][2] - EPS and rs[j][0] < rs[i][2] - EPS and rs[i][1] < rs[j][3] - EPS and rs[j][1] < rs[i][3] - EPS]


# ---------------------------------------------------------------- metrics
def largest_empty_rect(rs, W, H):
    xs = sorted({0.0, W} | {v for r in rs for v in (r[0], r[2])})
    ys = sorted({0.0, H} | {v for r in rs for v in (r[1], r[3])})
    xs = [v for v in xs if -EPS <= v <= W + EPS]
    ys = [v for v in ys if -EPS <= v <= H + EPS]
    nx, ny = len(xs) - 1, len(ys) - 1
    occ = [[False] * ny for _ in range(nx)]
    for r in rs:
        for i in range(nx):
            if xs[i + 1] <= r[0] + EPS or xs[i] >= r[2] - EPS:
                continue
            for j in range(ny):
                if ys[j + 1] > r[1] + EPS and ys[j] < r[3] - EPS:
                    occ[i][j] = True
    best = (0.0, None)
    for i in range(nx):                      # maximal rectangle by scanning column ranges
        free = [True] * ny
        for k in range(i, nx):
            free = [free[j] and not occ[k][j] for j in range(ny)]
            j = 0
            while j < ny:
                if free[j]:
                    j2 = j
                    while j2 < ny and free[j2]:
                        j2 += 1
                    a = (xs[k + 1] - xs[i]) * (ys[j2] - ys[j])
                    if a > best[0]:
                        best = (a, (xs[i], ys[j], xs[k + 1], ys[j2]))
                    j = j2
                else:
                    j += 1
    return best


def facing_gaps(rs, names):
    """channel = gap between two boxes facing each other with overlapping span (both axes)."""
    out = []
    n = len(rs)
    for i in range(n):
        for j in range(i + 1, n):
            a, b = rs[i], rs[j]
            oy = min(a[3], b[3]) - max(a[1], b[1])
            ox = min(a[2], b[2]) - max(a[0], b[0])
            if oy > EPS:
                g = max(b[0] - a[2], a[0] - b[2])
                if g >= -EPS:
                    out.append((g, "x", names[i], names[j], oy))
            if ox > EPS:
                g = max(b[1] - a[3], a[1] - b[3])
                if g >= -EPS:
                    out.append((g, "y", names[i], names[j], ox))
    return out


def metrics(t, nets_min_span=0.0):
    W, H = t["outline_um"]
    ms = macros_of(t)
    rs = [rect(m) for m in ms]
    names = [m["inst"] for m in ms]
    fg = facing_gaps(rs, names)
    # a facing channel is adjacent when no third macro sits between (cheap test on the strip)
    def adjacent(g):
        gap, ax, a, b, span = g
        ia, ib = names.index(a), names.index(b)
        A, B = rs[ia], rs[ib]
        for k, r in enumerate(rs):
            if k in (ia, ib):
                continue
            if ax == "x":
                lo, hi = max(A[1], B[1]), min(A[3], B[3])
                x0, x1 = min(A[2], B[2]), max(A[0], B[0])
                if r[0] < x1 - EPS and r[2] > x0 + EPS and r[1] < hi - EPS and r[3] > lo + EPS:
                    return False
            else:
                lo, hi = max(A[0], B[0]), min(A[2], B[2])
                y0, y1 = min(A[3], B[3]), max(A[1], B[1])
                if r[1] < y1 - EPS and r[3] > y0 + EPS and r[0] < hi - EPS and r[2] > lo + EPS:
                    return False
        return True
    adj = sorted((g for g in fg if g[4] > nets_min_span and adjacent(g)), key=lambda g: g[0])
    area, rr = largest_empty_rect(rs, W, H)
    used = sum((r[2] - r[0]) * (r[3] - r[1]) for r in rs)
    return {"outline": [W, H], "macros": len(ms), "macro_area_share": round(used / (W * H), 4),
            "narrowest_adjacent_channel_um": round(adj[0][0], 3) if adj else None,
            "narrowest_pair": [adj[0][2], adj[0][3], adj[0][1]] if adj else None,
            "channels_adjacent": len(adj), "channels_under_60": sum(1 for g in adj if g[0] < 60 - EPS),
            "largest_empty_rect_share": round(area / (W * H), 4), "largest_empty_rect": [round(v, 2) for v in rr] if rr else None}


# ---------------------------------------------------------------- spreading
def q_up(v, o, q=LATTICE):
    return o + q * math.ceil((v - o) / q - 1e-9)


def q_dn(v, o, q=LATTICE):
    return o + q * math.floor((v - o) / q + 1e-9)


def _pairs_axis(rs, ax, ro=None):
    """ordered constraints (i before j) on axis ax (0=x,1=y) for pairs overlapping in the other axis."""
    o = 1 - ax
    n = len(rs)
    cons = []
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            ro_ = ro or rs
            if ro_[i][ax + 2] <= ro_[j][ax] + EPS:          # order from the ORIGINAL positions
                span = min(rs[i][o + 2], rs[j][o + 2]) - max(rs[i][o], rs[j][o])
                span_o = min(ro_[i][o + 2], ro_[j][o + 2]) - max(ro_[i][o], ro_[j][o])
                if span > EPS or span_o > EPS:
                    cons.append((i, j, max(span, span_o)))
    return cons


def spread_axis(rs, size, ax, floor, min_gap, margin, hot, net_span=30.0, nlam=40, ro=None, reqw=None):
    """returns new origins along ax (list) and the floor scale actually used."""
    n = len(rs)
    cons = _pairs_axis(rs, ax, ro)
    ro = ro or rs
    w = [r[ax + 2] - r[ax] for r in rs]
    o = [r[ax] for r in rs]
    order = sorted(range(n), key=lambda i: (ro[i][ax] + w[i] / 2, i))
    preds = [[] for _ in range(n)]
    succs = [[] for _ in range(n)]
    span_of = {}
    for i, j, span in cons:
        span_of[(i, j)] = span
        preds[j].append((i, span))
        succs[i].append((j, span))
    lo = min(o)
    hi = max(o[i] + w[i] for i in range(n))
    m_lo = min(margin, lo)
    m_hi = min(margin, size - hi)

    def gap_of(i, j, lam):
        cur = max(o[j] - (o[i] + w[i]), 0.0)
        base = min_gap + lam * (floor - min_gap) if span_of[(i, j)] >= net_span else min_gap
        if reqw and (i, j) in reqw:
            base = max(base, reqw[(i, j)])
        h = hot.get((i, j))
        if h:
            base = max(base, lam * (cur * h)) if h > 1 else base
        return base

    def left_pack(lam):
        x = [0.0] * n
        for j in order:
            v = m_lo
            for i, _ in preds[j]:
                v = max(v, x[i] + w[i] + gap_of(i, j, lam))
            x[j] = q_up(max(v, m_lo), o[j])
        return x

    def right_pack(lam):
        x = [0.0] * n
        for i in reversed(order):
            v = size - m_hi - w[i]
            for j, _ in succs[i]:
                v = min(v, x[j] - w[i] - gap_of(i, j, lam))
            x[i] = q_dn(v, o[i])
        return x

    def fits(lam):
        x = left_pack(lam)
        return all(x[i] + w[i] <= size - m_hi + EPS for i in range(n))

    xs_ = left_pack(1.0)
    need = max(xs_[i] + w[i] for i in range(n)) + m_hi - size
    if fits(1.0):
        lam = 1.0
    elif not fits(0.0):
        raise SystemExit(f"axis {ax}: even min_gap does not fit (extent {hi - lo:.2f} in {size - m_lo - m_hi:.2f})")
    else:
        a, b = 0.0, 1.0
        for _ in range(nlam):
            c = (a + b) / 2
            if fits(c):
                a = c
            else:
                b = c
        lam = a
    L = left_pack(lam)
    R = right_pack(lam)
    # targets: stretch origins over the free interval
    omax = max(o)
    free_hi = size - m_hi
    k = ((free_hi - m_lo) - (hi - lo)) / max(omax - lo, 1e-9) if omax > lo else 0.0
    x = [0.0] * n
    for j in order:
        tgt = m_lo + (o[j] - lo) * (1.0 + max(k, 0.0)) if k >= 0 else o[j]
        v = max(L[j], tgt)
        for i, _ in preds[j]:
            v = max(v, x[i] + w[i] + gap_of(i, j, lam))
        v = q_up(v, o[j])
        v = min(v, R[j]) if R[j] >= L[j] else v
        # re-check against predecessors after the clamp
        for i, _ in preds[j]:
            req = x[i] + w[i] + gap_of(i, j, lam)
            if v < req - EPS:
                v = q_up(req, o[j])
        x[j] = v
    return x, lam, max(need, 0.0)


def verify(old, new, W, H, margin_ok=True, free=()):
    """no overlap, size inside outline, per-axis order kept for every pair that was separated on that axis (pairs that involve a macro in
    `free` - moved by the band keep-clear pass on purpose - are exempt from the order test only)."""
    errs = []
    for i, (a, b) in enumerate(zip(old, new)):
        if b[0] < -EPS or b[1] < -EPS or b[2] > W + EPS or b[3] > H + EPS:
            errs.append(f"macro {i} leaves outline {b}")
        if abs((b[2] - b[0]) - (a[2] - a[0])) > EPS or abs((b[3] - b[1]) - (a[3] - a[1])) > EPS:
            errs.append(f"macro {i} size changed")
    for i, j in overlap_pairs(new):
        errs.append(f"overlap {i} {j}")
    n = len(old)
    for i in range(n):
        for j in range(n):
            if i == j or i in free or j in free:
                continue
            for ax in (0, 1):
                if old[i][ax + 2] <= old[j][ax] + EPS and not (new[i][ax + 2] <= new[j][ax] + EPS):
                    # i left of j originally and ranges overlapped in the other axis -> order must be kept
                    o = 1 - ax
                    if old[i][o] < old[j][o + 2] - EPS and old[j][o] < old[i][o + 2] - EPS:
                        errs.append(f"order crossed ax{ax} {i} {j}")
    return errs


FOLLOW_RADIUS = 60.0
TAP_SEARCH = 1500          # ring search in 1.08 um steps: nearest legal tap site within ~1600 um


def nearest_disp(pt, rs, disp):
    """displacement of the macro nearest to pt; None when no macro is within FOLLOW_RADIUS (item stays put)."""
    best, bd = None, FOLLOW_RADIUS * FOLLOW_RADIUS
    for r, d in zip(rs, disp):
        dx = max(r[0] - pt[0], 0, pt[0] - r[2])
        dy = max(r[1] - pt[1], 0, pt[1] - r[3])
        v = dx * dx + dy * dy
        if v <= bd:
            bd, best = v, d
    return best


import re


def _match(inst, pat):
    """a hot-channel side names one macro (exact inst) or a group (fnmatch pattern, e.g. 'u_cap*')."""
    import fnmatch
    return inst == pat or fnmatch.fnmatchcase(inst, pat)


def channel_width(rs_a, rs_b, ax):
    """smallest facing gap along ax between any macro of side A and any macro of side B that overlap in the other axis
    (None when no pair faces each other)."""
    o = 1 - ax
    best = None
    for a in rs_a:
        for b in rs_b:
            if min(a[o + 2], b[o + 2]) - max(a[o], b[o]) <= EPS:
                continue
            g = max(b[ax] - a[ax + 2], a[ax] - b[ax + 2])
            if g < -EPS:
                continue
            best = g if best is None else min(best, g)
    return best


def hot_channel_report(ms, old, new, demand, hot_factor):
    """per requested hot channel: width before / after the spread and the width asked for (before x demand/capacity x factor)."""
    out = []
    for ax in (0, 1):
        for e in (demand or {}).get("xy"[ax], []):
            if not e.get("capacity"):
                continue
            ia = [k for k, m in enumerate(ms) if _match(m["inst"], e["a"])]
            ib = [k for k, m in enumerate(ms) if _match(m["inst"], e["b"])]
            b0 = channel_width([old[k] for k in ia], [old[k] for k in ib], ax)
            b1 = channel_width([new[k] for k in ia], [new[k] for k in ib], ax)
            h = e["demand"] / e["capacity"] * hot_factor
            out.append({"axis": "xy"[ax], "a": e["a"], "b": e["b"], "macros_a": len(ia), "macros_b": len(ib),
                        "before_um": None if b0 is None else round(b0, 3), "after_um": None if b1 is None else round(b1, 3),
                        "ratio_x_factor": round(h, 4), "asked_um": None if b0 is None else round(b0 * h, 3)})
    return out


def hot_channel_errors(rep):
    """a requested hot channel that did not grow (or was not found) is an error: the row would claim a widening it does not have."""
    errs = []
    for r in rep:
        tag = "%s %s|%s" % (r["axis"], r["a"], r["b"])
        if r["before_um"] is None or r["after_um"] is None:
            errs.append("hot channel %s: no facing macro pair (a=%d b=%d macros)" % (tag, r["macros_a"], r["macros_b"]))
        elif r["ratio_x_factor"] > 1.0 and r["after_um"] <= r["before_um"] + EPS:
            errs.append("hot channel %s did not grow: %.2f -> %.2f um (asked %.2f)" % (tag, r["before_um"], r["after_um"], r["asked_um"]))
    return errs


def port_window_errors(t_before, t_after, partner=None):
    """every bus window (face, window_um, layers, order, width, dir) of the row must equal the plan's, and equal the routed partner's
    window when `partner` {bus: [lo, hi]} is given: a bus whose window differs from the routed neighbour's cannot connect (t4X4: 915.84 um)."""
    errs = []
    b0 = {b["name"]: b for b in t_before.get("buses", [])}
    b1 = {b["name"]: b for b in t_after.get("buses", [])}
    for n in sorted(set(b0) | set(b1)):
        if n not in b0 or n not in b1:
            errs.append("bus %s %s" % (n, "added" if n not in b0 else "removed"))
            continue
        for k in ("face", "window_um", "layers", "order", "width", "dir"):
            if b0[n].get(k) != b1[n].get(k):
                errs.append("bus %s %s %s -> %s" % (n, k, b0[n].get(k), b1[n].get(k)))
    for n, w in (partner or {}).items():
        if n not in b1:
            errs.append("partner window for unknown bus %s" % n)
        elif any(abs(float(x) - float(y)) > 1e-6 for x, y in zip(b1[n]["window_um"], w)) or len(w) != 2:
            errs.append("bus %s window %s != routed partner %s" % (n, b1[n]["window_um"], w))
    return errs


def anchor_partition_origins(P, tn, grow):
    """outline growth is at the high local edge.  A partition that mirrors an axis (MY: x, MX: y, R180: both) would see its die-frame pin
    windows move by the growth; shift its origin by -growth along that axis so every window stays where the routed neighbours expect it
    (extend mode).  Other orientations with growth are an error.  -> ([[partition, old origin, new origin]], [errors])"""
    flips = {"R0": (0, 0), "MY": (1, 0), "MX": (0, 1), "R180": (1, 1)}
    out, errs = [], []
    if not (grow[0] or grow[1]):
        return out, errs
    for p in P.get("partitions", []):
        if p.get("type") != tn:
            continue
        f = flips.get(p.get("orient", "R0"))
        if f is None:
            errs.append("partition %s orient %s: growth would move its pin windows" % (p.get("name"), p.get("orient")))
            continue
        o = list(p["origin_um"])
        n = [round(o[0] - f[0] * grow[0], 4), round(o[1] - f[1] * grow[1], 4)]
        if n != o:
            p["origin_um"] = n
            out.append([p.get("name"), o, n])
    return out, errs


def grown_box_overlaps(P, tn, old_outline, old_origins=None):
    """die-frame boxes of every partition of the type (origin + outline, after growth and origin shift) against every other partition: the
    pairs that overlap NOW and did not with the OLD outline at the OLD origins (old_origins: {partition name: origin}; default the current ones).
    Reported, not fatal: the die is moved afterwards (WIDEN-NOW rule 3).  -> [{"part", "other", "dx_um", "dy_um"}] (overlap extents)"""
    pt = P.get("partition_types", {})
    old_origins = old_origins or {}

    def box(p, outline=None, origin=None):
        o = outline or pt.get(p.get("type"), {}).get("outline_um")
        if not o:
            return None
        org = origin or p["origin_um"]
        w, h = (o[1], o[0]) if p.get("orient") in ("R90", "R270", "MXR90", "MYR90") else (o[0], o[1])
        return (org[0], org[1], org[0] + w, org[1] + h)

    def inter(a, b):
        return min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    out = []
    parts = P.get("partitions", [])
    boxes = [(p, box(p), box(p, old_outline, old_origins.get(p.get("name"))) if p.get("type") == tn else box(p)) for p in parts]
    for p, bx, bo in boxes:
        if p.get("type") != tn or bx is None:
            continue
        for q, bq, bqo in boxes:
            if q is p or bq is None:
                continue
            dx, dy = inter(bx, bq)
            if dx > 1e-6 and dy > 1e-6:
                ox, oy = inter(bo, bqo) if bo and bqo else (0, 0)
                if not (ox > 1e-6 and oy > 1e-6):
                    out.append({"part": p.get("name"), "other": q.get("name"), "dx_um": round(dx, 3), "dy_um": round(dy, 3)})
    return out


def shift_port_records(P, tn, bus, new_win):
    """plan['ports'] records (die frame) that name this bus of a partition of this type and still hold its OLD window are moved with it
    (R0 partitions: die = origin + local along the face's axis), so the port record and the type agree.  -> [[id, old, new]]"""
    out = []
    axis = 0 if bus["face"] in ("N", "S") else 1
    old = bus["window_um"]
    for part in P.get("partitions", []):
        if part.get("type") != tn or part.get("orient", "R0") != "R0":
            continue
        o = part["origin_um"][axis]
        for r in P.get("ports", []):
            for end in ("src", "dst"):
                e = r.get(end) or {}
                if e.get("bus") == bus["name"] and e.get("part") == part["name"] and r["face"] == bus["face"] and \
                        all(abs(x - (y + o)) < 0.01 for x, y in zip(r["window_um"], old)):
                    nw = [round(new_win[0] + o, 3), round(new_win[1] + o, 3)]
                    out.append([r["id"], list(r["window_um"]), nw])
                    r["window_um"] = nw
    return out


def array_key(m):
    """memory bank key: inst without its trailing .u_mem and the last .g_m[k](.g_x) level; None for non-memory macros."""
    if not str(m.get("module", "")).startswith(("ot_sram_", "ot_rom_")):
        return None
    base = m["inst"].rsplit(".u_mem", 1)[0]
    return (m.get("module"), re.sub(r"\.g_\w+\[\d+\](\.g_\w+)?$", "", base))


def make_units(old, group_gap, ms=None, mode="mem"):
    """abutted macros (facing gap <= group_gap with overlapping span) form one rigid group; a group box that would
    contain another macro absorbs it.  returns list of member-index lists."""
    n = len(old)
    par = list(range(n))

    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for i in range(n):
        for j in range(i + 1, n):
            a, b = old[i], old[j]
            ox = min(a[2], b[2]) - max(a[0], b[0])
            oy = min(a[3], b[3]) - max(a[1], b[1])
            gx = max(b[0] - a[2], a[0] - b[2])
            gy = max(b[1] - a[3], a[1] - b[3])
            if mode == "none":
                continue
            if mode == "mem" and (array_key(ms[i]) is None or array_key(ms[i]) != array_key(ms[j])):
                continue
            if (oy > EPS and gx <= group_gap + EPS) or (ox > EPS and gy <= group_gap + EPS):
                par[f(i)] = f(j)
    while True:
        groups = {}
        for i in range(n):
            groups.setdefault(f(i), []).append(i)
        boxes = {r: (min(old[i][0] for i in mem), min(old[i][1] for i in mem), max(old[i][2] for i in mem), max(old[i][3] for i in mem))
                 for r, mem in groups.items()}
        changed = False
        roots = list(groups)
        for a_i in range(len(roots)):
            for b_i in range(a_i + 1, len(roots)):
                a, b = boxes[roots[a_i]], boxes[roots[b_i]]
                if f(roots[a_i]) != f(roots[b_i]) and (len(groups[roots[a_i]]) > 1 or len(groups[roots[b_i]]) > 1) \
                        and a[0] < b[2] - EPS and b[0] < a[2] - EPS and a[1] < b[3] - EPS and b[1] < a[3] - EPS:
                    par[f(roots[a_i])] = f(roots[b_i])
                    changed = True
        if not changed:
            return list(groups.values())


def restack_columns(P, tn, max_add_x, gap=60.0, margin=34.56, inside=False):
    """fixed height, free width: a column (macros whose x ranges overlap) whose heights + gaps exceed the type height is split into
    chunks (cut where the bank, i.e. the instance path without its last component, changes); the first chunk stays, every other chunk becomes a
    NEW column inserted right after its source column (order and adjacency kept), later columns move east by the width added.  Macros of
    a chunk are stacked from the bottom margin with `gap`.  Mutates P (macro origins, outline width).
    -> {"added_x_um", "columns_split", "macros_moved", "errors"}"""
    t = P["partition_types"][tn]
    W, H = t["outline_um"]
    ms = macros_of(t)
    rs = [rect(m) for m in ms]
    order = sorted(range(len(ms)), key=lambda i: (rs[i][0], rs[i][1]))
    cols, cur_hi = [], None
    for i in order:                                       # x-interval clustering
        if cols and rs[i][0] < cur_hi - EPS:
            cols[-1].append(i)
            cur_hi = max(cur_hi, rs[i][2])
        else:
            cols.append([i])
            cur_hi = rs[i][2]
    cap = H - 2 * margin
    out = {"added_x_um": 0.0, "columns_split": 0, "macros_moved": 0, "errors": []}
    shift_after = []                                        # (x threshold, dx): columns with x0 >= threshold move east by dx
    new_pos = {}
    plan = []
    for c in cols:
        c.sort(key=lambda i: rs[i][1])
        hs = [rs[i][3] - rs[i][1] for i in c]
        if sum(hs) + gap * (len(c) - 1) <= cap + EPS:
            plan.append((c, []))
            continue
        chunks, cur, curh = [], [], 0.0
        key = lambda i: ms[i]["inst"].rsplit(".", 1)[0]
        for i in c:
            h = rs[i][3] - rs[i][1]
            need = curh + (gap if cur else 0.0) + h
            if cur and need > cap + EPS:
                cut = None                                   # prefer breaking where the bank changes (not at the very start)
                for k in range(len(cur) - 1, 0, -1):
                    if key(cur[k]) != key(cur[k - 1]):
                        cut = k
                        break
                if cut:
                    chunks.append(cur[:cut])
                    cur = cur[cut:]
                else:
                    chunks.append(cur)
                    cur = []
                curh = sum(rs[j][3] - rs[j][1] for j in cur) + gap * max(len(cur) - 1, 0)
            curh = curh + (gap if cur else 0.0) + h
            cur.append(i)
        if cur:
            chunks.append(cur)
        plan.append((chunks[0], chunks[1:]))
        out["columns_split"] += 1
    x_shift = 0.0
    need_x0 = None                                          # the next column must start at or right of this (previous new column + gap)
    for c, extra in plan:
        if need_x0 is not None and c:
            x_shift = max(x_shift, need_x0 - min(rs[i][0] for i in c))
            need_x0 = None
        for i in c:
            if x_shift:
                new_pos[i] = (rs[i][0] + x_shift, rs[i][1])
        col_hi = max(rs[i][2] for i in c) + x_shift if c else 0.0
        for ch in extra:
            w = max(rs[i][2] - rs[i][0] for i in ch)
            x0 = col_hi + gap
            y = margin
            for i in ch:
                new_pos[i] = (x0 + (w - (rs[i][2] - rs[i][0])) / 2.0, y)
                y += rs[i][3] - rs[i][1] + gap
            col_hi = x0 + w
            need_x0 = col_hi + gap
            out["macros_moved"] += len(ch)
    right = max([rs[i][2] + (new_pos[i][0] - rs[i][0] if i in new_pos else 0.0) for i in range(len(ms))] or [0.0])
    if inside:                                              # no widening: the new columns must fit in the slack right of the macros
        add = max(0.0, right + margin - W)
        if add > EPS:
            out["errors"].append("restack inside the %.2f um outline needs %.2f um more width" % (W, add))
            return out
        x_shift = 0.0
    else:
        x_shift = max(x_shift, right + margin - W, 0.0)       # the shifted columns AND the new columns' own extent
        if x_shift > max_add_x + EPS:
            out["errors"].append("restack needs %.2f um of width, only %.2f allowed" % (x_shift, max_add_x))
            return out
    for i, (x, y) in new_pos.items():
        ms[i]["origin_um"] = [round(x, 4), round(y, 4)]
    out["added_x_um"] = round(x_shift, 4)
    out["macros_moved"] = len(new_pos)
    if not inside:
        t["outline_um"] = [round(W + x_shift, 4), H]
    return out


def _cascade(newr, i, ax, sg, kr, gap, W, H, margin):
    """macro i is pushed along axis ax (0 x, 1 y) in direction sg (+1/-1) just out of the rect kr (gap kept); every macro that is then in
    its way (overlap in the other axis, gap kept) is pushed the same way, recursively.  Moves are multiples of the die lattice.
    -> ({index: d}, 0) (d along ax), or (None, shortage_um) when a macro would leave [margin, size - margin]."""
    size = (W, H)[ax]
    lo, hi = ax, ax + 2
    o = 1 - ax
    mv = {}
    r = newr[i]
    d = (q_up(kr[hi] + gap, r[lo]) - r[lo]) if sg > 0 else (q_dn(kr[lo] - gap - (r[hi] - r[lo]), r[lo]) - r[lo])
    if sg * d < 0:
        d = 0.0
    mv[i] = d
    work = [i]
    for _ in range(4 * len(newr) + 8):
        if not work:
            break
        m = work.pop()
        rm = newr[m]
        a_lo, a_hi = rm[lo] + mv[m], rm[hi] + mv[m]
        for j, rj in enumerate(newr):
            if j == m or not (rj[o] < rm[o + 2] + gap - EPS and rj[o + 2] > rm[o] - gap + EPS):
                continue
            dj = mv.get(j, 0.0)
            b_lo, b_hi = rj[lo] + dj, rj[hi] + dj
            if sg > 0:
                if rj[lo] + 0.0 < rm[lo] - EPS or b_lo >= a_hi + gap - EPS or b_hi <= a_lo:
                    continue
                need = q_up(a_hi + gap, rj[lo]) - rj[lo]
            else:
                if rj[hi] > rm[hi] + EPS or b_hi <= a_lo - gap + EPS or b_lo >= a_hi:
                    continue
                need = q_dn(a_lo - gap - (rj[hi] - rj[lo]), rj[lo]) - rj[lo]
            if sg * need > sg * dj + EPS:
                mv[j] = need
                work.append(j)
    short = 0.0
    for j, dj in mv.items():
        rj = newr[j]
        short = max(short, margin - (rj[lo] + dj), rj[hi] + dj - (size - margin))
    if short > EPS:
        return None, short
    return mv, 0.0


def keep_clear_pass(newr, rects, W, H, margin, gap, names=None, rounds=300):
    """after the spread: every macro within `gap` of one of the `rects` (type frame, x0,y0,x1,y1) is pushed out along one axis; macros
    in its way are pushed along (cascade, order kept), the cheapest of the four directions (least total move) that stays inside
    [margin, size - margin] is taken.  Repeats until no macro is within the gap of any rect (a push can run into another rect).
    Mutates newr (list of rect tuples).  -> (moves [(index, dx, dy)] net per macro, errors)."""
    errs = []
    start = list(newr)
    seen_err = set()
    for _ in range(rounds):
        hit = None
        cur_rects = rects(newr) if callable(rects) else rects
        for kn, kr in enumerate(cur_rects):
            for i, r in enumerate(newr):
                if r[0] < kr[2] + gap - EPS and r[2] > kr[0] - gap + EPS and r[1] < kr[3] + gap - EPS and r[3] > kr[1] - gap + EPS \
                        and (kn, i) not in seen_err:
                    hit = (kn, kr, i)
                    break
            if hit:
                break
        if not hit:
            break
        kn, kr, i = hit
        best = None
        short = {}
        for ax in (0, 1):
            for sg in (1, -1):
                mv, sh = _cascade(newr, i, ax, sg, kr, gap, W, H, margin)
                if mv is None:
                    short[("west", "east", "south", "north")[2 * ax + (1 if sg > 0 else 0)]] = round(sh, 2)
                if mv is not None:
                    cost = sum(abs(d) for d in mv.values())
                    if best is None or cost < best[0] - EPS:
                        best = (cost, ax, mv)
        if best is None:
            lab = ((names or {}).get(tuple(kr)) or getattr(rects, "names", {}).get(tuple(kr)) or "rect")
            errs.append("keep-clear band %s %s: macro %d cannot leave; the cascade runs out of room, short by (um, per side the macros would be pushed to): %s"
                        % (lab, [round(v, 2) for v in kr], i, short))
            seen_err.add((kn, i))
            continue
        _, ax, mv = best
        for j, dj in mv.items():
            r = list(newr[j])
            r[ax] += dj
            r[ax + 2] += dj
            newr[j] = tuple(r)
    else:
        errs.append("keep-clear: no fixed point after %d rounds (macros are pushed back and forth between bands: grow the outline or move a band)" % rounds)
    moves = [(i, newr[i][0] - start[i][0], newr[i][1] - start[i][1]) for i in range(len(newr))
             if abs(newr[i][0] - start[i][0]) > EPS or abs(newr[i][1] - start[i][1]) > EPS]
    return moves, errs


def spread(P, tn, floor=60.0, min_gap=4.32, margin=34.56, grow=(0.0, 0.0), demand=None, hot_factor=1.25, net_span=30.0,
           group_gap=6.5, group_mode="mem", keep_clear=None, no_spread=False, bands=True):
    """mutates P (caller passes a private copy); returns (type, macros, old_rects, new_rects, displacements, info)."""
    t = P["partition_types"][tn]
    if any(grow):
        t["outline_um"] = [round(t["outline_um"][0] + grow[0], 4), round(t["outline_um"][1] + grow[1], 4)]
    W, H = t["outline_um"]
    ms = macros_of(t)
    old = [rect(m) for m in ms]
    idx = {m["inst"]: i for i, m in enumerate(ms)}
    units = make_units(old, group_gap, ms, group_mode)
    uof = {}
    for u, mem in enumerate(units):
        for i in mem:
            uof[i] = u
    urect = [(min(old[i][0] for i in mem), min(old[i][1] for i in mem), max(old[i][2] for i in mem), max(old[i][3] for i in mem))
             for mem in units]
    info = {"units": len(units), "macros": len(ms), "grouped_macros": sum(len(m) for m in units if len(m) > 1)}
    cur = list(urect)
    for ax, size in (() if no_spread else ((0, W), (1, H))):
        hot = {}
        for e in (demand or {}).get("xy"[ax], []):
            if not e.get("capacity"):
                continue
            ia = [k for k, m in enumerate(ms) if _match(m["inst"], e["a"])]
            ib = [k for k, m in enumerate(ms) if _match(m["inst"], e["b"])]
            for ka in ia:
                for kb in ib:
                    if uof[ka] != uof[kb]:
                        i, j = uof[ka], uof[kb]
                        hot[(i, j)] = hot[(j, i)] = e["demand"] / e["capacity"] * hot_factor
        reqw = {}
        for c in (demand or {}).get("cuts", []):
            if c["axis"] != "xy"[ax]:
                continue
            o_ = 1 - ax
            lo_r, hi_r = c.get("range", [-1e9, 1e9])
            found = 0
            for i in range(len(urect)):
                for j in range(len(urect)):
                    a, b = urect[i], urect[j]
                    if a[ax + 2] <= c["pos"] <= b[ax] and a[ax + 2] <= b[ax] + EPS and b[o_] < hi_r and b[o_ + 2] > lo_r \
                            and a[o_] < hi_r and a[o_ + 2] > lo_r and min(a[o_ + 2], b[o_ + 2]) - max(a[o_], b[o_]) > EPS:
                        reqw[(i, j)] = max(reqw.get((i, j), 0.0), c["width_um"])
                        found += 1
            info.setdefault("cuts_applied", []).append({"axis": c["axis"], "pos": c["pos"], "pairs": found})
            if not found:                                   # a macro straddling the cut gets no pair, no width: fail closed
                info.setdefault("cut_errors", []).append("cut %s=%s width %s finds no macro pair (a macro straddles it, or nothing faces across it)" % (c["axis"], c["pos"], c.get("width_um")))
        x, lam, need = spread_axis(cur, size, ax, floor, min_gap, margin, hot, net_span, ro=urect, reqw=reqw)
        info["floor_scale_" + "xy"[ax]] = round(lam, 4)
        info["growth_needed_for_full_floor_" + "xy"[ax] + "_um"] = round(need, 2)
        new = []
        for i, r in enumerate(cur):
            r2 = list(r)
            wd = r[ax + 2] - r[ax]
            r2[ax], r2[ax + 2] = x[i], x[i] + wd
            new.append(tuple(r2))
        cur = new
    udisp = [(c[0] - o[0], c[1] - o[1]) for c, o in zip(cur, urect)]
    disp = [udisp[uof[i]] for i in range(len(ms))]
    newr = [(o[0] + d[0], o[1] + d[1], o[2] + d[0], o[3] + d[1]) for o, d in zip(old, disp)]
    kmoves_idx = []
    static = [list(r) for r in (keep_clear or [])]
    fn = None
    if bands and _bands.band_rects(t, BAND_BUSES):
        class _Fn:
            names = {}

            def __call__(self, nr):
                rs, nm = _bands.failing_rects(t, _bands.macro_boxes(t, nr), BAND_BUSES)
                self.names.update(nm)
                return static + rs
        fn = _Fn()
    if static or fn:
        kmoves, kerrs = keep_clear_pass(newr, fn or static, W, H, margin, min_gap)
        kmoves_idx = kmoves
        info["keep_clear_moves"] = [[ms[i]["inst"], dx, dy] for i, dx, dy in kmoves]
        if kerrs:
            info["keep_clear_errors"] = kerrs
        disp = [(newr[i][0] - old[i][0], newr[i][1] - old[i][1]) for i in range(len(ms))]
    errs = verify(old, newr, W, H, free={i for i, _, _ in kmoves_idx})
    if errs:
        raise SystemExit("verify failed: " + "; ".join(errs[:10]))
    for ax, size in ((0, W), (1, H)):
        lo0 = min(r[ax] for r in old)
        hi0 = max(r[ax + 2] for r in old)
        lim_lo, lim_hi = min(margin, lo0), min(margin, size - hi0)
        for r in newr:
            if r[ax] < lim_lo - EPS or r[ax + 2] > size - lim_hi + EPS:
                raise SystemExit("margin violated on axis %d: %s" % (ax, r))
    for m, d in zip(ms, disp):
        m["origin_um"] = [round(m["origin_um"][0] + d[0], 4), round(m["origin_um"][1] + d[1], 4)]
    info["hot_channels"] = hot_channel_report(ms, old, newr, demand, hot_factor)
    return t, ms, old, newr, disp, info


def _shift_pts(lst, getter, setter, rs, disp):
    n = 0
    for p in lst:
        xy = getter(p)
        if xy is None:
            continue
        d = nearest_disp(xy, rs, disp)
        if d and (abs(d[0]) > EPS or abs(d[1]) > EPS):
            setter(p, [round(xy[0] + d[0], 4), round(xy[1] + d[1], 4)])
            n += 1
    return n


def _site_xy(v):
    """the mutable [x, y] list of a relay site: a plain list or a dict holding xy / xy_um; None for any other shape.
    (tuples are refused: they cannot be moved in place.)"""
    if isinstance(v, dict):
        v = v.get("xy", v.get("xy_um"))
    if isinstance(v, list) and len(v) == 2 and all(isinstance(c, (int, float)) for c in v):
        return v
    return None


def sink_follow_disp(base_state, rs_old, disp, names, step=1.08):
    """displacement for each named tap from the sinks it fed in the BASE placement: every base sink is owned by the nearest
    macro (any distance), the tap moves by the weight-averaged displacement of its sinks' owners, snapped to the 1.08 um tap
    lattice so it keeps its site phase.  A tap that fed no sink is absent from the result (falls back to the 60 um rule).
    returns {name: (dx, dy)}"""
    import numpy as np
    taps = base_state["taps"]
    if not taps or not base_state["sinks"]:
        return {}
    S_, W_, near, _ = _assign([(x, y) for _, x, y in taps], base_state["sinks"])
    R = np.array(rs_old, float)
    D = np.array(disp, float)
    owner = np.zeros(len(S_), int)
    for i, (x, y) in enumerate(S_):
        dx = np.maximum(np.maximum(R[:, 0] - x, 0), x - R[:, 2])
        dy = np.maximum(np.maximum(R[:, 1] - y, 0), y - R[:, 3])
        owner[i] = int(np.argmin(dx * dx + dy * dy))
    out = {}
    for k, (name, _, _) in enumerate(taps):
        idx = np.where(near == k)[0]
        if not len(idx) or name not in names:
            continue
        w = W_[idx]
        d = (D[owner[idx]] * w[:, None]).sum(0) / w.sum()
        out[name] = (round(round(d[0] / step) * step, 4), round(round(d[1] / step) * step, 4))
    return out


def move_followers(t, rs_old, disp, tap_disp=None):
    """positions that depend on macro positions move with the nearest macro (then legalised by legalise_taps)."""
    c = t.get("clock", {})
    cnt = {}
    g = lambda k: (lambda p: p.get(k))
    def s(k): 
        def f(p, v): p[k] = v
        return f
    tap_disp = tap_disp or {}
    nsink = 0
    for p in list(c.get("taps", [])) + [q for q in c.get("added_taps", []) if isinstance(q, dict)]:
        if "xy" in p and p.get("kind") != "core" and p.get("name") in tap_disp:
            dx, dy = tap_disp[p["name"]]
            p["xy"] = [round(p["xy"][0] + dx, 4), round(p["xy"][1] + dy, 4)]
            nsink += 1
    cnt["taps_by_sinks"] = nsink
    rest = lambda lst: [p for p in lst if "xy" in p and not (p.get("kind") != "core" and p.get("name") in tap_disp)]
    cnt["taps"] = _shift_pts(rest(c.get("taps", [])), g("xy"), s("xy"), rs_old, disp)
    cnt["added_taps"] = _shift_pts(rest([p for p in c.get("added_taps", []) if isinstance(p, dict)]), g("xy"), s("xy"), rs_old, disp)
    for key in ("sink_sites_um", "reach_fix_sinks"):
        lst = c.get(key, [])
        n = 0
        for p in lst:
            d = nearest_disp(p, rs_old, disp)
            if d and (abs(d[0]) > EPS or abs(d[1]) > EPS):
                p[0] = round(p[0] + d[0], 4)
                p[1] = round(p[1] + d[1], 4)
                n += 1
        cnt[key] = n
    lc = c.get("landing_contract", {}) or {}
    cnt["collector_children"] = _shift_pts(lc.get("collector_children", []), g("xy_um"), s("xy_um"), rs_old, disp)
    ct = lc.get("collector_tree") or {}
    cnt["tree_relays"] = _shift_pts(ct.get("relays", []), g("xy"), s("xy"), rs_old, disp)
    cnt["tree_core_resets"] = _shift_pts(ct.get("core_resets", []), g("xy"), s("xy"), rs_old, disp)
    n = 0
    for cs in t.get("count_straps", []):
        for p in cs.get("sites_um", []):
            d = nearest_disp(p, rs_old, disp)
            if d and (abs(d[0]) > EPS or abs(d[1]) > EPS):
                p[0] = round(p[0] + d[0], 4); p[1] = round(p[1] + d[1], 4); n += 1
    cnt["count_strap_sites"] = n
    n = 0
    for p in (t.get("reset") or {}).get("local_taps_um", []) or []:
        d = nearest_disp(p, rs_old, disp)
        if d and (abs(d[0]) > EPS or abs(d[1]) > EPS):
            p[0] = round(p[0] + d[0], 4); p[1] = round(p[1] + d[1], 4); n += 1
    cnt["reset_local_taps"] = n
    n = 0
    for k, v in (t.get("relay_sites") or {}).items():
        v = _site_xy(v)
        if v is not None:
            d = nearest_disp(v, rs_old, disp)
            if d and (abs(d[0]) > EPS or abs(d[1]) > EPS):
                v[0] = round(v[0] + d[0], 4); v[1] = round(v[1] + d[1], 4); n += 1
    cnt["relay_sites"] = n
    return cnt


def _nearest_free_site(x, y, clear, w, h, taken, boxes, limit=None, eps=1e-8, max_pops=20000):
    """a legal 1.08-um tap site close to (x, y) (Manhattan): best-first search over 'escape' moves.  A candidate that is illegal moves out of
    the obstacle blocking it (box edge, taken tap square, outline margin) along one axis, onto the lattice x + i * 1.08; candidates are
    expanded in order of Manhattan distance from (x, y).  legal = inside the outline margin, >= clear per axis from every taken tap,
    not inside any box.  Reaches L-shaped escapes (clears one obstacle per axis step); never returns an illegal site.
    -> (d, x, y) or None when nothing legal within `limit` lattice steps (default TAP_SEARCH) or max_pops candidates."""
    import heapq
    import math
    limit = TAP_SEARCH if limit is None else limit
    lim = limit * 1.08
    step = 1.08

    def snap(v, v0):
        return round(v0 + round((v - v0) / step) * step, 4)

    def blocker(px, py):
        """-> list of candidate escape coordinates [(axis, value)], empty when (px, py) is legal."""
        out = []
        if px < clear - eps:
            out.append((0, clear - eps))
        if px > w - clear + eps:
            out.append((0, w - clear + eps))
        if py < clear - eps:
            out.append((1, clear - eps))
        if py > h - clear + eps:
            out.append((1, h - clear + eps))
        if out:
            return out
        for a_, b_ in taken:
            if abs(px - a_) < clear - eps and abs(py - b_) < clear - eps:
                return [(0, a_ - clear + eps), (0, a_ + clear - eps), (1, b_ - clear + eps), (1, b_ + clear - eps)]
        for a_, b_, c_, d_ in boxes:
            if a_ + eps < px < c_ - eps and b_ + eps < py < d_ - eps:
                return [(0, a_ + eps), (0, c_ - eps), (1, b_ + eps), (1, d_ - eps)]
        return []

    x = min(max(x, clear), w - clear)                # a target outside the outline (a tap moved with a far macro) starts at the margin
    y = min(max(y, clear), h - clear)
    start = (snap(x, x), snap(y, y))
    heap = [(0.0, start)]
    seen = {start}
    pops = 0
    while heap and pops < max_pops:
        d, (px, py) = heapq.heappop(heap)
        pops += 1
        esc = blocker(px, py)
        if not esc:
            return d, px, py
        for ax, v in esc:
            for dirn in (0, 1):                      # lattice sites on both sides of the edge, at or beyond it
                if ax == 0:
                    i = (math.floor if dirn == 0 else math.ceil)((v - x) / step + (-1e-9 if dirn == 0 else 1e-9))
                    c = (round(x + i * step, 4), py)
                else:
                    i = (math.floor if dirn == 0 else math.ceil)((v - y) / step + (-1e-9 if dirn == 0 else 1e-9))
                    c = (px, round(y + i * step, 4))
                if c in seen or abs(c[0] - x) > lim or abs(c[1] - y) > lim:
                    continue
                seen.add(c)
                heapq.heappush(heap, (abs(c[0] - x) + abs(c[1] - y), c))
    return None


def renumber_extra_relays(P, tn, here):
    """the spread changes the generated reset tree, so reset.extra_relays (stand-ins planned on the old tree) go stale: names must lie beyond the
    new highest generated rst_rl_<k> and each parent must be a relay of depth-1.  Renumber the names (references follow) and prove the tree
    builds; when the parents are stale too, DROP the declared stand-ins (reanchor_grown --standins declares new ones on the new tree).
    -> (mapping {old: new}, error or None, number of dropped stand-ins)"""
    import re
    t = P["partition_types"][tn]
    rows = (t.get("reset") or {}).get("extra_relays") or []
    if not rows:
        return {}, None, 0
    sys.path.insert(0, str(here))
    import reset_tree as RT
    import schema
    try:
        RT.for_type(schema.Plan(P), tn)
        return {}, None, 0
    except RT.ResetError as ex:
        m = re.search(r"highest rst_rl_(\d+)", str(ex))
        if "extra_relays" not in str(ex):
            return {}, str(ex)[:400], 0
        top = int(m.group(1)) if m else None
    if top is None:                                           # a parent is no relay of the new tree (not just a name clash): drop the stand-ins
        saved = copy.deepcopy(t)
        P["partition_types"][tn]["reset"]["extra_relays"] = []
        try:
            RT.for_type(schema.Plan(P), tn)
        except RT.ResetError as ex2:
            P["partition_types"][tn] = saved
            return {}, str(ex2)[:400], 0
        return {}, None, len(rows)
    names = [r["name"] for r in rows]
    mp = {n: "rst_rl_%d" % (top + 1 + i) for i, n in enumerate(sorted(names, key=lambda n: int(n.rsplit("_", 1)[1])))}
    saved = copy.deepcopy(t)
    txt = json.dumps(t)
    txt = re.sub(r'"(rst_rl_\d+)"', lambda g: '"%s"' % mp.get(g.group(1), g.group(1)), txt)
    P["partition_types"][tn] = json.loads(txt)
    try:
        RT.for_type(schema.Plan(P), tn)
        return mp, None, 0
    except RT.ResetError:
        pass
    P["partition_types"][tn] = saved                          # stale parents: drop the declared stand-ins
    P["partition_types"][tn]["reset"]["extra_relays"] = []
    try:
        RT.for_type(schema.Plan(P), tn)
    except RT.ResetError as ex:
        return {}, str(ex)[:400], len(rows)
    return {}, None, len(rows)


def legalise_relay_sites(t):
    """relay sites moved with the nearest macro can land on another macro; move those to the nearest free site (1.08 um lattice from the site,
    so the site-grid residue is kept).  -> (moved [(key, from, to)], nolegal [(key, xy)])"""
    rs = halo_rects(t)
    w, h = t["outline_um"]
    moved, nolegal = [], []
    for k, v in (t.get("relay_sites") or {}).items():
        xy = _site_xy(v)
        if xy is None or not _on_macro(xy, rs, 0.0):
            continue
        r = _nearest_free_site(xy[0], xy[1], 0.0, w, h, [], rs)
        if r is None:
            nolegal.append((k, list(xy)))
            continue
        old = list(xy)
        xy[0], xy[1] = round(r[1], 4), round(r[2], 4)
        moved.append((k, old, list(xy)))
    return moved, nolegal


def legalise_reset_taps(P, tn, here):
    """reset.local_taps_um that reset_tree refuses ('blocked' / outside the interior) move to the nearest legal site
    (reset_tree._free with the type's own blockages).  -> (moved [(i, from, to)], nolegal [(i, xy)])"""
    t = P["partition_types"][tn]
    pts = (t.get("reset") or {}).get("local_taps_um") or []
    if not pts:
        return [], []
    sys.path.insert(0, str(here))
    import reset_tree as RT
    import schema
    pl = schema.Plan(P)
    w, h = t["outline_um"]
    c = RT.CLEAR_UM
    boxes = RT.blockages(t)
    out_box = (c, c, w - c, h - c)
    moved, nolegal = [], []
    for i, p in enumerate(pts):
        x, y = map(float, p)
        if RT._free((x, y), boxes, out_box):
            continue
        extra = []                                           # sites _free refused after the box search accepted them
        site = None
        for _ in range(40):
            r = _nearest_free_site(x, y, c, w, h, [], boxes + extra)
            if r is None:
                break
            if RT._free((r[1], r[2]), boxes, out_box):
                site = (r[1], r[2])
                break
            extra.append((r[1] - 0.6, r[2] - 0.6, r[1] + 0.6, r[2] + 0.6))
        if site is None:
            nolegal.append((i, [x, y]))
        else:
            pts[i] = [site[0], site[1]]
            moved.append((i, [x, y], list(pts[i])))
    return moved, nolegal


def legalise_taps(P, tn, here):
    """taps that fall inside a macro halo / outside the outline: nearest legal 1.08 um site (schema/placement_obstacles)."""
    import numpy as np
    sys.path.insert(0, str(here))
    import schema
    from placement_obstacles import placement_boxes
    t = P["partition_types"][tn]
    ck = t["clock"]
    pl = schema.Plan(P)
    clear = schema.type_tap_clear(t)
    w, h = t["outline_um"]
    eps = 1e-8
    boxes = list(placement_boxes(t, halo=clear).values()) + [(a - clear, b - clear, c + clear, d + clear) for a, b, c, d in ck.get("keepouts_um", [])]
    taken = [(x, y) for _, x, y, _ in schema.core_taps(pl, tn)]
    taken += [tuple(map(float, p)) for p in (t.get("reset") or {}).get("local_taps_um", []) or []]     # reset_tree: no clock tap on a local reset tap
    if "grid" in str(ck.get("tap_mode", "")):
        taken += [(x, y) for _, x, y in schema._grid_taps(pl, tn)]      # R4 grid taps are derived from the plan: fixed obstacles

    def legal(x, y):
        return (clear - eps <= x <= w - clear + eps and clear - eps <= y <= h - clear + eps
                and not any(abs(x - a) < clear - eps and abs(y - b) < clear - eps for a, b in taken)
                and not any(a + eps < x < c - eps and b + eps < y < d - eps for a, b, c, d in boxes))
    fixed, nolegal = [], []
    for p in [p for p in ck["taps"] if p.get("kind") != "core" and "xy" in p] + [p for p in ck.get("added_taps", []) if "xy" in p]:
        x, y = p["xy"]
        if not legal(x, y):
            best = _nearest_free_site(x, y, clear, w, h, taken, boxes)
            if best:
                p["xy"] = [best[1], best[2]]
                fixed.append((p.get("name"), [x, y], p["xy"]))
            else:
                nolegal.append((p.get("name"), [x, y]))
        taken.append(tuple(p["xy"]))
    return fixed, nolegal


FT_HOP_LIMIT = 405.0          # die.ft_station_max_um default (ruling 9.4); a longer ORIGINAL hop is not made worse
FT_CLEAR = 2.16


def halo_rects(t):
    """macro boxes grown by the macro's own halo_um (0 when absent)."""
    out = []
    for m in macros_of(t):
        r = rect(m)
        g = float(m.get("halo_um") or 0.0)
        out.append((r[0] - g, r[1] - g, r[2] + g, r[3] + g))
    return out


def _on_macro(p, rs, clear=FT_CLEAR):
    return any(r[0] - clear < p[0] < r[2] + clear and r[1] - clear < p[1] < r[3] + clear for r in rs)


def _man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def station_chains(t):
    """(label, regs list, [start anchor or None], [end anchor or None]) for ft_slots[].regs_um and internal_stations[].regs_um
    (endpoints from_um / to_um are fixed anchors).  The lists are the plan's own, edited in place."""
    out = []
    for k, sl in enumerate(t.get("ft_slots", [])):
        if sl.get("regs_um"):
            out.append(("ft%d:%s" % (k, sl.get("name")), sl["regs_um"], None, None))
    for k, e in enumerate(t.get("internal_stations") or []):
        if e.get("regs_um"):
            out.append(("is%d:%s" % (k, e.get("conn") or k), e["regs_um"], e.get("from_um"), e.get("to_um")))
    return out


def nudge_edge_bit_sites(t, reach=60.0):
    """a bit site whose cell footprint (x..x+w, y..y+h) touches or overlaps a macro (closed box) is an overlap for ft_bit_sites.check_placed_macros.
    Move it along x (same y) to the nearest position, on the 0.054 um site grid, whose footprint is clear of every macro and of every other
    bit site's footprint.  -> number moved (a site with no such position within `reach` stays and is reported by row_errors / ft_site_conflicts)."""
    rs = [(a - 1e-3, b - 1e-3, c + 1e-3, d + 1e-3) for a, b, c, d in halo_rects(t)]
    groups = list(_bit_groups(t))
    occ = {}
    for kind, k, g in groups:
        w, h = g.get("bit_site_cell_um") or (1.404, 0.27)
        for st in g["bit_sites_um"]:
            for p in st:
                occ.setdefault(round(p[1] / 0.27), []).append((p, w, h))

    def clear(x, y, w, h, me):
        if any(a < x + w and x < c and b < y + h and y < d for a, b, c, d in rs):
            return False
        for r in (round(y / 0.27) - 1, round(y / 0.27), round(y / 0.27) + 1):
            for p, w2, h2 in occ.get(r, ()):
                if p is not me and p[0] < x + w - 1e-9 and x < p[0] + w2 - 1e-9 and p[1] < y + h - 1e-9 and y < p[1] + h2 - 1e-9:
                    return False
        return True

    n = 0
    for kind, k, g in groups:
        w, h = g.get("bit_site_cell_um") or (1.404, 0.27)
        for st in g["bit_sites_um"]:
            for p in st:
                if clear(p[0], p[1], w, h, p) or not any(a < p[0] + w and p[0] < c and b < p[1] + h and p[1] < d for a, b, c, d in rs):
                    continue
                for i in range(1, int(reach / 0.054) + 1):
                    for sgn in (-1, 1):
                        x = round(p[0] + sgn * i * 0.054, 4)
                        if 0 <= x and x + w <= t["outline_um"][0] and clear(x, p[1], w, h, p):
                            p[0] = x
                            n += 1
                            break
                    else:
                        continue
                    break
    return n


def ft_site_conflicts(t, clear=FT_CLEAR):
    """explicit ft / station / bit sites that lie on a macro box (+clear): reported, see fix_ft_stations."""
    rs = halo_rects(t)
    out = []
    for sl in t.get("ft_slots", []):
        for p in sl.get("regs_um", []) or []:
            if _on_macro(p, rs, clear):
                out.append((sl.get("name"), "regs_um", p))
        for bit in sl.get("bit_sites_um", []) or []:
            for p in bit:
                if _on_macro(p, rs, 1e-6):         # a site exactly ON a macro edge overlaps for ft_bit_sites.check_placed_macros (closed box)
                    out.append((sl.get("name"), "bit_sites_um", p))
    return out


def _orig_map(orig):
    """label -> (regs, a, b) of the ORIGINAL chains; `orig` is the original type dict or just its ft_slots list."""
    return {lab: (r, a, b) for lab, r, a, b in station_chains(orig if isinstance(orig, dict) else {"ft_slots": orig})}


def fix_ft_stations(t, orig, limit=FT_HOP_LIMIT, radius=260.0, step=2.16):
    """station regs (ft_slots and internal_stations) that fall on a moved macro (+ its halo) move to the nearest free site
    (x/y search, nearest first) such that the hops to both chain neighbours - and to the fixed from_um / to_um anchors of an
    internal station - stay <= max(limit, the original hop).  Legal stations are never touched.  returns (moved, failed)."""
    rs = halo_rects(t)
    W, H = t["outline_um"]
    om = _orig_map(orig)
    moved, failed = [], []
    for lab, regs, a0, b0 in station_chains(t):
        o_regs, oa, ob = om.get(lab, (regs, a0, b0))
        o_regs = o_regs if len(o_regs) == len(regs) else regs
        if lab.startswith("is") and not (a0 and b0):
            failed.extend((lab, i, list(p)) for i, p in enumerate(regs) if _on_macro(p, rs))
            continue                                    # no hop limit without both anchors: never move, row_errors stops it

        def cap(i, j):
            if j == -1:
                return max(limit, _man(o_regs[i], oa)) if oa else None
            if j == len(regs):
                return max(limit, _man(o_regs[i], ob)) if ob else None
            return max(limit, _man(o_regs[i], o_regs[j]))
        for i, p in enumerate(regs):
            if not _on_macro(p, rs):
                continue
            nb = []
            for j in (i - 1, i + 1):
                if 0 <= j < len(regs):
                    nb.append((regs[j], cap(i, j)))
            if i == 0 and a0:
                nb.append((a0, cap(i, -1)))
            if i == len(regs) - 1 and b0:
                nb.append((b0, cap(i, len(regs))))
            best = None
            n = int(radius / step)
            for dx in range(-n, n + 1):
                for dy in range(-n, n + 1):
                    q = [round(p[0] + dx * step, 4), round(p[1] + dy * step, 4)]
                    d = abs(dx) + abs(dy)
                    if best is not None and d >= best[0]:
                        continue
                    if not (FT_CLEAR <= q[0] <= W - FT_CLEAR and FT_CLEAR <= q[1] <= H - FT_CLEAR) or _on_macro(q, rs):
                        continue
                    if all(_man(q, pt) <= c + EPS for pt, c in nb):
                        best = (d, q)
            if best:
                moved.append((lab, i, list(p), best[1]))
                regs[i] = best[1]
            else:
                failed.append((lab, i, list(p)))
    return moved, failed


def _bit_groups(t):
    """pseudo-slots (dicts legalize_slots accepts) for every explicit bit-site list of the type: ft_slots[].bit_sites_um,
    internal_stations[].bit_sites_um and internal_stations[].face_bit_sites_um (one stage).  -> [(kind, index, pseudo-slot)]"""
    out = []
    for k, sl in enumerate(t.get("ft_slots", [])):
        if sl.get("bit_sites_um"):
            out.append(("ft", k, sl))
    for k, e in enumerate(t.get("internal_stations") or []):
        cell = e.get("bit_site_cell_um")
        if e.get("bit_sites_um"):
            out.append(("is", k, {"name": "is%d" % k, "bit_sites_um": e["bit_sites_um"], "bit_site_cell_um": cell}))
        if e.get("face_bit_sites_um"):
            out.append(("face", k, {"name": "face%d" % k, "bit_sites_um": [e["face_bit_sites_um"]], "bit_site_cell_um": cell}))
    return out


BIT_SITE_W, BIT_ROW_H = 0.054, 0.27          # core site grid (x, y); origin 0,0
BIT_EDGE_EPS = 1e-3                            # a bit footprint closer than this to a macro box counts as touching


def _bit_overlap_free(x, y, w, h, rs, buckets, me, pad):
    """footprint (x, y, w, h) clear of every macro box (grown by pad + BIT_EDGE_EPS) and of every OTHER occupied site (buckets: row index -> [(x, y, w, h, id)])."""
    g = pad + BIT_EDGE_EPS
    for a, b, c, d in rs:
        if a - g < x + w and x < c + g and b - g < y + h and y < d + g:
            return False
    r0 = int(round(y / BIT_ROW_H))
    for r in range(r0 - int(h / BIT_ROW_H) - 1, r0 + int(h / BIT_ROW_H) + 2):
        for x2, y2, w2, h2, i2 in buckets.get(r, ()):
            if i2 != me and x2 < x + w - 1e-9 and x < x2 + w2 - 1e-9 and y2 < y + h - 1e-9 and y < y2 + h2 - 1e-9:
                return False
    return True


def legalize_bit_sites(t, here, radius_um=60.0, pad_um=0.0):
    """explicit bit sites (ft_slots, internal_stations bit_sites_um / face_bit_sites_um): every site that touches a macro (+halo, +pad_um) or
    overlaps another site is moved to the nearest free site of the core grid, via an OCCUPANCY GRID: sites that are fine stay, then each bad
    site (in station / bit order) takes the nearest free legal grid position (x weighted 2:1 against y) that no other site holds -- so two
    sites never end on one place (the old ft_bit_sites.legalize_slots left 1,220 moved sites overlapping each other: RS t6 q4).  Afterwards
    the positions of each station stage are re-assigned to its bits in the stage's ORIGINAL order (row-major (y, x)), so the bit order of a
    station is kept and its wires do not cross.  Positions only (stations, stage count, windows, pins unchanged).
    returns (n_moves, max_um, error or None); error = a site with no free position within radius_um (nothing moved then)."""
    groups = _bit_groups(t)
    rs = halo_rects(t)
    W, H = t["outline_um"]
    pts = []                                     # [x, y, w, h, id, (gi, stage, bit)]
    for gi, (kind, k, g) in enumerate(groups):
        w, h = g.get("bit_site_cell_um") or (1.404, 0.27)
        for j, st in enumerate(g["bit_sites_um"]):
            for b, (x, y) in enumerate(st):
                pts.append([float(x), float(y), float(w), float(h), len(pts), (gi, j, b)])
    buckets = {}
    for p in pts:
        buckets.setdefault(int(round(p[1] / BIT_ROW_H)), []).append((p[0], p[1], p[2], p[3], p[4]))
    for p in pts:
        p.append(p[0]), p.append(p[1])           # original position (index 6, 7)
    bad = [p for p in pts if not _bit_overlap_free(p[0], p[1], p[2], p[3], rs, buckets, p[4], pad_um)]
    if not bad:
        return 0, 0.0, None
    g = pad_um + BIT_EDGE_EPS
    nr, nc = int(radius_um / BIT_ROW_H), int(radius_um / BIT_SITE_W)
    for p in bad:                                # each bad site leaves its place first, so a bad neighbour may take it
        buckets[int(round(p[1] / BIT_ROW_H))].remove((p[0], p[1], p[2], p[3], p[4]))
    drs = sorted(range(-nr, nr + 1), key=abs)
    for p in bad:
        x, y, w, h, i = p[:5]
        c0, r0 = int(round(x / BIT_SITE_W)), int(round(y / BIT_ROW_H))
        best = None
        for dr in drs:
            if best and abs(dr) * BIT_ROW_H >= best[0]:
                break
            yy = round((r0 + dr) * BIT_ROW_H, 6)
            if yy < -1e-6 or yy + h > H + 1e-6:
                continue
            ivs = [(a_ - g - w, c_ + g) for a_, b_, c_, d_ in rs if b_ - g < yy + h and yy < d_ + g]      # x ranges blocked by a macro in this row
            for sgn in (1, -1):                  # scan right, then left, jumping over macros
                dc = 0 if sgn == 1 else -1
                while abs(dc) <= nc:
                    cost = 2 * abs(dc) * BIT_SITE_W + abs(dr) * BIT_ROW_H
                    if (best and cost >= best[0]) or abs(dc) * BIT_SITE_W + abs(dr) * BIT_ROW_H > radius_um + 1e-9:
                        break
                    xx = round((c0 + dc) * BIT_SITE_W, 6)
                    hit = next(((lo, hi) for lo, hi in ivs if lo < xx < hi), None)
                    if hit:                      # inside a macro's blocked range: jump to its edge on the grid
                        nd = (math.ceil(hit[1] / BIT_SITE_W - 1e-9) - c0) if sgn == 1 else (math.floor(hit[0] / BIT_SITE_W + 1e-9) - c0)
                        dc = nd if nd * sgn > dc * sgn else dc + sgn           # always make progress
                        continue
                    if -1e-6 <= xx and xx + w <= W + 1e-6 and _bit_overlap_free(xx, yy, w, h, rs, buckets, i, pad_um):
                        best = (cost, xx, yy)
                        break
                    dc += sgn
        if not best:
            return 0, 0.0, "bit site %s at [%.3f, %.3f]: no free grid site within %.1f um" % (p[5], x, y, radius_um)
        p[0], p[1] = best[1], best[2]
        buckets.setdefault(int(round(p[1] / BIT_ROW_H)), []).append((p[0], p[1], p[2], p[3], i))
    # order within each station stage: the stage keeps its ORIGINAL row-major bit order
    stages = {}
    for p in pts:
        stages.setdefault(p[5][:2], []).append(p)
    for lst in stages.values():
        lst.sort(key=lambda q: q[5][2])
        orig_keys = [(round(q[7], 4), q[6]) for q in lst]
        cur = [(round(q[1], 4), q[0]) for q in lst]
        if orig_keys == sorted(orig_keys) and cur != sorted(cur):     # planned row-major order broken by the moves: re-deal the same positions
            for q, (yy, xx) in zip(lst, sorted((q[1], q[0]) for q in lst)):
                q[0], q[1] = xx, yy
    mv, mx = 0, 0.0
    for p in pts:
        kind, k, _ = groups[p[5][0]]
        d = abs(p[0] - p[6]) + abs(p[1] - p[7])
        if d > 1e-9:
            mv += 1
            mx = max(mx, d)
    for gi, (kind, k, g) in enumerate(groups):
        sts = [[[0.0, 0.0] for _ in st] for st in g["bit_sites_um"]]
        for p in pts:
            if p[5][0] == gi:
                sts[p[5][1]][p[5][2]] = [round(p[0], 6), round(p[1], 6)]
        if kind == "ft":
            t["ft_slots"][k] = dict(g, bit_sites_um=sts)
        elif kind == "is":
            t["internal_stations"][k]["bit_sites_um"] = sts
        else:
            t["internal_stations"][k]["face_bit_sites_um"] = sts[0]
    return mv, mx, None


def bit_overlaps(t):
    """pairs of explicit bit sites (any group) whose footprints overlap: [(label a, label b)]."""
    cell_default = (1.404, 0.27)
    pts = []
    for kind, k, g in _bit_groups(t):
        w, h = g.get("bit_site_cell_um") or cell_default
        for j, st in enumerate(g["bit_sites_um"]):
            for b, (x, y) in enumerate(st):
                pts.append((float(x), float(y), float(w), float(h), "%s[%d].%d.%d" % (kind, k, j, b)))
    pts.sort()
    out = []
    for i, (x, y, w, h, la) in enumerate(pts):
        for x2, y2, w2, h2, lb in pts[i + 1:]:
            if x2 >= x + w - 1e-9:
                break
            if y < y2 + h2 - 1e-9 and y2 < y + h - 1e-9:
                out.append((la, lb))
    return out


def row_errors(t, orig, limit=FT_HOP_LIMIT):
    """final self-check of the written row: macros inside the outline and apart; stations, relay sites and clock taps off the
    macros (+halo) and inside the outline; station hops (neighbours and fixed anchors) within max(limit, original hop); explicit
    bit sites off the macros."""
    errs = []
    W, H = t["outline_um"]
    rs0 = [rect(m) for m in macros_of(t)]
    rs = halo_rects(t)
    for k, r in enumerate(rs0):
        if r[0] < -EPS or r[1] < -EPS or r[2] > W + EPS or r[3] > H + EPS:
            errs.append("macro %d outside outline" % k)
    errs += ["macro overlap %d %d" % ij for ij in overlap_pairs(rs0)]
    om = _orig_map(orig)
    for lab, regs, a0, b0 in station_chains(t):
        o_regs, oa, ob = om.get(lab, (regs, a0, b0))
        o_regs = o_regs if len(o_regs) == len(regs) else regs
        if lab.startswith("is") and not (a0 and b0):
            errs.append("internal station chain %s has regs_um but no from_um/to_um: hop limit cannot be checked" % lab)
        for i, p in enumerate(regs):
            if _on_macro(p, rs):
                errs.append("station %s[%d] on a macro" % (lab, i))
            if not (0 <= p[0] <= W and 0 <= p[1] <= H):
                errs.append("station %s[%d] outside outline" % (lab, i))
            if i and _man(regs[i - 1], p) > max(limit, _man(o_regs[i - 1], o_regs[i])) + EPS:
                errs.append("station hop %s[%d] %.1f um" % (lab, i, _man(regs[i - 1], p)))
        if regs and a0 and _man(a0, regs[0]) > max(limit, _man(oa, o_regs[0]) if oa else limit) + EPS:
            errs.append("station anchor hop %s start %.1f um" % (lab, _man(a0, regs[0])))
        if regs and b0 and _man(b0, regs[-1]) > max(limit, _man(ob, o_regs[-1]) if ob else limit) + EPS:
            errs.append("station anchor hop %s end %.1f um" % (lab, _man(b0, regs[-1])))
    for k, v in (t.get("relay_sites") or {}).items():
        xy = _site_xy(v)
        if xy is None:
            errs.append("relay site %s has an unsupported shape" % k)
        elif _on_macro(xy, rs, 0.0):
            errs.append("relay site %s on a macro" % k)
    for p in t.get("clock", {}).get("taps", []):
        if p.get("kind") != "core" and "xy" in p and _on_macro(p["xy"], rs, 0.0):
            errs.append("clock tap %s on a macro" % p.get("name"))
    for kind, k, g in _bit_groups(t):
        if any(_on_macro(p, rs, 0.0) for st in g["bit_sites_um"] for p in st):
            errs.append("bit site on a macro in %s[%d]" % (kind, k))
    # a pair that already overlapped in the ORIGINAL row (same labels) is the base plan's own defect, not made by this spread
    base_pairs = {frozenset(ab) for ab in bit_overlaps(orig)} if isinstance(orig, dict) else set()
    errs += _bands.errors(t, None, BAND_BUSES)                                  # COORD 12-24: a macro over a clock-landing band is a refused row
    errs += ["bit sites overlap %s %s" % ab for ab in bit_overlaps(t) if frozenset(ab) not in base_pairs][:20]
    return errs


def tap_state(P, tn, here):
    """plain-list copy of (taps, sinks, cap, radius, grid_count) as growth_tap_check measures them (explicit + grid taps, sink sites +
    reset relays).  None when the tap mode is not supported there."""
    sys.path.insert(0, str(here))
    import growth_tap_check as G
    import schema
    pl = schema.Plan(P)
    taps, sinks, note = G._taps_and_sinks(pl, tn)
    if taps is None:
        return None
    ck = P["partition_types"][tn]["clock"]
    return {"taps": [(n, float(x), float(y)) for n, x, y in taps], "sinks": [tuple(map(float, s)) for s in sinks],
            "cap": int(ck.get("tap_max_sinks", 1500)), "radius": float(ck.get("tap_radius_um", 200.0)),
            "grid": len(schema._grid_taps(pl, tn)) if "grid" in str(ck.get("tap_mode", "")) else 0, "G": G}


def _assign(taps_xy, sinks):
    import numpy as np
    T = np.array(taps_xy, float).reshape(-1, 2)
    S = np.array([(s[0], s[1]) for s in sinks], float).reshape(-1, 2)
    W = np.array([s[2] if len(s) > 2 else 1.0 for s in sinks], float)
    near = np.zeros(len(S), int)
    dist = np.full(len(S), np.inf)
    for i in range(0, len(T), 128):
        d = np.abs(S[:, None, 0] - T[None, i:i + 128, 0]) + np.abs(S[:, None, 1] - T[None, i:i + 128, 1])
        j = d.argmin(1)
        dj = d[np.arange(len(S)), j]
        b = dj < dist
        near[b] = j[b] + i
        dist[b] = dj[b]
    return S, W, near, dist


def renumber_added_taps(P, tn, here):
    """grid+explicit: the added taps are named clk_t<grid count + i>.  After growth the pitch grid has more taps, so the old names are
    no longer the expected run (rebalance_taps / taps.grid_explicit_sites refuse them).  Rename the table in order, positions kept.
    -> (number renamed, error or None).  Types whose tap_mode has no grid are left alone."""
    t = P["partition_types"][tn]
    ck = t.get("clock", {})
    at = ck.get("added_taps") or []
    if not at or "grid" not in str(ck.get("tap_mode", "")):
        return 0, None
    sys.path.insert(0, str(here))
    try:
        import schema
        g = len(schema._grid_taps(schema.Plan(P), tn))
    except Exception as e:                       # noqa: BLE001 - reported, the run decides
        return 0, "added tap renumber failed: %s" % e
    n = 0
    for i, p in enumerate(at):
        name = "clk_t%d" % (g + i)
        if p.get("name") != name:
            p["name"] = name
            n += 1
    return n, None


def rebalance_taps(P, tn, here, base_state, max_new=400):
    """append light added_taps (names continue clk_t<grid+n>) next to taps whose load exceeds tap_max_sinks until over_cap and
    beyond-radius sinks are no worse than the base row.  For tap_mode grid+explicit (added_taps) and explicit (appended to taps).  returns (n_added, before, after)."""
    import numpy as np
    ck = P["partition_types"][tn]["clock"]
    mode = ck.get("tap_mode")
    if mode not in ("grid+explicit", "explicit"):
        return 0, None, None
    st = tap_state(P, tn, here)
    if st is None or base_state is None:
        return 0, None, None
    cap, radius = st["cap"], st["radius"]
    mb = base_state["G"].measure([(x, y) for _, x, y in base_state["taps"]], base_state["sinks"], cap, radius)
    sys.path.insert(0, str(here))
    import schema
    from placement_obstacles import placement_boxes
    t = P["partition_types"][tn]
    pl = schema.Plan(P)
    clear = schema.type_tap_clear(t)
    w, h = t["outline_um"]
    boxes = list(placement_boxes(t, halo=clear).values()) + [(a - clear, b - clear, c + clear, d + clear) for a, b, c, d in ck.get("keepouts_um", [])]
    taps = list(st["taps"])
    taken = [(x, y) for _, x, y in taps] + [(x, y) for _, x, y, _ in schema.core_taps(pl, tn)]
    taken += [tuple(map(float, p)) for p in (t.get("reset") or {}).get("local_taps_um", []) or []]
    eps = 1e-8

    def legal(x, y):
        return (clear - eps <= x <= w - clear + eps and clear - eps <= y <= h - clear + eps
                and not any(abs(x - a) < clear - eps and abs(y - b) < clear - eps for a, b in taken)
                and not any(a + eps < x < c - eps and b + eps < y < d - eps for a, b, c, d in boxes))

    def nearest_legal(x, y):
        r = _nearest_free_site(x, y, clear, w, h, taken, boxes, limit=300)
        return None if r is None else (round(r[1], 4), round(r[2], 4))
    added = []
    skip = set()
    movable = {p.get("name") for p in ck["taps"] if p.get("kind") != "core"} | {p.get("name") for p in ck.get("added_taps", [])}
    entry = {p.get("name"): p for p in list(ck["taps"]) + list(ck.get("added_taps", [])) if "xy" in p}
    reused = []
    first = st["G"].measure([(x, y) for _, x, y in taps], st["sinks"], cap, radius)
    for _ in range(max_new + 3 * len(taps)):          # every empty tap may be moved once, every tap may be skipped once
        S, W, near, dist = _assign([(x, y) for _, x, y in taps], st["sinks"])
        load = np.bincount(near, weights=W, minlength=len(taps))
        over = int((load > cap).sum())
        beyond = int((dist > radius + 1e-6).sum())
        empty_idx = [k for k in range(len(taps)) if load[k] <= 0 and taps[k][0] in movable and taps[k][0] not in skip]
        n_empty = int((load <= 0).sum())
        if over <= mb["over_cap"] and beyond <= mb["beyond"] and n_empty <= mb["empty"]:
            break
        cand = [k for k in np.argsort(-load) if load[k] > cap and (taps[k][0] not in skip)] if over > mb["over_cap"] else []
        if not cand:
            far = [i for i in np.argsort(-dist)[:50] if dist[i] > radius + 1e-6 and taps[near[i]][0] not in skip]
            cand = [int(near[far[0]])] if far and beyond > mb["beyond"] else []
        if not cand and n_empty > mb["empty"] and empty_idx:       # only empty taps remain: put one to work next to the busiest tap
            cand = [int(k) for k in np.argsort(-load) if load[k] >= 2 and taps[k][0] not in skip][:1]
        if not cand:
            break
        k = int(cand[0])
        idx = np.where(near == k)[0]
        P_ = S[idx]
        if len(idx) < 2 or (np.ptp(P_[:, 0]) < 1e-6 and np.ptp(P_[:, 1]) < 1e-6):
            skip.add(taps[k][0])                  # one bin / coincident sinks: cannot be split by a tap
            continue
        ax = 0 if np.ptp(P_[:, 0]) >= np.ptp(P_[:, 1]) else 1
        order = idx[np.argsort(S[idx, ax])]
        half = order[len(order) // 2:] if S[order[-1], ax] - taps[k][1 + ax] >= taps[k][1 + ax] - S[order[0], ax] else order[:len(order) // 2]
        cx, cy = float(np.average(S[half, 0], weights=W[half])), float(np.average(S[half, 1], weights=W[half]))
        reuse = empty_idx[0] if empty_idx else None
        if reuse is not None:
            taken = [t_ for t_ in taken if t_ != (taps[reuse][1], taps[reuse][2])]    # its old site is free again
        site = nearest_legal(cx, cy)
        if site is None:                           # centroid walled in: try the sinks of that half, nearest to the centroid first
            for m_ in sorted(half, key=lambda i_: abs(S[i_, 0] - cx) + abs(S[i_, 1] - cy))[:12]:
                site = nearest_legal(float(S[m_, 0]), float(S[m_, 1]))
                if site is not None:
                    break
        if site is None:
            skip.add(taps[k][0])
            continue
        if reuse is not None:                      # an empty tap changes place instead of a new one being appended
            nm = taps[reuse][0]
            old_xy = (taps[reuse][1], taps[reuse][2])
            taps[reuse] = (nm, site[0], site[1])
            S2, W2, near2, _ = _assign([(x, y) for _, x, y in taps], st["sinks"])
            if float(W2[near2 == reuse].sum()) <= 0.0:
                taps[reuse] = (nm, old_xy[0], old_xy[1])
                taken.append(old_xy)
                skip.add(taps[k][0])
                continue
            taken.append(site)
            reused.append((nm, list(old_xy), [site[0], site[1]]))
            continue
        if mode == "explicit":
            name = "clk_t%d" % (sum(1 for p in ck["taps"] if p.get("kind") != "core") + len(added))
        else:
            name = "clk_t%d" % (st["grid"] + len(ck.get("added_taps", [])) + len(added))
        taps.append((name, site[0], site[1]))
        taken.append(site)
        # keep the tap only if it takes load; otherwise drop it again and stop splitting that tap
        S2, W2, near2, _ = _assign([(x, y) for _, x, y in taps], st["sinks"])
        if float(W2[near2 == len(taps) - 1].sum()) <= 0.0:
            taps.pop()
            taken.pop()
            skip.add(taps[k][0])
            continue
        added.append({"name": name, "xy": [site[0], site[1]]})
    for nm, _, new_xy in reused:
        entry[nm]["xy"] = list(new_xy)
    (ck["taps"] if mode == "explicit" else ck.setdefault("added_taps", [])).extend(added)
    final = st["G"].measure([(x, y) for _, x, y in taps], st["sinks"], cap, radius)
    rebalance_taps.reused = reused
    return len(added), {k: first[k] for k in ("beyond", "over_cap", "empty")}, {k: final[k] for k in ("beyond", "over_cap", "empty")}


def draw_png(path, rows, title):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    fig, axs = plt.subplots(1, len(rows), figsize=(7 * len(rows), 14))
    for ax, (label, t, taps) in zip(axs, rows):
        W, H = t["outline_um"]
        ax.add_patch(Rectangle((0, 0), W, H, fill=False, ec="k", lw=1.5))
        for m in macros_of(t):
            x, y = m["origin_um"]
            w, h = m["outline_um"]
            ax.add_patch(Rectangle((x, y), w, h, fc="#9ecae1", ec="#08519c", lw=0.4))
        if taps:
            ax.plot([p[0] for p in taps], [p[1] for p in taps], ".", ms=1.5, c="#d94801")
        ax.set_xlim(-20, W + 20); ax.set_ylim(-20, H + 20); ax.set_aspect("equal"); ax.set_title(label)
    fig.suptitle(title)
    fig.savefig(path, dpi=70, bbox_inches="tight")


def row_refused(rep, failed_st):
    """True when the report holds an error that must stop the row from being written (exit 3)."""
    return bool((rep.get("info") or {}).get("cut_errors") or (rep.get("info") or {}).get("keep_clear_errors") or rep["relay_sites_no_legal_site"] or rep["reset_tree_error"] or rep["port_window_errors"] or rep["hot_channel_errors"] or rep.get("taps_no_legal_site") or rep.get("reset_local_taps_no_legal_site") or rep.get("taps_rebalance_error") or rep["ft_sites_on_macros"] or rep["row_errors"] or failed_st or rep.get("bit_sites_error"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("type"); ap.add_argument("out")
    ap.add_argument("--floor", type=float, default=60.0)
    ap.add_argument("--min-gap", type=float, default=4.32)
    ap.add_argument("--margin", type=float, default=34.56)
    ap.add_argument("--demand")
    ap.add_argument("--net-span", type=float, default=30.0, help="facing span (um) from which a channel is presumed to carry nets")
    ap.add_argument("--group-gap", type=float, default=6.5, help="memory macros of one bank abutting within this gap move as one rigid group")
    ap.add_argument("--keep-clear", action="append", type=lambda v: [float(x) for x in v.split(",")], default=None, help="x0,y0,x1,y1 in the type frame (repeatable): macros overlapping it are moved out after the spread")
    ap.add_argument("--band-buses", default=None, help="comma list: only these landing bands are keep-clear and gated (default all)")
    ap.add_argument("--no-spread", action="store_true", help="skip the spreading: only the keep-clear (bands, --keep-clear) pass moves macros")
    ap.add_argument("--group-mode", choices=("mem", "gap", "none"), default="mem")
    ap.add_argument("--shift", action="append", default=None, metavar="REGEX,DX,DY",
                    help="after the spread: move every macro whose instance name matches REGEX (re.search) by DX,DY um (repeatable; followers move with it; overlap / outline are re-verified)")
    ap.add_argument("--bit-pad", type=float, default=0.0, help="keep bit sites this far (um) off every macro box (RS t6: 1.0)")
    ap.add_argument("--bit-radius", type=float, default=60.0, help="radius for ft_bit_sites.legalize_slots after the move")
    ap.add_argument("--tap-rule60", action="store_true", help="taps follow only a macro within the follow radius (old rule) instead of the sinks they fed")
    ap.add_argument("--follow-radius", type=float, default=60.0)
    ap.add_argument("--hot-factor", type=float, default=1.25)
    ap.add_argument("--grow-x", type=float, default=0.0)
    ap.add_argument("--grow-y", type=float, default=0.0)
    ap.add_argument("--png")
    ap.add_argument("--report")
    ap.add_argument("--no-tap-fix", action="store_true")
    ap.add_argument("--restack-max-x", type=float, default=None, help="fixed height: split over-full columns into NEW columns in the added width (at most this many um); then the normal spread runs on the result")
    ap.add_argument("--apply-partner-windows", action="store_true", help="set the row's bus windows to the --partner-windows values first (the routed partner is fixed, the row moves to it); reported as port_windows_applied")
    ap.add_argument("--partner-windows", help="JSON {bus: [lo, hi]}: the routed partners' windows; the row's must equal them")
    a = ap.parse_args(argv)
    import os
    global FOLLOW_RADIUS
    FOLLOW_RADIUS = a.follow_radius
    here = Path(os.environ.get("SPREAD_TOOLS") or Path(__file__).resolve().parent)
    P = json.load(open(a.plan))
    if a.type not in P["partition_types"]:
        raise SystemExit("unknown type " + a.type)
    before = metrics(P["partition_types"][a.type])
    t0 = copy.deepcopy(P["partition_types"][a.type])
    orig_slots = t0
    demand = json.load(open(a.demand)) if a.demand else None
    base_state = tap_state(P, a.type, here) if not a.no_tap_fix else None
    orig_org = None
    if a.restack_max_x is not None:
        orig_org = {m["inst"]: list(m["origin_um"]) for m in macros_of(P["partition_types"][a.type])}
        orig_w = P["partition_types"][a.type]["outline_um"][0]
        rst = restack_columns(P, a.type, a.restack_max_x, a.floor, a.margin, inside=a.restack_max_x == 0)
        if rst["errors"]:
            print("restack:", rst["errors"], file=sys.stderr)
            if a.report:
                json.dump({"type": a.type, "restack": rst, "row_errors": rst["errors"]}, open(a.report, "w"), indent=1)
            return 3
    global BAND_BUSES
    BAND_BUSES = set(a.band_buses.split(",")) if a.band_buses else None
    t, ms, old, cur, disp, info = spread(P, a.type, a.floor, a.min_gap, a.margin, (a.grow_x, a.grow_y), demand, a.hot_factor, a.net_span, a.group_gap, a.group_mode, a.keep_clear, a.no_spread)
    if a.shift:
        import re as _re
        W_, H_ = t["outline_um"]
        moved_i = set()
        for spec in a.shift:
            pat, dx, dy = spec.rsplit(",", 2)
            dx, dy = float(dx), float(dy)
            for i, m in enumerate(ms):
                if _re.search(pat, m["inst"]):
                    m["origin_um"] = [round(m["origin_um"][0] + dx, 6), round(m["origin_um"][1] + dy, 6)]
                    cur[i] = (cur[i][0] + dx, cur[i][1] + dy, cur[i][2] + dx, cur[i][3] + dy)
                    disp[i] = (disp[i][0] + dx, disp[i][1] + dy)
                    moved_i.add(i)
        serr = [re_.sub(r"overlap (\d+) (\d+)", lambda mo: "overlap %s %s" % (ms[int(mo.group(1))]["inst"], ms[int(mo.group(2))]["inst"]), e) for e in verify(cur, cur, W_, H_, free=moved_i) for re_ in (_re,)]
        if serr:
            print("--shift: " + "; ".join(serr[:5]), file=sys.stderr)
            if a.report:
                json.dump({"type": a.type, "row_errors": ["shift: " + e for e in serr[:20]]}, open(a.report, "w"), indent=1)
            return 3
    if orig_org is not None:                                  # followers and the report measure against the ORIGINAL placement
        old = []
        disp = []
        for m, r in zip(ms, cur):
            ox, oy = orig_org[m["inst"]]
            w, h = r[2] - r[0], r[3] - r[1]
            old.append((ox, oy, ox + w, oy + h))
            disp.append((m["origin_um"][0] - ox, m["origin_um"][1] - oy))
        info["restack"] = rst
    tap_disp = {}
    if base_state is not None and not a.tap_rule60:
        names = {p.get("name") for p in t["clock"].get("taps", []) if p.get("kind") != "core"} | {p.get("name") for p in t["clock"].get("added_taps", [])}
        tap_disp = sink_follow_disp(base_state, old, disp, names)
    fol = move_followers(t, old, disp, tap_disp)
    rep = {"type": a.type, "before": before, "info": info, "followers_moved": fol}
    rep["added_taps_renumbered"], rn_err = renumber_added_taps(P, a.type, here)
    if rn_err:
        rep["taps_rebalance_error"] = rn_err
    rs_moved, rs_nolegal = legalise_relay_sites(t)
    rep["relay_sites_legalised"], rep["relay_sites_no_legal_site"] = len(rs_moved), rs_nolegal
    rep["relay_sites_max_move_um"] = round(max([_man(o, n) for _, o, n in rs_moved] or [0.0]), 2)
    rep["reset_local_taps_moved"] = []
    rep["reset_local_taps_no_legal_site"] = []
    if not a.no_tap_fix:
        rm, rn = legalise_reset_taps(P, a.type, here)
        rep["reset_local_taps_moved"], rep["reset_local_taps_no_legal_site"] = rm, rn
    if not a.no_tap_fix:
        fixed, nolegal = legalise_taps(P, a.type, here)
        rep["taps_legalised"] = len(fixed)
        try:
            n_add, tb, ta = rebalance_taps(P, a.type, here, base_state) if not nolegal else (0, None, None)
            passes = 1
            while ta is not None and passes < 6:       # the reset relays (sinks) depend on the taps: re-measure until nothing changes
                nx, _, ta2 = rebalance_taps(P, a.type, here, base_state)
                passes += 1
                if ta2 is not None:
                    ta = ta2
                n_add += nx
                if nx == 0 and not getattr(rebalance_taps, "reused", []):
                    break
            rep["taps_rebalance_passes"] = passes
        except ValueError as ex:                      # the row's explicit tap table is not legal: report, never traceback
            n_add, tb, ta = 0, None, None
            rep["taps_rebalance_error"] = str(ex)[:300]
        rep["taps_rebalance_added"] = n_add
        rep["taps_relocated_empty"] = len(getattr(rebalance_taps, "reused", []))
        rep["taps_rebalance_before"] = tb
        rep["taps_rebalance_after"] = ta
        rep["taps_no_legal_site"] = nolegal
    rep["extra_relays_renumbered"], rep["reset_tree_error"] = {}, None
    if not a.no_tap_fix:
        mp, err, dropped = renumber_extra_relays(P, a.type, here)
        rep["extra_relays_renumbered"], rep["reset_tree_error"], rep["extra_relays_dropped"] = mp, err, dropped
        t = P["partition_types"][a.type]
    nb, mb_, err_b = legalize_bit_sites(t, here, a.bit_radius, a.bit_pad)
    rep["bit_sites_relegalised"] = nb
    rep["bit_sites_edge_nudged"] = nudge_edge_bit_sites(t)
    rep["bit_sites_max_move_um"] = mb_
    if err_b:
        rep["bit_sites_error"] = err_b
    moved_st, failed_st = fix_ft_stations(t, orig_slots)
    rep["ft_stations_moved"] = len(moved_st)
    rep["ft_stations_moved_sample"] = moved_st[:6]
    rep["ft_stations_unresolved"] = failed_st
    rep["after"] = metrics(t)
    conf = ft_site_conflicts(t)
    rep["ft_sites_on_macros"] = len(conf)
    rep["ft_sites_on_macros_sample"] = conf[:10]
    rep["row_errors"] = row_errors(t, orig_slots)
    rep["hot_channels"] = info.get("hot_channels", [])
    rep["hot_channel_errors"] = hot_channel_errors(rep["hot_channels"])
    for r in rep["hot_channels"]:
        print("hot channel %(axis)s %(a)s | %(b)s: %(before_um)s -> %(after_um)s um (asked %(asked_um)s)" % r, file=sys.stderr)
    pw = json.load(open(a.partner_windows)) if a.partner_windows else None
    rep["port_windows_applied"] = []
    expect = t0
    if a.apply_partner_windows and pw:
        expect = copy.deepcopy(t0)
        for b in t.get("buses", []):
            w = pw.get(b["name"])
            if w is not None and b["window_um"] != list(w):
                if abs((w[1] - w[0]) - (b["window_um"][1] - b["window_um"][0])) > 0.01:
                    rep.setdefault("port_window_width_errors", []).append(b["name"])
                rep["port_windows_applied"].append([b["name"], b["window_um"], list(w)])
                rep.setdefault("port_records_shifted", []).extend(shift_port_records(P, a.type, b, list(w)))
                b["window_um"] = list(w)
        for b in expect.get("buses", []):
            if b["name"] in pw:
                b["window_um"] = list(pw[b["name"]])
    origins_before = {p["name"]: list(p["origin_um"]) for p in P.get("partitions", [])}
    grown_x, grown_y = a.grow_x + (info.get("restack") or {}).get("added_x_um", 0.0), a.grow_y        # the restack widens the outline too
    rep["origins_shifted"], org_err = anchor_partition_origins(P, a.type, (grown_x, grown_y))
    rep["grown_box_overlaps"] = grown_box_overlaps(P, a.type, before["outline"], origins_before) if (grown_x or grown_y) else []
    for ov in rep["grown_box_overlaps"][:20]:
        print("grown box overlap: %(part)s x %(other)s: %(dx_um)s x %(dy_um)s um" % ov, file=sys.stderr)
    rep["port_window_errors"] = org_err + port_window_errors(expect, t, pw) + ["bus %s window width differs from the partner's" % n for n in rep.get("port_window_width_errors", [])]
    rep["moved_macros"] = sum(1 for d in disp if abs(d[0]) > EPS or abs(d[1]) > EPS)
    rep["max_disp_um"] = round(max(max(abs(d[0]), abs(d[1])) for d in disp), 2)
    bad = row_refused(rep, failed_st)
    if not bad:
        with open(a.out, "w") as f:
            json.dump(P, f, indent=1)
        if rep.get("extra_relays_dropped") or "reset_tree_anchor" in t.get("clock", {}):
            # stand-ins were planned on the old tree, and the taps/relays moved: the anchored START/local-reset relays (recorded site + depth)
            # no longer match the rebuilt tree (bind RESET_ANCHOR refusal of lepw8): re-point them at the same DEPTH, declare stand-ins
            import subprocess
            tmp = a.out + ".reanchor"
            r = subprocess.run([sys.executable, "-I", str(here / "reanchor_grown.py"), a.out, a.type, tmp, "--standins", "--root=" + str(here.parent.parent)],
                               capture_output=True, text=True)
            rep["reanchor_rc"], rep["reanchor_tail"] = r.returncode, (r.stdout + r.stderr).strip().splitlines()[-6:]
            if r.returncode == 0:
                os.replace(tmp, a.out)
            else:
                os.remove(a.out)
                bad = True
    if a.report:
        json.dump(rep, open(a.report, "w"), indent=1)
    if a.png:
        tp = lambda tt: [p["xy"] for p in tt["clock"].get("taps", []) if "xy" in p]
        draw_png(a.png, [("before", t0, tp(t0)), ("after", t, tp(t))], a.type)
    print(json.dumps(rep, indent=1))
    if bad:
        print("SPREAD-TOOL: NO ROW WRITTEN: unresolved taps / stations / row errors above", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
