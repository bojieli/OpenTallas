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
            insts[f[1]] = {"kind": f[2], "x": float(f[3]), "y": float(f[4])}
        elif t == "R":
            rst.add(f[1])
        elif t == "L":
            legs.setdefault(f[1], []).append({"dir": f[2], "s0": float(f[3]), "ex": float(f[4]), "ey": float(f[5]),
                                              "eref": None if f[6] == "-" else f[6]})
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


def snap_out(x, y, blks, core):
    """nearest point outside every blockage (one pass per blockage, then clamp to core)"""
    for _ in range(3):
        moved = False
        for (x0, y0, x1, y1) in blks:
            if x0 < x < x1 and y0 < y < y1:
                c = [(x - x0, x0 - 0.01, y), (x1 - x, x1 + 0.01, y), (y - y0, x, y0 - 0.01), (y1 - y, x, y1 + 0.01)]
                c.sort(key=lambda v: v[0])
                x, y = c[0][1], c[0][2]
                moved = True
        if not moved:
            break
    if core:
        x = min(max(x, core[0]), core[2])
        y = min(max(y, core[1]), core[3])
    return x, y


def leg_terms(names, pos, legs, gset):
    """-> [(a, P, Q)] per leg of the group in the rotated frame of its translation: L = max(|p - P|, |q - Q|)"""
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
            out.append((lg["s0"], u + v, u - v))
    return out


def worst(terms, k, p=0.0, q=0.0):
    w = math.inf
    for a, P, Q in terms:
        w = min(w, a - k * max(abs(p - P), abs(q - Q)))
    return w


def box_at(terms, k, t):
    """feasible box of rotated translations where every leg has slack >= t, or None"""
    plo = qlo = -math.inf
    phi = qhi = math.inf
    for a, P, Q in terms:
        r = (a - t) / k
        if r < 0:
            return None
        plo = max(plo, P - r); phi = min(phi, P + r)
        qlo = max(qlo, Q - r); qhi = min(qhi, Q + r)
    if plo > phi + 1e-9 or qlo > qhi + 1e-9:
        return None
    return plo, phi, qlo, qhi


def best_translation(terms, k, target):
    """-> (t, dx, dy): the max-min slack (saturated at target) and the translation closest to 0 that reaches it"""
    if not terms:
        return math.inf, 0.0, 0.0
    hi = min(a for a, _, _ in terms)
    if worst(terms, k) >= target:
        return worst(terms, k), 0.0, 0.0
    hi = min(hi, target)
    span = max(max(abs(P), abs(Q)) for _, P, Q in terms) + 1.0
    lo = hi - k * 4 * span
    if box_at(terms, k, lo) is None:
        lo = worst(terms, k)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if box_at(terms, k, mid) is not None:
            lo = mid
        else:
            hi = mid
        if hi - lo < 0.01:
            break
    b = box_at(terms, k, lo)
    if b is None:
        return worst(terms, k), 0.0, 0.0
    p = min(max(0.0, b[0]), b[1])
    q = min(max(0.0, b[2]), b[3])
    return lo, 0.5 * (p + q), 0.5 * (p - q)


def group_slack(names, pos, legs, gset, k):
    return worst(leg_terms(names, pos, legs, gset), k)


