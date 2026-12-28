#!/usr/bin/env python3
"""stage_balance.py: slack-balance solver for the stage balancer (TOOL-STAGEBAL, FABLE-TOOLING T1, owner 11-28 via COORD).

The kit hook (stage_balance.tcl) writes one extract file after global placement; this module moves every station /
relay / pipeline-stage group to the point where its worst incoming and outgoing legs have equal slack.  No netlist
change: the stages stay, only their coordinates move.  Pure Python (no numpy), so it runs inside the ORFS image and in
the push tests alike.

Extract format (tab separated, um / ps):
  CORE x0 y0 x1 y1                       core area
  BLK  x0 y0 x1 y1                       hard blockage (macro bbox plus halo): no flop may sit inside
  I    name kind x y                     a movable stage flop at its current (post-GPL) position
  R    name                              flop drives an async reset / set pin: its group is a reset relay group (TOOL-RESET
                                         / T2 owns it) and stays where it is unless --with-reset
  L    name dir s0 ex ey eref            one leg of flop `name`: dir in|out, s0 = zero-wire slack (ps) of the leg,
                                         (ex, ey) = the far end (first non-buffer pin), eref = the stage flop at the far
                                         end or '-' when the far end does not move (port, macro pin, pin register, logic)
Leg model: slack(L) = s0 - k * L, L = Manhattan length to the far end, k = ps/um of a repeated wire (--k, default 1.0
until PILOT-TOOLPLACE publishes the measured table).

Group = (kind, name stem without bus bit and cell suffix), split into spatial clusters (seats more than --link um
apart are different groups).  A group moves rigidly (bit order and shape kept, so C-STATION-BIT-SCRAMBLE cannot come
back); bits that would land in a blockage snap to its nearest outside edge.

Per group the exact max-min translation is found in the 45-degree rotated frame (L1 -> L-infinity, so the feasible
set of "every leg has slack >= t" is a box per axis), by bisection on t.  The target is saturated at --target ps:
a group that already meets it does not move, a group that cannot stays as close to its current seat as the optimum
allows.  Coordinate descent over chained groups until no group moves more than 1 um (at most --iters rounds).

Outputs: --moves TSV (name x y, only moved flops), --report JSON (per group before / after / stages still needed),
one STAGEBAL summary line on stdout.
"""
import argparse
import json
import math
import re
import sys

_BIT = re.compile(r"(\\?\[[0-9]+\\?\])+")
_CELL = re.compile(r"\$_[A-Za-z0-9_]+$")
_HASH = re.compile(r"_[0-9a-f]{20}(?=_|$)")


def stem(name):
    """name without the cell suffix ($_DFF_P_), bus bit indices and per-bit source hashes"""
    s = _CELL.sub("", name)
    s = _BIT.sub("", s)
    s = _HASH.sub("", s)
    return s


def parse(lines):
    core = None
    blks = []
    insts = {}
    legs = {}
    rst = set()
    util = {}
    for ln in lines:
        f = ln.rstrip("\n").split("\t")
        if not f or not f[0]:
            continue
        t = f[0]
        if t == "CORE":
            core = tuple(float(v) for v in f[1:5])
        elif t == "BLK":
            blks.append(tuple(float(v) for v in f[1:5]))
        elif t == "I":
            insts[f[1]] = {"kind": f[2], "x": float(f[3]), "y": float(f[4]), "a": float(f[5]) if len(f) > 5 else 0.0}
        elif t == "U":
            util[(int(f[1]), int(f[2]))] = float(f[3])
        elif t in ("R", "F"):
            rst.add(f[1])
        elif t == "L":
            legs.setdefault(f[1], []).append({"dir": f[2], "s0": float(f[3]), "ex": float(f[4]), "ey": float(f[5]),
                                              "eref": None if f[6] == "-" else f[6],
                                              "fo": int(f[7]) if len(f) > 7 else 1})
    parse.util = util
    return core, blks, insts, legs, rst


def make_groups(insts, link_um=50.0):
    """-> {gid: [names]}: (kind, stem) buckets, split into spatial clusters: seats in the same or a touching
    link_um x link_um grid cell belong to one cluster (single link over occupied cells)"""
    buckets = {}
    for n, r in insts.items():
        # an extra (logic) register is its own group: two registers of one bus are not one station
        buckets.setdefault((r["kind"], n if r["kind"] == "extra" else stem(n)), []).append(n)
    groups = {}
    for (kind, st), names in sorted(buckets.items()):
        cell = {}
        for n in names:
            cell.setdefault((int(math.floor(insts[n]["x"] / link_um)), int(math.floor(insts[n]["y"] / link_um))), []).append(n)
        seen = set()
        comps = []
        for c0 in sorted(cell):
            if c0 in seen:
                continue
            seen.add(c0)
            stack, comp = [c0], []
            while stack:
                cx, cy = stack.pop()
                comp.extend(cell[(cx, cy)])
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        nb = (cx + dx, cy + dy)
                        if nb in cell and nb not in seen:
                            seen.add(nb)
                            stack.append(nb)
            comps.append(sorted(comp))
        for i, ns in enumerate(sorted(comps)):
            groups["%s|%s|%d" % (kind, st, i)] = ns
    return groups


def inside(x, y, b):
    return b[0] < x < b[2] and b[1] < y < b[3]


def legal_shift(names, base, pos, dx, dy, blks, core):
    """True when the rigid shift (dx, dy) of the group keeps every flop inside the core and out of every blockage that does
    not already hold its seat (a station seated in its own reserved bank keeps that bank)"""
    for n in names:
        x, y = pos[n][0] + dx, pos[n][1] + dy
        if core and not (core[0] <= x <= core[2] and core[1] <= y <= core[3]):
            return False
        bx, by = base[n]
        for b in blks:
            if inside(x, y, b) and not inside(bx, by, b):
                return False
    return True


def escape_shifts(names, base, pos, dx, dy, blks, core, depth=2):
    """rigid shifts near (dx, dy) that clear the blockages the shifted group would land in: for the first blocking rectangle
    the group bounding box is pushed out of it on each of its four sides (then once more for a second rectangle).  Used when
    the straight segment toward the balance point runs through a macro (t12 xsw2: loads on the far side of a 360 um macro)"""
    out = []
    xs = [pos[n][0] for n in names]; ys = [pos[n][1] for n in names]
    gx0, gx1, gy0, gy1 = min(xs), max(xs), min(ys), max(ys)
    hit = None
    for n in names:
        x, y = pos[n][0] + dx, pos[n][1] + dy
        bx, by = base[n]
        for b in blks:
            if inside(x, y, b) and not inside(bx, by, b):
                hit = b
                break
        if hit:
            break
    if hit is None:
        return [(dx, dy)]
    e = 0.05
    for c in ((hit[0] - gx1 - e, dy), (hit[2] - gx0 + e, dy), (dx, hit[1] - gy1 - e), (dx, hit[3] - gy0 + e)):
        if legal_shift(names, base, pos, c[0], c[1], blks, core):
            out.append(c)
        elif depth > 1:
            out.extend(escape_shifts(names, base, pos, c[0], c[1], blks, core, depth - 1))
    return out


def leg_span(names, pos, legs, gset):
    """bbox (x0, y0, x1, y1) of the far ends of the group's external legs: its sources and loads; None without legs"""
    pts = [pos[lg["eref"]] if lg["eref"] is not None and lg["eref"] in pos else (lg["ex"], lg["ey"])
           for n in names for lg in legs.get(n, ()) if lg["eref"] is None or lg["eref"] not in gset]
    if not pts:
        return None
    return min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)


def span_ok(names, base, pos, dx, dy, span, margin):
    """SPAN-GUARD: no member may end more than `margin` um farther outside the source / load bbox than it started"""
    if span is None:
        return True

    def out(x, y):
        return max(span[0] - x, 0.0, x - span[2]) + max(span[1] - y, 0.0, y - span[3])

    return all(out(pos[n][0] + dx, pos[n][1] + dy) <= out(*base[n]) + margin + 1e-6 for n in names)


def leg_terms(names, pos, legs, gset, k=None, hf=16):
    """-> [(a, P, Q, counted)] per leg of the group in the rotated frame of its translation: L = max(|p - P|, |q - Q|).
    counted = False for a leg on a net with more than hf loads whose zero-wire s0 is negative: s0 is then dominated by the
    unbuffered pin load that repair_design will buffer, so the leg only gets a no-worse floor, never drives the move"""
    out = []
    for n in names:
        x, y = pos[n]
        for lg in legs.get(n, ()):
            if lg["eref"] is not None and lg["eref"] in gset:
                continue  # leg inside the group: a rigid move keeps it
            if lg["eref"] is not None and lg["eref"] in pos:
                ex, ey = pos[lg["eref"]]
            else:
                ex, ey = lg["ex"], lg["ey"]
            u, v = ex - x, ey - y
            out.append((lg["s0"], u + v, u - v, not (lg.get("fo", 1) > hf and lg["s0"] < 0)))
    return out