def solve(core, blks, insts, legs, k=1.0, target=30.0, iters=6, max_move=2000.0, min_gain=2.0, link_um=50.0, rst=(), with_reset=False):
    groups = make_groups(insts, link_um)
    pos = {n: (r["x"], r["y"]) for n, r in insts.items()}
    base = dict(pos)
    gsets = {g: set(ns) for g, ns in groups.items()}
    before = {g: group_slack(ns, pos, legs, gsets[g], k) for g, ns in groups.items()}
    frozen = set() if with_reset else {g for g, ns in groups.items() if any(n in rst for n in ns)}
    order = [g for g in sorted(groups, key=lambda g: before[g]) if g not in frozen]
    rounds = 0
    for it in range(iters):
        rounds = it + 1
        moved = 0
        for g in order:
            ns = groups[g]
            terms = leg_terms(ns, pos, legs, gsets[g], )
            cur = worst(terms, k)
            if cur >= target:
                continue
            _, dx, dy = best_translation(terms, k, target)
            m = abs(dx) + abs(dy)
            if m < 1.0:
                continue
            if m > max_move:
                dx, dy = dx * max_move / m, dy * max_move / m
            best = None
            for lam in (1.0, 0.75, 0.5, 0.25):
                cand = {n: snap_out(pos[n][0] + lam * dx, pos[n][1] + lam * dy, blks, core) for n in ns}
                save = {n: pos[n] for n in ns}
                pos.update(cand)
                s = group_slack(ns, pos, legs, gsets[g], k)
                pos.update(save)
                if best is None or s > best[0] + 1e-6:
                    best = (s, cand)
                if s >= cur + min_gain and lam == 1.0:
                    break
            if best and best[0] >= cur + min_gain:
                pos.update(best[1])
                moved += 1
        if moved == 0:
            break
    rep = []
    for g, ns in groups.items():
        after = group_slack(ns, pos, legs, gsets[g], k)
        cx0 = sum(base[n][0] for n in ns) / len(ns); cy0 = sum(base[n][1] for n in ns) / len(ns)
        cx1 = sum(pos[n][0] for n in ns) / len(ns); cy1 = sum(pos[n][1] for n in ns) / len(ns)
        rep.append({"group": g, "kind": groups[g] and insts[ns[0]]["kind"], "bits": len(ns), "before_ps": _r(before[g]),
                    "after_ps": _r(after), "move_um": round(abs(cx1 - cx0) + abs(cy1 - cy0), 1),
                    "from": [round(cx0, 1), round(cy0, 1)], "to": [round(cx1, 1), round(cy1, 1)],
                    "need_stages": stages_needed(ns, pos, legs, gsets[g], k), "reset_relay": g in frozen})
    rep.sort(key=lambda r: (r["after_ps"] if r["after_ps"] is not None else 1e9))
    moves = {n: pos[n] for n in insts if abs(pos[n][0] - base[n][0]) + abs(pos[n][1] - base[n][1]) > 0.005}
    return rep, moves, rounds


def stages_needed(names, pos, legs, gset, k, margin=42.0):
    """extra stages the group's worst leg still needs after the move: the leg of fixed part a and length L needs n with
    a - k L / (n + 1) >= -margin; 'logic' when a < -margin (no stage count fixes it)"""
    need = 0
    for n in names:
        x, y = pos[n]
        for lg in legs.get(n, ()):
            if lg["eref"] is not None and lg["eref"] in gset:
                continue
            ex, ey = pos[lg["eref"]] if lg["eref"] is not None and lg["eref"] in pos else (lg["ex"], lg["ey"])
            L = abs(ex - x) + abs(ey - y)
            a = lg["s0"]
            if a - k * L >= -margin:
                continue
            if a + margin <= 0:
                return "logic"
            need = max(need, int(math.ceil(k * L / (a + margin) - 1e-9)) - 1)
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
    ap.add_argument("--max-move", type=float, default=2000.0)
    ap.add_argument("--min-gain", type=float, default=2.0)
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
                               min_gain=a.min_gain, link_um=a.link, rst=rst, with_reset=a.with_reset)
    with open(a.moves, "w") as fh:
        for n in sorted(moves):
            fh.write("%s\t%.4f\t%.4f\n" % (n, moves[n][0], moves[n][1]))
    line = summary(rep, moves, a.k) + " rounds=%d" % rounds
    with open(a.report, "w") as fh:
        json.dump({"summary": line, "k_ps_per_um": a.k, "target_ps": a.target, "groups": rep}, fh, indent=1)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