def worst(terms, k, p=0.0, q=0.0, counted_only=False):
    w = math.inf
    for a, P, Q, c in terms:
        if counted_only and not c:
            continue
        w = min(w, a - k * max(abs(p - P), abs(q - Q)))
    return w


def box_at(terms, k, t, floors=None):
    """feasible box of rotated translations where every counted leg has slack >= t and every leg >= its floor, or None"""
    plo = qlo = -math.inf
    phi = qhi = math.inf
    for j, (a, P, Q, c) in enumerate(terms):
        need = t if c else -math.inf
        if floors is not None:
            need = max(need, floors[j])
        if need == -math.inf:
            continue
        r = (a - need) / k
        if r < 0:
            return None
        plo = max(plo, P - r); phi = min(phi, P + r)
        qlo = max(qlo, Q - r); qhi = min(qhi, Q + r)
    if plo > phi + 1e-9 or qlo > qhi + 1e-9:
        return None
    return plo, phi, qlo, qhi


def best_translation(terms, k, target, guard=0.0):
    """-> (t, dx, dy): the max-min slack of the counted legs (saturated at target) and the translation closest to 0 that
    reaches it, with NO leg ending below min(its current slack, guard): a healthy leg may give slack down to guard, a failing
    leg never gets worse (FABLE review A2: a pessimistic leg must not sacrifice real ones)"""
    if not any(c for *_, c in terms):
        return math.inf, 0.0, 0.0
    cur = worst(terms, k, counted_only=True)
    if cur >= target:
        return cur, 0.0, 0.0
    floors = [min(a - k * max(abs(P), abs(Q)), guard) for a, P, Q, _ in terms]
    hi = min(target, min(a for a, _, _, c in terms if c))
    lo = cur
    if box_at(terms, k, lo, floors) is None:
        return cur, 0.0, 0.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if box_at(terms, k, mid, floors) is not None:
            lo = mid
        else:
            hi = mid
        if hi - lo < 0.01:
            break
    b = box_at(terms, k, lo, floors)
    p = min(max(0.0, b[0]), b[1])
    q = min(max(0.0, b[2]), b[3])
    return lo, 0.5 * (p + q), 0.5 * (p - q)


def group_slack(names, pos, legs, gset, k, hf=16):
    return worst(leg_terms(names, pos, legs, gset, hf=hf), k, counted_only=True)


def _bin(x, y, bs):
    return (int(math.floor(x / bs)), int(math.floor(y / bs)))


def solve(core, blks, insts, legs, k=1.0, target=30.0, iters=6, max_move=800.0, min_gain=2.0, link_um=50.0, rst=(),
          with_reset=False, guard=0.0, hf=16, max_move_auto=400.0, util=None, bin_um=20.0, max_util=0.7, t0=760.0,
          wide=0, wide_frac=0.5, span_margin=None):
    groups = make_groups(insts, link_um)
    pos = {n: (r["x"], r["y"]) for n, r in insts.items()}
    base = dict(pos)
    gsets = {g: set(ns) for g, ns in groups.items()}
    gof = {n: g for g, ns in groups.items() for n in ns}
    nbrs = {g: set() for g in groups}
    for n, lg in legs.items():
        for l_ in lg:
            if l_["eref"] is not None and l_["eref"] in gof and n in gof and gof[l_["eref"]] != gof[n]:
                nbrs[gof[n]].add(gof[l_["eref"]]); nbrs[gof[l_["eref"]]].add(gof[n])
    before = {g: group_slack(ns, pos, legs, gsets[g], k, hf) for g, ns in groups.items()}
    frozen = set() if with_reset else {g for g, ns in groups.items() if any(n in rst for n in ns)}
    order = [g for g in sorted(groups, key=lambda g: before[g]) if g not in frozen]
    occ = dict(util or {})
    cap = bin_um * bin_um
    area = {n: insts[n].get("a", 0.0) for n in insts}
    for n in insts:
        b = _bin(*pos[n], bin_um)
        occ[b] = occ.get(b, 0.0) + area[n]
    base_occ = dict(occ)

    def dens_ok(ns, dx, dy):
        add = {}
        for n in ns:
            b0 = _bin(*pos[n], bin_um); b1 = _bin(pos[n][0] + dx, pos[n][1] + dy, bin_um)
            if b0 != b1:
                add[b0] = add.get(b0, 0.0) - area[n]; add[b1] = add.get(b1, 0.0) + area[n]
        for b, d in add.items():
            if d > 0 and occ.get(b, 0.0) + d > max_util * cap and occ.get(b, 0.0) + d > base_occ.get(b, 0.0):
                return False
        return True

    def shift(ns, dx, dy):
        for n in ns:
            b0 = _bin(*pos[n], bin_um)
            pos[n] = (pos[n][0] + dx, pos[n][1] + dy)
            b1 = _bin(*pos[n], bin_um)
            if b0 != b1:
                occ[b0] = occ.get(b0, 0.0) - area[n]; occ[b1] = occ.get(b1, 0.0) + area[n]

    # WIDE-GUARD (LEAF-VP 12-05, S81 leaf t74; opt-in: t74 with the bank on its plan seat measured worse GRT overflow than moved): a rigid move of a wide bank that only a few bits need (2 of 594 below the
    # target) drags every other bit's wire along (+211 bit-mm, congested channel).  A group of >= `wide` flops of which less
    # than `wide_frac` are below the target before any move may only move when its summed leg length does not grow.
    few = set()
    if wide:
        for g, ns in groups.items():
            if len(ns) >= wide and sum(1 for n in ns if group_slack([n], pos, legs, gsets[g], k, hf) < target) < wide_frac * len(ns):
                few.add(g)

    def leg_sum(g):
        return sum(max(abs(P), abs(Q)) for _, P, Q, _ in leg_terms(groups[g], pos, legs, gsets[g], hf=hf))

    rounds = 0
    rejected = {"blockage": 0, "density": 0, "neighbour": 0, "max_move": 0, "wide_wire": 0, "span": 0}
    for it in range(iters):
        rounds = it + 1
        moved = 0
        for g in order:
            ns = groups[g]
            terms = leg_terms(ns, pos, legs, gsets[g], hf=hf)
            cur = worst(terms, k, counted_only=True)
            if cur >= target:
                continue
            _, dx, dy = best_translation(terms, k, target, guard)
            if abs(dx) + abs(dy) < 1.0:
                continue
            mm = max_move_auto if insts[ns[0]]["kind"] == "extra" else max_move
            ox = sum(pos[n][0] - base[n][0] for n in ns) / len(ns); oy = sum(pos[n][1] - base[n][1] for n in ns) / len(ns)
            nb_before = {h: group_slack(groups[h], pos, legs, gsets[h], k, hf) for h in nbrs[g]}
            len_seat = 0.0
            if g in few:  # summed leg length with this group back on its seat, its neighbours where they are now
                shift(ns, -ox, -oy); len_seat = leg_sum(g); shift(ns, ox, oy)
            # candidates: the balance point, then shorter steps on the way; a step that lands in a blockage is replaced by
            # the rigid escapes out of it.  The best legal candidate by modeled slack wins (FABLE review A3: no per-bit snap)
            cands = []
            for lam in (1.0, 0.8, 0.6, 0.4, 0.2):
                ddx, ddy = lam * dx, lam * dy
                if legal_shift(ns, base, pos, ddx, ddy, blks, core):
                    cands.append((ddx, ddy))
                else:
                    rejected["blockage"] += 1
                    cands.extend(escape_shifts(ns, base, pos, ddx, ddy, blks, core))
            best = None
            span = None if span_margin is None else leg_span(ns, pos, legs, gsets[g])
            for ddx, ddy in cands:
                if abs(ox + ddx) + abs(oy + ddy) > mm + 1e-6:
                    rejected["max_move"] += 1; continue
                if not span_ok(ns, base, pos, ddx, ddy, span, span_margin):
                    rejected["span"] += 1; continue
                if not dens_ok(ns, ddx, ddy):
                    rejected["density"] += 1; continue
                shift(ns, ddx, ddy)
                if g in few and leg_sum(g) > len_seat + 1e-6:
                    shift(ns, -ddx, -ddy)
                    rejected["wide_wire"] += 1; continue
                s = group_slack(ns, pos, legs, gsets[g], k, hf)
                ok = s >= cur + min_gain and all(group_slack(groups[h], pos, legs, gsets[h], k, hf) >= min(v, guard) - 0.5
                                                 for h, v in nb_before.items())
                shift(ns, -ddx, -ddy)
                if s >= cur + min_gain and not ok:
                    rejected["neighbour"] += 1
                if ok and (best is None or s > best[0] + 1e-6 or (abs(s - best[0]) <= 1e-6 and abs(ddx) + abs(ddy) < abs(best[1]) + abs(best[2]))):
                    best = (s, ddx, ddy)
            if best is not None:
                shift(ns, best[1], best[2])
                moved += 1
        if moved == 0:
            break
    rep = []
    for g, ns in groups.items():
        after = group_slack(ns, pos, legs, gsets[g], k, hf)
        cx0 = sum(base[n][0] for n in ns) / len(ns); cy0 = sum(base[n][1] for n in ns) / len(ns)
        cx1 = sum(pos[n][0] for n in ns) / len(ns); cy1 = sum(pos[n][1] for n in ns) / len(ns)
        rep.append({"group": g, "kind": insts[ns[0]]["kind"], "bits": len(ns), "before_ps": _r(before[g]),
                    "after_ps": _r(after), "move_um": round(abs(cx1 - cx0) + abs(cy1 - cy0), 1),
                    "from": [round(cx0, 1), round(cy0, 1)], "to": [round(cx1, 1), round(cy1, 1)],
                    "need_stages": stages_needed(ns, pos, legs, gsets[g], k, t0=t0, hf=hf), "reset_relay": g in frozen})
    rep.sort(key=lambda r: (r["after_ps"] if r["after_ps"] is not None else 1e9))
    moves = {n: pos[n] for n in insts if abs(pos[n][0] - base[n][0]) + abs(pos[n][1] - base[n][1]) > 0.005}
    solve.rejected = rejected
    return rep, moves, rounds


def stages_needed(names, pos, legs, gset, k, margin=42.0, t0=760.0, hf=16):
    """extra pure-wire stages the group's worst leg still needs after the move.  The first segment keeps the leg's fixed part
    a (logic, clk-to-q, setup, skew): a - k L1 >= -margin; every added stage is a relay segment with budget t0 (period -
    clk-to-q - setup): t0 - k Li >= -margin.  n = ceil((k L - max(a + margin, 0)) / (t0 + margin)); 'logic' when
    a < -margin (the logic alone fails: no stage count fixes it); high-fanout legs with negative s0 are not judged"""
    need = 0
    for n in names:
        x, y = pos[n]
        for lg in legs.get(n, ()):
            if lg["eref"] is not None and lg["eref"] in gset:
                continue
            if lg.get("fo", 1) > hf and lg["s0"] < 0:
                continue
            ex, ey = pos[lg["eref"]] if lg["eref"] is not None and lg["eref"] in pos else (lg["ex"], lg["ey"])
            L = abs(ex - x) + abs(ey - y)
            a = lg["s0"]
            if a - k * L >= -margin:
                continue
            if a + margin <= 0:
                return "logic"
            need = max(need, int(math.ceil((k * L - (a + margin)) / (t0 + margin) - 1e-9)))
    return need


def _r(v):
    return None if v is None or v == math.inf else round(v, 1)


def summary(rep, moves, k, margin=42.0):
    fin = [r for r in rep if r["after_ps"] is not None]
    fb = sum(1 for r in fin if r["before_ps"] < -margin)
    fa = sum(1 for r in fin if r["after_ps"] < -margin)
    wb = min((r["before_ps"] for r in fin), default=None)
    wa = min((r["after_ps"] for r in fin), default=None)
    moved = sum(1 for r in fin if r["move_um"] >= 1.0)
    rr = sum(1 for r in fin if r.get("reset_relay"))
    logic = sum(1 for r in fin if r["need_stages"] == "logic")
    stg = sum(1 for r in fin if isinstance(r["need_stages"], int) and r["need_stages"] > 0)
    return ("STAGEBAL k=%.3f ps/um groups=%d moved=%d flops_moved=%d worst_before=%s worst_after=%s groups_fail_before=%d "
            "groups_fail_after=%d need_stage=%d logic_bound=%d reset_relay_groups_left=%d" % (k, len(fin), moved, len(moves), wb, wa, fb, fa, stg, logic, rr))


def calibrate(insts, legs, calib, min_len=150.0):
    """effective ps/um of the flow that made the calibration DB: per in-leg of length >= min_len, k = (s0 - actual D slack) / L,
    s0 from the zero-wire extract, actual from the repaired DB with placement parasitics (stage_balance_report SB_CALIB=1).
    -> {n, p10, p25, p50, p75, p90} (None when no leg qualifies)"""
    ks = []
    for n, lg in legs.items():
        if n not in calib or calib[n][0] is None or n not in insts:
            continue
        x, y = insts[n]["x"], insts[n]["y"]
        for g in lg:
            if g["dir"] != "in":
                continue
            L = abs(g["ex"] - x) + abs(g["ey"] - y)
            if L >= min_len:
                ks.append((g["s0"] - calib[n][0]) / L)
    if not ks:
        return None
    ks.sort()
    q = lambda f: round(ks[min(len(ks) - 1, int(f * len(ks)))], 3)
    return {"n": len(ks), "min_len_um": min_len, "p10": q(.1), "p25": q(.25), "p50": q(.5), "p75": q(.75), "p90": q(.9)}


def read_calib(path):
    out = {}
    with open(path) as fh:
        for ln in fh:
            f = ln.rstrip("\n").split("\t")
            if len(f) >= 4 and f[0] == "C":
                out[f[1]] = tuple(float(v) if v not in ("",) else None for v in f[2:4])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("extract")
    ap.add_argument("--moves", required=True)
    ap.add_argument("--report", required=True)
    ap.add_argument("--k", type=float, default=1.0, help="ps per um of a repeated wire")
    ap.add_argument("--target", type=float, default=30.0, help="ps: groups at or above it do not move")
    ap.add_argument("--iters", type=int, default=6)
    ap.add_argument("--max-move", type=float, default=800.0, help="um, cumulative group centroid move (stations / relays)")
    ap.add_argument("--span-margin", type=float, default=None,
                    help="SPAN-GUARD (off by default): um a register may end farther outside the bbox of its sources and loads "
                         "than it started.  50 um lost timing on kv3_pv_v1n; 100 um did not")
    ap.add_argument("--max-move-auto", type=float, default=400.0, help="um, cumulative move of an AUTO / EXTRA logic register")
    ap.add_argument("--guard", type=float, default=0.0, help="ps: no leg may end below min(its current slack, guard)")
    ap.add_argument("--hf", type=int, default=16, help="loads: legs on bigger nets with negative s0 only get a floor")
    ap.add_argument("--max-util", type=float, default=0.7, help="destination bin utilisation cap")
    ap.add_argument("--bin", type=float, default=20.0, help="um, utilisation bin (must match the extract U lines)")
    ap.add_argument("--t0", type=float, default=760.0, help="ps, budget of one added relay segment (period - clk-to-q - setup)")
    ap.add_argument("--min-gain", type=float, default=2.0)
    ap.add_argument("--wide", type=int, default=0, help="flops: groups at least this wide get the wire guard (0 = off, the default)")
    ap.add_argument("--wide-frac", type=float, default=0.5,
                    help="a wide group with fewer than this share of flops below --target may not add summed leg length")
    ap.add_argument("--link", type=float, default=50.0)
    ap.add_argument("--with-reset", action="store_true", help="move reset relay groups too (default: TOOL-RESET owns them)")
    ap.add_argument("--calib", help="stage_balance_calib.tsv of the same DB: fit the flow's ps/um and stop (no solve)")
    a = ap.parse_args(argv)
    if a.k <= 0:
        ap.error("--k must be > 0")
    with open(a.extract) as fh:
        core, blks, insts, legs, rst = parse(fh)
    if a.calib:
        c = calibrate(insts, legs, read_calib(a.calib))
        with open(a.report, "w") as fh:
            json.dump({"calib": c}, fh, indent=1)
        print("STAGEBAL calib", json.dumps(c))
        return 0
    rep, moves, rounds = solve(core, blks, insts, legs, k=a.k, target=a.target, iters=a.iters, max_move=a.max_move,
                               min_gain=a.min_gain, link_um=a.link, rst=rst, with_reset=a.with_reset, guard=a.guard, hf=a.hf,
                               max_move_auto=a.max_move_auto, span_margin=a.span_margin, util=parse.util, bin_um=a.bin, max_util=a.max_util, t0=a.t0,
                               wide=a.wide, wide_frac=a.wide_frac)
    with open(a.moves, "w") as fh:
        for n in sorted(moves):
            fh.write("%s\t%.4f\t%.4f\n" % (n, moves[n][0], moves[n][1]))
    line = summary(rep, moves, a.k) + " rounds=%d rejected=%s" % (rounds, ",".join("%s:%d" % kv for kv in sorted(solve.rejected.items())))
    with open(a.report, "w") as fh:
        json.dump({"summary": line, "k_ps_per_um": a.k, "target_ps": a.target, "groups": rep}, fh, indent=1)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
