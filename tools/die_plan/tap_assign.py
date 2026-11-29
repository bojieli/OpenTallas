#!/usr/bin/env python3
"""tap_assign.py -- T3 placement-driven clock tap assignment (TOOL-TAPASSIGN 11-28, FABLE-TOOLING item 3).  Default OFF: no flow calls it.

Why: clock_taps.tcl hangs every sink on its NEAREST plan tap and then moves sinks only to a tap with room within OT_TAP_REASSIGN_UM, so a
type whose plan taps were sited for another placement keeps a huge tree on one port (S81 leaf t27: 8,988 sinks on one tap; kv_leaf t3 4,485)
and the plan-row cure (tap_derive / added_taps from placed sink bins) is re-derived at every cut from bins that go stale.  T3 instead offers
a DENSE CANDIDATE GRID of tap sites, each clear of the macros by construction, and decides after placement which candidates are used and
which sinks hang on each:

  1. atoms: register pairs (launch -> capture within the dump's walk depth) closer than --pair-um are united (union-find, at most --atom-max
     sinks per atom), so a short pair is never cut across two trees (cross-tap hold / setup, C-XTAP-HOLD / C-XTAP-SETUP);
  2. (--method agglo, default) pair-graph agglomeration: clusters joined by the most launch->capture pairs merge first (heavy-edge
     coarsening) while the union stays <= --hi sinks (default 0.93 * --cap) and its sink box W+H <= --span, then geometric merges of
     neighbours with room, then clusters under --min-keep-frac * --target dissolve atom by atom into neighbours (pair partners first);
     each cluster takes the nearest free candidate within --reach of its median (else a used one it fits, else, with --fill-holes and
     --pitch > 0, a legal new site 'hole_<k>' at its median).  Regions are contiguous and long pairs stay inside one tree, which cuts
     cross-tap ENDPOINTS (each cross-tap path pays the tap window).  Measured on c085: S81 leaf t27 endpoints 11,318 (as built) ->
     10,488, kv_leaf t3 23,353 -> 20,765, with 0 taps over cap / span;
     (--method nearest) capacitated nearest assignment: every (atom, candidate within --reach) pair, nearest first, globally; an atom joins a tap while the tap
     stays <= --target sinks and its sink box W+H <= --span (the OT_TAP_SPAN metric, as clock_taps.tcl / tap_cohort_assign --as-built
     measure it), then a second pass up to --cap; an atom with no such tap is UNASSIGNED (a grid hole: hole_sites names a legal site for it,
     --fill-holes adds them and re-assigns);
  3. a tap left with < --min-sinks sinks moves whole onto used neighbours within reach when they can take it (fewer, fuller trees); new
     (non-port) candidates cost --new-penalty um extra, so existing ports fill first; then --pair-rounds of pair-majority moves (an atom
     joins the tap holding most of its pair partners when cap / span / reach allow); an atom still unplaced goes to the nearest tap
     with room ignoring span (FALLBACK, counted: the verdict fails on it, the kit still gets a complete assignment);
  4. unused candidates stay unloaded.

  tap_assign.py report DUMP.tsv [--pitch 150] [--target 1000] [--cap 1500] [--span 300] [--reach 200] [--pair-um 60] [--atom-max 64]
                [--clear 8.64] [--min-sinks 100] [--fill-holes] [--fill-rounds 4] [--atom-span-frac 0.67] [--json OUT] [--assign OUT.tsv] [--grid OUT.json]
DUMP is tap_assign_dump.tcl / tap_assign_apply.tcl output (D/M/T/S/P/G/F lines).  --pitch 0 = no new candidates (the kit's own ports only:
the in-kit apply path, where the dense grid is already in the plan as clock.added_taps).  G cohorts stay whole; F cohorts keep their tap.  When the S lines were dumped after the kit's own clock_taps.tcl split, Arm A
(the current construct) is read from them as built; otherwise Arm A is the nearest-plan-tap model.  Report only: exit 0 when Arm B has no
tap over --cap, none over --span and nothing unassigned, else 2.  --assign writes `inst<TAB>tap` (tap = an existing port name, or
cand_<i> for a new candidate); --grid writes the candidate grid {name, xy, existing} for the die clock owners.
"""
import argparse
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

STEP_UM = 2.16          # tap lattice (schema.TAP_STEP_UM)
CLEAR_UM = 8.64         # schema.TAP_CLEAR_UM


def read_dump(path):
    d = dict(die=None, macros=[], taps={}, sinks=[], pairs=[], groups={}, fixed={})
    for ln in Path(path).read_text().splitlines():
        p = ln.split("\t")
        k = p[0]
        if k == "D" and len(p) >= 5:
            d["die"] = tuple(float(v) for v in p[1:5])
        elif k == "M" and len(p) >= 7:
            d["macros"].append((p[1], tuple(float(v) for v in p[3:7])))
        elif k == "T" and len(p) >= 4:
            d["taps"][p[1]] = (float(p[2]), float(p[3]))
        elif k == "S" and len(p) >= 6:
            d["sinks"].append((p[1], float(p[3]), float(p[4]), p[5]))
        elif k == "P" and len(p) >= 3:
            d["pairs"].append((p[1], p[2]))
        elif k == "A" and len(p) >= 2:
            d["split"] = p[1]
        elif k == "G" and len(p) >= 3:
            d["groups"][p[1]] = p[2]
        elif k == "F" and len(p) >= 3:
            d["fixed"][p[1]] = p[2]
    return d


def box_wh(pts):
    if not pts:
        return 0.0
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (max(xs) - min(xs)) + (max(ys) - min(ys))


def blocked(x, y, die, boxes, clear):
    x0, y0, x1, y1 = die
    if not (x0 + clear <= x <= x1 - clear and y0 + clear <= y <= y1 - clear):
        return True
    return any(a - clear < x < c + clear and b - clear < y < e + clear for a, b, c, e in boxes)


def legalize(x, y, die, boxes, clear, taken, limit, inside=None):
    """nearest point on the STEP_UM lattice around (x, y), Manhattan rings, that is clear of every macro box by `clear`, inside the die by
    `clear`, >= `clear` from every taken site and (optional) inside(px, py); None when nothing within `limit` um."""
    def ok(px, py):
        return (inside is None or inside(px, py)) and not blocked(px, py, die, boxes, clear) and \
            not any(abs(px - a) < clear and abs(py - b) < clear for a, b in taken)
    if ok(x, y):
        return (x, y)
    for r in range(1, int(limit / STEP_UM) + 1):
        best = None
        for i in range(-r, r + 1):
            j = r - abs(i)
            for jj in {j, -j}:
                px, py = round(x + i * STEP_UM, 3), round(y + jj * STEP_UM, 3)
                if ok(px, py):
                    c = (abs(i) + abs(jj), px, py)
                    best = c if best is None or c < best else best
        if best:
            return best[1:]
    return None


def candidate_grid(die, macros, existing, pitch, clear=CLEAR_UM):
    """existing taps first (always candidates: the die clock already delivers them), then per pitch cell without an existing tap the legal
    site nearest the cell centre INSIDE the cell (so a cell that is mostly macro still offers its channel).  -> [(name, x, y, existing)]"""
    boxes = [b for _, b in macros]
    out = [(n, x, y, True) for n, (x, y) in sorted(existing.items(), key=lambda kv: tap_order(kv[0]))]
    if pitch <= 0:                  # in-kit: the plan's own ports are the candidates (the dense grid lives in clock.added_taps)
        return out
    taken = [(x, y) for _, x, y, _ in out]
    x0, y0, x1, y1 = die
    nx, ny = max(1, int(math.ceil((x1 - x0) / pitch))), max(1, int(math.ceil((y1 - y0) / pitch)))
    wx, wy = (x1 - x0) / nx, (y1 - y0) / ny
    k = 0
    for j in range(ny):
        for i in range(nx):
            a0, b0 = x0 + i * wx, y0 + j * wy
            def inside(px, py, a0=a0, b0=b0):
                return a0 <= px < a0 + wx and b0 <= py < b0 + wy
            if any(inside(a, b) for a, b in taken):
                continue
            s = legalize(a0 + wx / 2, b0 + wy / 2, die, boxes, clear, taken, wx / 2 + wy / 2, inside)
            if s is None:
                continue
            out.append((f"cand_{k}", s[0], s[1], False))
            taken.append(s)
            k += 1
    return out


def tap_order(name):
    if name.startswith("cand_"):
        return (2, int(name[5:]))
    if name.startswith("hole_"):
        return (3, int(name[5:]))
    t = name.rsplit("_t", 1)
    return (1, int(t[1])) if len(t) == 2 and t[1].isdigit() else (0, 0)


class UF:
    """union-find with a size cap and a box cap (W+H of the united sinks), so an atom always fits a tap"""
    def __init__(self, pts):
        n = len(pts)
        self.p = list(range(n)); self.s = [1] * n
        self.b = [(x, x, y, y) for x, y in pts]

    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]; a = self.p[a]
        return a

    def union(self, a, b, cap, box_cap=float("inf")):
        ra, rb = self.find(a), self.find(b)
        if ra == rb or self.s[ra] + self.s[rb] > cap:
            return False
        A, B = self.b[ra], self.b[rb]
        m = (min(A[0], B[0]), max(A[1], B[1]), min(A[2], B[2]), max(A[3], B[3]))
        if (m[1] - m[0]) + (m[3] - m[2]) > box_cap:
            return False
        if self.s[ra] < self.s[rb]:
            ra, rb = rb, ra
        self.p[rb] = ra; self.s[ra] += self.s[rb]; self.b[ra] = m
        return True


def atoms_of(sinks, pairs, pair_um, atom_max, atom_span=float("inf"), groups=None):
    """-> list of atoms, each a list of sink indices; short pairs (Manhattan <= pair_um) united, shortest first, atom <= atom_max sinks and
    its box W+H <= atom_span (a chain of short pairs, e.g. a station row, would otherwise grow an atom no tap box can hold).
    groups {inst: key} (clock_taps.tcl cohorts, G lines) are united first and unconditionally: a cohort is never split."""
    idx = {s[0]: i for i, s in enumerate(sinks)}
    uf = UF([(s[1], s[2]) for s in sinks])
    first = {}
    for inst, key in sorted((groups or {}).items()):
        i = idx.get(inst)
        if i is None:
            continue
        if key in first:
            uf.union(first[key], i, float("inf"))
        else:
            first[key] = i
    cand = []
    for a, b in pairs:
        ia, ib = idx.get(a), idx.get(b)
        if ia is None or ib is None:
            continue
        d = abs(sinks[ia][1] - sinks[ib][1]) + abs(sinks[ia][2] - sinks[ib][2])
        if d <= pair_um:
            cand.append((d, ia, ib))
    for _, ia, ib in sorted(cand):
        uf.union(ia, ib, atom_max, atom_span)
    g = defaultdict(list)
    for i in range(len(sinks)):
        g[uf.find(i)].append(i)
    return list(g.values())


def median_pt(p):
    xs = sorted(q[0] for q in p); ys = sorted(q[1] for q in p)
    return xs[len(xs) // 2], ys[len(ys) // 2]


def agglomerate(atoms, pts, pairs, sidx, hi, span, fixed=None, geo_um=None, rounds=40, min_keep=0, cap_abs=None):
    """pair-graph agglomeration (METIS-style heavy-edge coarsening under a size and box bound) -> clusters [[atom, ...]].
    Phase E: clusters joined by the most launch->capture pairs merge first (heaviest edge, then nearest centroid), while the union stays
    <= hi sinks and its sink box W+H <= span; repeated until nothing merges.  Phase G: clusters that still have room merge with their
    geometrically nearest neighbour (centroid within geo_um, default span) under the same bounds, so trees fill up and small taps vanish.
    Regions are contiguous by construction (a merge never takes a sink across a box bound) and long pairs stay inside one tree wherever
    the bounds allow, which is what cuts cross-tap ENDPOINTS (every cross-tap path pays the tap window).  fixed {atom: tap}: a cluster
    holding a fixed atom keeps that tap; two clusters with different fixed taps never merge."""
    geo_um = span if geo_um is None else geo_um
    n = len(atoms)
    par = list(range(n))
    size = [len(a) for a in atoms]
    bx = []
    sx, sy = [], []
    for a in atoms:
        xs = [pts[i][0] for i in a]; ys = [pts[i][1] for i in a]
        bx.append((min(xs), max(xs), min(ys), max(ys)))
        sx.append(sum(xs)); sy.append(sum(ys))
    pin = dict(fixed or {})

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a

    def ubox(a, b):
        A, B = bx[a], bx[b]
        return (min(A[0], B[0]), max(A[1], B[1]), min(A[2], B[2]), max(A[3], B[3]))

    def ok(a, b):
        if size[a] + size[b] > hi:
            return False
        if a in pin and b in pin and pin[a] != pin[b]:
            return False
        m = ubox(a, b)
        return (m[1] - m[0]) + (m[3] - m[2]) <= span

    def merge(a, b):
        if size[a] < size[b]:
            a, b = b, a
        bx[a] = ubox(a, b); size[a] += size[b]; sx[a] += sx[b]; sy[a] += sy[b]; par[b] = a
        if b in pin:
            pin.setdefault(a, pin.pop(b))
        return a
    atom_of = {i: k for k, a in enumerate(atoms) for i in a}
    w0 = defaultdict(int)
    for a, b in pairs:
        ia, ib = sidx.get(a), sidx.get(b)
        if ia is None or ib is None:
            continue
        ka, kb = atom_of[ia], atom_of[ib]
        if ka != kb:
            w0[(min(ka, kb), max(ka, kb))] += 1

    def cen(a):
        return sx[a] / size[a], sy[a] / size[a]
    for _ in range(rounds):                                   # phase E
        w = defaultdict(int)
        for (a, b), v in w0.items():
            ra, rb = find(a), find(b)
            if ra != rb:
                w[(min(ra, rb), max(ra, rb))] += v
        order = sorted(w.items(), key=lambda kv: (-kv[1], abs(cen(kv[0][0])[0] - cen(kv[0][1])[0]) + abs(cen(kv[0][0])[1] - cen(kv[0][1])[1]), kv[0]))
        done, merged = set(), 0
        for (a, b), _ in order:
            if a in done or b in done or find(a) != a or find(b) != b or not ok(a, b):
                continue
            r = merge(a, b); done.add(a); done.add(b); done.add(r); merged += 1
        if not merged:
            break
    for _ in range(rounds):                                   # phase G
        roots = [a for a in range(n) if find(a) == a and size[a] < hi]
        cell = max(geo_um, 1.0)
        grid = defaultdict(list)
        for a in roots:
            x, y = cen(a)
            grid[(int(x // cell), int(y // cell))].append(a)
        cand = []
        for a in roots:
            x, y = cen(a)
            gx, gy = int(x // cell), int(y // cell)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for b in grid.get((gx + dx, gy + dy), ()):
                        if b > a:
                            bxy = cen(b)
                            dd = abs(bxy[0] - x) + abs(bxy[1] - y)
                            if dd <= geo_um:
                                cand.append((dd, a, b))
        cand.sort()
        done, merged = set(), 0
        for _, a, b in cand:
            if a in done or b in done or not ok(a, b):
                continue
            r = merge(a, b); done.add(a); done.add(b); done.add(r); merged += 1
        if not merged:
            break
    cl = defaultdict(list)
    for k in range(n):
        cl[find(k)].append(k)
    clusters = [v for _, v in sorted(cl.items())]
    pins = {r: t for r, t in pin.items() if find(r) == r}
    if min_keep:
        clusters = absorb_small(clusters, atoms, pts, w0, cap_abs if cap_abs else hi, span, min_keep, geo_um,
                                {k for c in clusters for k in c if find(c[0]) in pins})
    return clusters, pins


def absorb_small(clusters, atoms, pts, w0, cap, span, min_keep, reach_um, pinned_atoms):
    """phase D: a cluster under min_keep sinks is dissolved atom by atom into neighbouring clusters (box distance <= reach_um) that
    stay <= cap and <= span, preferring the one holding most of the atom's pair partners, then the nearest; a cluster none of whose
    atoms can all be placed stays as it is.  Small clusters go first, so fragments end inside the full trees around them."""
    nb = defaultdict(lambda: defaultdict(int))
    for (a, b), v in w0.items():
        nb[a][b] += v; nb[b][a] += v
    owner = {k: ci for ci, c in enumerate(clusters) for k in c}
    size = [sum(len(atoms[k]) for k in c) for c in clusters]
    box = []
    for c in clusters:
        p = [pts[i] for k in c for i in atoms[k]]
        box.append([min(q[0] for q in p), max(q[0] for q in p), min(q[1] for q in p), max(q[1] for q in p)])
    alive = [True] * len(clusters)
    for ci in sorted(range(len(clusters)), key=lambda c: size[c]):
        if size[ci] >= min_keep or not alive[ci] or any(k in pinned_atoms for k in clusters[ci]):
            continue
        plan, tmp_size, tmp_box = [], {}, {}
        for k in clusters[ci]:
            xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
            ax0, ax1, ay0, ay1 = min(xs), max(xs), min(ys), max(ys)
            best = None
            for cj in range(len(clusters)):
                if cj == ci or not alive[cj]:
                    continue
                b = tmp_box.get(cj, box[cj])
                dist = max(0.0, b[0] - ax1, ax0 - b[1]) + max(0.0, b[2] - ay1, ay0 - b[3])
                if dist > reach_um:
                    continue
                m = (min(b[0], ax0), max(b[1], ax1), min(b[2], ay0), max(b[3], ay1))
                if tmp_size.get(cj, size[cj]) + len(atoms[k]) > cap or (m[1] - m[0]) + (m[3] - m[2]) > span:
                    continue
                votes = sum(v for j, v in nb[k].items() if owner.get(j) == cj)
                key = (-votes, dist, cj)
                if best is None or key < best[0]:
                    best = (key, cj, m)
            if best is None:
                plan = None
                break
            _, cj, m = best
            plan.append((k, cj)); tmp_size[cj] = tmp_size.get(cj, size[cj]) + len(atoms[k]); tmp_box[cj] = list(m)
        if not plan:
            continue
        for k, cj in plan:
            clusters[cj].append(k); owner[k] = cj
        for cj, v in tmp_size.items():
            size[cj] = v
        for cj, b in tmp_box.items():
            box[cj] = b
        alive[ci] = False; clusters[ci] = []; size[ci] = 0
    return [c for c, a in zip(clusters, alive) if a and c]


def site_clusters(clusters, atoms, pts, cands, cap, span, reach, die, macros, clear, allow_new, new_penalty, pins):
    """map each cluster to a tap: its pinned tap; else the nearest free candidate within reach of its median (+new_penalty for a
    non-port candidate); else a used one the union still fits (cap, span); else (allow_new) a legal new site at its median ('hole_<k>');
    else unassigned.  -> (tap_of_atom, new_sites [(name, x, y, False)], unassigned atoms)"""
    cxy = {n: (x, y) for n, x, y, _ in cands}
    isnew = {n: not e for n, _, _, e in cands}
    boxes = [b for _, b in macros]
    taken = [(x, y) for _, x, y, _ in cands]
    used, ubx, tap_of, new, un = {}, {}, {}, [], []
    roots = {}
    for ci, c in enumerate(clusters):
        for k in c:
            roots[k] = ci
    pinned_ci = {}
    for r, t in pins.items():
        if r in roots:
            pinned_ci[roots[r]] = t
    order = sorted(range(len(clusters)), key=lambda ci: (ci not in pinned_ci, -sum(len(atoms[k]) for k in clusters[ci])))
    for ci in order:
        mem = [i for k in clusters[ci] for i in atoms[k]]
        p = [pts[i] for i in mem]
        b = (min(q[0] for q in p), max(q[0] for q in p), min(q[1] for q in p), max(q[1] for q in p))
        pick = pinned_ci.get(ci)
        if pick is None:
            mx, my = median_pt(p)
            near = sorted((abs(cxy[n][0] - mx) + abs(cxy[n][1] - my) + (new_penalty if isnew[n] else 0.0), tap_order(n), n)
                          for n in cxy if abs(cxy[n][0] - mx) + abs(cxy[n][1] - my) <= reach)
            pick = next((n for _, _, n in near if n not in used), None)
            if pick is None:
                for _, _, n in near:
                    u = ubx[n]; m = (min(u[0], b[0]), max(u[1], b[1]), min(u[2], b[2]), max(u[3], b[3]))
                    if used[n] + len(mem) <= cap and (m[1] - m[0]) + (m[3] - m[2]) <= span:
                        pick = n
                        break
            if pick is None and allow_new:
                site = legalize(mx, my, die, boxes, clear, taken, reach)
                if site is not None:
                    pick = f"hole_{len(new)}"
                    new.append((pick, site[0], site[1], False)); taken.append(site); cxy[pick] = site; isnew[pick] = True
        if pick is None:
            un.extend(clusters[ci])
            continue
        u = ubx.get(pick, b)
        ubx[pick] = (min(u[0], b[0]), max(u[1], b[1]), min(u[2], b[2]), max(u[3], b[3]))
        used[pick] = used.get(pick, 0) + len(mem)
        for k in clusters[ci]:
            tap_of[k] = pick
    return tap_of, new, un


def capacitated(atoms, pts, cands, target, cap, span, reach, min_sinks=0, fixed=None, new_penalty=0.0):
    """capacitated nearest assignment of atoms to candidate taps -> (tap_of_atom {k: cand}, unassigned [k]).
    Every (atom, candidate) pair with the candidate within `reach` of the atom centroid, nearest first, globally: pass 1 admits an atom when the
    tap stays <= target sinks and its sink box W+H <= span; pass 2 the same up to `cap`.  Then a tap with < min_sinks sinks moves whole to
    used taps within reach (<= target, <= span) when all its atoms fit, so the tree count stays near the load need.
    fixed {atom: cand} (plan-pinned cohorts) are placed first, never moved, and count toward their tap's load and box.
    new_penalty (um) is added to the distance of a candidate that is not an existing port, so existing taps fill first."""
    cen = [(sum(pts[i][0] for i in a) / len(a), sum(pts[i][1] for i in a) / len(a)) for a in atoms]
    cell = max(reach, 1.0)
    grid = defaultdict(list)
    isnew = {n: not e for n, _, _, e in cands}
    for n, x, y, _ in cands:
        grid[(int(x // cell), int(y // cell))].append((n, x, y))
    near = []
    for k, (x, y) in enumerate(cen):
        gx, gy = int(x // cell), int(y // cell)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for n, cx, cy in grid.get((gx + dx, gy + dy), ()):
                    dd = abs(cx - x) + abs(cy - y)
                    if dd <= reach:
                        near.append((dd + (new_penalty if isnew[n] else 0.0), tap_order(n), k, n))
    near.sort()
    load, box, tap_of = defaultdict(int), {}, {}

    def fits(n, k, limit):
        if load[n] + len(atoms[k]) > limit:
            return False
        xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
        b = box.get(n)
        if b is not None:
            xs += [b[0], b[1]]; ys += [b[2], b[3]]
        return (max(xs) - min(xs)) + (max(ys) - min(ys)) <= span

    def put(n, k):
        xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
        b = box.get(n)
        if b is not None:
            xs += [b[0], b[1]]; ys += [b[2], b[3]]
        box[n] = (min(xs), max(xs), min(ys), max(ys))
        load[n] += len(atoms[k]); tap_of[k] = n
    names = {n for n, _, _, _ in cands}
    for k, n in sorted((fixed or {}).items()):
        if n in names:
            put(n, k)
    pinned = set(tap_of)
    for limit in (target, cap):
        for _, _, k, n in near:
            if k not in tap_of and fits(n, k, limit):
                put(n, k)
    if min_sinks:
        cxy = {n: (x, y) for n, x, y, _ in cands}
        members = defaultdict(list)
        for k, n in tap_of.items():
            members[n].append(k)
        for n in sorted((n for n in members if load[n] < min_sinks), key=lambda n: (load[n], tap_order(n))):
            if load[n] >= min_sinks or not members[n] or any(k in pinned for k in members[n]):
                continue
            others = sorted((m for m in members if m != n and load[m] >= load[n] and members[m] and
                             abs(cxy[m][0] - cxy[n][0]) + abs(cxy[m][1] - cxy[n][1]) <= reach),
                            key=lambda m: (abs(cxy[m][0] - cxy[n][0]) + abs(cxy[m][1] - cxy[n][1]), tap_order(m)))
            save = (dict(load), dict(box), dict(tap_of))
            moved = []
            for k in members[n]:
                m = next((m for m in others if abs(cxy[m][0] - cen[k][0]) + abs(cxy[m][1] - cen[k][1]) <= reach and fits(m, k, target)), None)
                if m is None:
                    break
                put(m, k); moved.append((k, m))
            if len(moved) == len(members[n]):
                for k, m in moved:
                    members[m].append(k)
                members[n] = []; load[n] = 0; box.pop(n, None)
            else:
                load, box, tap_of = defaultdict(int, save[0]), save[1], save[2]
    unassigned = [k for k in range(len(atoms)) if k not in tap_of]
    return tap_of, unassigned


def refine_pairs(atoms, pts, pairs, sidx, tap_of, cxy, cap, span, reach, rounds=2, fixed=()):
    """pair-majority post-pass: an atom whose pair partners sit mostly on ANOTHER tap moves there when that tap stays <= cap, its box
    (upper bound: donors keep theirs) <= span and it is within reach of the atom centroid.  -> moves made"""
    atom_of = {i: k for k, a in enumerate(atoms) for i in a}
    nb = defaultdict(list)
    for a, b in pairs:
        ia, ib = sidx.get(a), sidx.get(b)
        if ia is None or ib is None:
            continue
        ka, kb = atom_of[ia], atom_of[ib]
        if ka != kb:
            nb[ka].append(kb); nb[kb].append(ka)
    load, box = defaultdict(int), {}
    for k, n in tap_of.items():
        load[n] += len(atoms[k])
        for i in atoms[k]:
            x, y = pts[i]
            b = box.get(n, (x, x, y, y))
            box[n] = (min(b[0], x), max(b[1], x), min(b[2], y), max(b[3], y))
    moves = 0
    for _ in range(rounds):
        moved = 0
        for k in sorted(nb):
            cur = tap_of.get(k)
            if cur is None or k in fixed:
                continue
            votes = defaultdict(int)
            for j in nb[k]:
                t = tap_of.get(j)
                if t is not None:
                    votes[t] += 1
            if not votes:
                continue
            best = max(sorted(votes, key=tap_order), key=lambda t: votes[t])
            if best == cur or votes[best] <= votes.get(cur, 0):
                continue
            xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
            cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
            if abs(cxy[best][0] - cx) + abs(cxy[best][1] - cy) > reach or load[best] + len(atoms[k]) > cap:
                continue
            b = box[best]
            nbx = (min(b[0], *xs), max(b[1], *xs), min(b[2], *ys), max(b[3], *ys))
            if (nbx[1] - nbx[0]) + (nbx[3] - nbx[2]) > span:
                continue
            box[best] = nbx; load[best] += len(atoms[k]); load[cur] -= len(atoms[k]); tap_of[k] = best
            moved += 1
        moves += moved
        if not moved:
            break
    return moves


def fallback(atoms, pts, unassigned, tap_of, cxy, cap):
    """last resort for atoms no tap could take within reach / span: the nearest tap that stays <= cap (span and reach ignored, so the
    report shows the cost).  -> sinks placed this way"""
    load = defaultdict(int)
    for k, n in tap_of.items():
        load[n] += len(atoms[k])
    placed = 0
    for k in sorted(unassigned, key=lambda k: -len(atoms[k])):
        xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
        cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
        order = sorted(cxy, key=lambda n: (abs(cxy[n][0] - cx) + abs(cxy[n][1] - cy), tap_order(n)))
        n = next((n for n in order if load[n] + len(atoms[k]) <= cap), None)
        if n is not None:
            tap_of[k] = n; load[n] += len(atoms[k]); placed += len(atoms[k])
    return placed


def hole_sites(atoms, unassigned, pts, die, macros, cands, clear, reach):
    """one legal site per cluster of unassigned atoms (nearest the atom's median point, within reach; atoms within reach/2 of a site already
    proposed share it): the grid additions the placement needs -> [(name, x, y, False)]"""
    boxes = [b for _, b in macros]
    taken = [(x, y) for _, x, y, _ in cands]
    out = []
    for k in sorted(unassigned, key=lambda k: -len(atoms[k])):
        mx, my = median_pt([pts[i] for i in atoms[k]])
        if any(abs(mx - x) + abs(my - y) <= reach / 2 for _, x, y, _ in out):
            continue
        s = legalize(mx, my, die, boxes, clear, taken, reach)
        if s is not None:
            out.append((f"hole_{len(out)}", s[0], s[1], False))
            taken.append(s)
    return out


def arm_stats(tap_of_sink, sinks, cxy, pairs, cap, span, short_um, min_sinks=100):
    per = defaultdict(list)
    for i, t in enumerate(tap_of_sink):
        if t is not None:
            per[t].append(i)
    rows = {}
    for t, mem in per.items():
        p = [(sinks[i][1], sinks[i][2]) for i in mem]
        tx, ty = cxy.get(t, (None, None))
        reach = max(abs(x - tx) + abs(y - ty) for x, y in p) if tx is not None else None
        rows[t] = dict(load=len(mem), box_wh=round(box_wh(p), 1), reach=None if reach is None else round(reach, 1))
    idx = {s[0]: i for i, s in enumerate(sinks)}
    xt = xt_short = tot = 0
    xt_cap = set()
    for a, b in pairs:
        ia, ib = idx.get(a), idx.get(b)
        if ia is None or ib is None:
            continue
        tot += 1
        if tap_of_sink[ia] != tap_of_sink[ib]:
            xt += 1
            xt_cap.add(ib)
            if abs(sinks[ia][1] - sinks[ib][1]) + abs(sinks[ia][2] - sinks[ib][2]) <= short_um:
                xt_short += 1
    loads = [r["load"] for r in rows.values()]
    return dict(taps_loaded=len(rows), max_load=max(loads, default=0), over_cap=sorted(t for t, r in rows.items() if r["load"] > cap),
                max_box_wh=max((r["box_wh"] for r in rows.values()), default=0.0),
                over_span=sorted(t for t, r in rows.items() if r["box_wh"] > span),
                max_reach=max((r["reach"] for r in rows.values() if r["reach"] is not None), default=0.0),
                pairs=tot, cross_tap_pairs=xt, cross_tap_short_pairs=xt_short, cross_tap_endpoints=len(xt_cap),
                min_load=min(loads, default=0), under_min=sum(1 for v in loads if v < min_sinks),
                unassigned_sinks=sum(1 for t in tap_of_sink if t is None),
                top=sorted(([t, r["load"], r["box_wh"]] for t, r in rows.items()), key=lambda r: -r[1])[:8], per_tap=rows)


def arm_a(d):
    """the current construct: the dump's own tap per sink when it was taken after the kit split (more than one tap net loaded), else nearest."""
    nets = {s[3] for s in d["sinks"]}
    if d.get("split") == "split" or (d.get("split") is None and (len(nets) > 1 or not d["taps"])):
        return [s[3] for s in d["sinks"]], "as-built (kit clock_taps.tcl split in the dump)"
    taps = d["taps"]
    return [min(taps, key=lambda t: (abs(taps[t][0] - s[1]) + abs(taps[t][1] - s[2]), tap_order(t))) for s in d["sinks"]], \
        "nearest-plan-tap model (dump before the split; cap pass not modelled)"


def run(d, pitch=150.0, target=1000, cap=1500, span=300.0, reach=200.0, pair_um=60.0, atom_max=64, clear=CLEAR_UM, short_um=60.0, fill_holes=False, min_sinks=100, fill_rounds=4, atom_span_frac=0.67, new_penalty=30.0, pair_rounds=2, method="agglo", hi=None, min_keep_frac=0.3):
    """short_um: the report threshold of a SHORT cross-tap pair (hold-risk proxy), independent of the atom radius pair_um."""
    sinks = d["sinks"]
    pts = [(s[1], s[2]) for s in sinks]
    cands = candidate_grid(d["die"], d["macros"], d["taps"], pitch, clear)
    cxy = {n: (x, y) for n, x, y, _ in cands}
    a_tap, a_basis = arm_a(d)
    atoms = atoms_of(sinks, d["pairs"], pair_um, atom_max, span * atom_span_frac, d.get("groups"))
    sidx = {s[0]: i for i, s in enumerate(sinks)}
    atom_of = {i: k for k, a in enumerate(atoms) for i in a}
    fixed = {atom_of[sidx[inst]]: d["fixed"][key] for inst, key in d.get("groups", {}).items()
             if key in d.get("fixed", {}) and inst in sidx}
    if method == "agglo":
        hi = int(hi if hi is not None else max(target, int(0.93 * cap)))
        clusters, pins = agglomerate(atoms, pts, d["pairs"], sidx, hi, span, fixed, min_keep=min_keep_frac * target, cap_abs=cap)
        tap_of_atom, added, unassigned = site_clusters(clusters, atoms, pts, cands, cap, span, reach, d["die"], d["macros"], clear,
                                                       bool(fill_holes and pitch > 0), new_penalty, pins)
        holes_before = sum(len(atoms[k]) for k in unassigned)
        if added:
            cands = cands + added
        rounds = 1 if added else 0
        added = []
    else:
        tap_of_atom, unassigned = capacitated(atoms, pts, cands, target, cap, span, reach, min_sinks, fixed, new_penalty)
    if method != "agglo":
        added = hole_sites(atoms, unassigned, pts, d["die"], d["macros"], cands, clear, reach) if unassigned else []
        holes_before = sum(len(atoms[k]) for k in unassigned)
        rounds = 0
        while fill_holes and added and rounds < fill_rounds:       # each round adds a legal site per remaining hole cluster
            rounds += 1
            nh = sum(1 for c in cands if c[0].startswith("hole_"))
            cands = cands + [(f"hole_{nh + j}", x, y, False) for j, (_, x, y, _) in enumerate(added)]
            tap_of_atom, unassigned = capacitated(atoms, pts, cands, target, cap, span, reach, min_sinks, fixed, new_penalty)
            added = hole_sites(atoms, unassigned, pts, d["die"], d["macros"], cands, clear, reach) if unassigned else []
    cxy = {n: (x, y) for n, x, y, _ in cands}
    remaining_sites = [[n, x, y] for n, x, y, _ in added] if rounds else []
    if method == "agglo":
        remaining_sites = []
    refined = refine_pairs(atoms, pts, d["pairs"], sidx, tap_of_atom, cxy, cap, span, reach, pair_rounds, set(fixed)) if pair_rounds else 0
    fb = fallback(atoms, pts, unassigned, tap_of_atom, cxy, cap) if unassigned else 0
    unassigned = [k for k in unassigned if k not in tap_of_atom]
    b_tap = [None] * len(sinks)
    for k, a in enumerate(atoms):
        for i in a:
            b_tap[i] = tap_of_atom.get(k)
    A = arm_stats(a_tap, sinks, dict(cxy, **d["taps"]), d["pairs"], cap, span, short_um, min_sinks)
    B = arm_stats(b_tap, sinks, cxy, d["pairs"], cap, span, short_um, min_sinks)
    used = set(t for t in b_tap if t)
    grid = dict(pitch_um=pitch, candidates=len(cands), existing=sum(1 for c in cands if c[3]),
                new=sum(1 for c in cands if not c[3]), used=len(used), used_new=sum(1 for c in cands if not c[3] and c[0] in used),
                existing_unused=sorted((c[0] for c in cands if c[3] and c[0] not in used), key=tap_order),
                existing_on_macro=sorted((n for n, (x, y) in d["taps"].items() if blocked(x, y, d["die"], [b for _, b in d["macros"]], 0.0)), key=tap_order))
    holes = [dict(sinks=len(atoms[k]), median=[round(v, 1) for v in median_pt([pts[i] for i in atoms[k]])]) for k in unassigned][:200]
    grid["hole_sites"] = [[n, x, y] for n, x, y, _ in (added if not rounds else [c for c in cands if c[0].startswith("hole_")])]
    grid["remaining_hole_sites"] = remaining_sites
    grid["fill_rounds"] = rounds
    grid["holes_before_fill"] = holes_before
    grid["filled"] = rounds > 0
    B["fallback_sinks"] = fb
    B["pair_moves"] = refined
    ok = not B["over_cap"] and not B["over_span"] and not unassigned and not fb
    rep = dict(sinks=len(sinks), pairs=len(d["pairs"]), atoms=len(atoms), macros=len(d["macros"]), groups=len(set(d.get("groups", {}).values())), fixed_groups=len(d.get("fixed", {})),
               params=dict(pitch=pitch, target=target, cap=cap, span=span, reach=reach, pair_um=pair_um, atom_max=atom_max, clear=clear, short_um=short_um, min_sinks=min_sinks, fill_rounds=fill_rounds, atom_span_frac=atom_span_frac, new_penalty=new_penalty, pair_rounds=pair_rounds, method=method, hi=hi, min_keep_frac=min_keep_frac),
               arm_a_basis=a_basis, A={k: v for k, v in A.items() if k != "per_tap"}, B={k: v for k, v in B.items() if k != "per_tap"},
               grid=grid, holes=holes, verdict="PASS" if ok else "FAIL")
    return rep, cands, b_tap, dict(A=A["per_tap"], B=B["per_tap"])


def summary(rep):
    A, B, g = rep["A"], rep["B"], rep["grid"]
    return (f"TAP_ASSIGN {rep['verdict']} sinks {rep['sinks']} pairs {rep['pairs']} | A max {A['max_load']} over_cap {len(A['over_cap'])} "
            f"box {A['max_box_wh']} over_span {len(A['over_span'])} xtap {A['cross_tap_pairs']} (short {A['cross_tap_short_pairs']}, "
            f"endpoints {A['cross_tap_endpoints']}) taps {A['taps_loaded']} min {A['min_load']} "
            f"| B max {B['max_load']} over_cap {len(B['over_cap'])} box {B['max_box_wh']} over_span {len(B['over_span'])} reach {B['max_reach']} "
            f"xtap {B['cross_tap_pairs']} (short {B['cross_tap_short_pairs']}, endpoints {B['cross_tap_endpoints']}) taps {B['taps_loaded']} "
            f"min {B['min_load']} under_min {B['under_min']} pair_moves {B['pair_moves']} unassigned {B['unassigned_sinks']} "
            f"fallback {B['fallback_sinks']} | grid pitch {g['pitch_um']} cand {g['candidates']} (existing {g['existing']}, new {g['new']}) "
            f"used {g['used']} (new {g['used_new']}) hole_sinks {g['holes_before_fill']} hole_sites {len(g['hole_sites'])}"
            f"{' FILLED' if g['filled'] else ''}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("report")
    r.add_argument("dump")
    r.add_argument("--pitch", type=float, default=150.0)
    r.add_argument("--target", type=int, default=1000)
    r.add_argument("--cap", type=int, default=1500)
    r.add_argument("--span", type=float, default=300.0)
    r.add_argument("--reach", type=float, default=200.0)
    r.add_argument("--pair-um", type=float, default=60.0)
    r.add_argument("--atom-max", type=int, default=64)
    r.add_argument("--clear", type=float, default=CLEAR_UM)
    r.add_argument("--min-sinks", type=int, default=100)
    r.add_argument("--fill-holes", action="store_true", help="add one legal site per grid hole (reported as hole_sites) and re-place")
    r.add_argument("--fill-rounds", type=int, default=4)
    r.add_argument("--new-penalty", type=float, default=30.0, help="um added to the distance of a new (non-port) candidate")
    r.add_argument("--pair-rounds", type=int, default=2, help="pair-majority refinement rounds (0 = off)")
    r.add_argument("--method", choices=("agglo", "nearest"), default="agglo",
                   help="agglo: pair-graph agglomeration, then sites (default); nearest: capacitated nearest-first")
    r.add_argument("--min-keep-frac", type=float, default=0.3, help="agglo: clusters under this fraction of --target are dissolved into neighbours")
    r.add_argument("--hi", type=int, help="agglo cluster size bound (default max(target, 0.93*cap))")
    r.add_argument("--atom-span-frac", type=float, default=0.67, help="atom box W+H cap as a fraction of --span")
    r.add_argument("--json")
    r.add_argument("--assign")
    r.add_argument("--grid")
    a = ap.parse_args(argv)
    d = read_dump(a.dump)
    if d["die"] is None or not d["sinks"]:
        print("TAP_ASSIGN REFUSED: dump has no D line or no S lines", file=sys.stderr)
        return 4
    rep, cands, b_tap, per = run(d, a.pitch, a.target, a.cap, a.span, a.reach, a.pair_um, a.atom_max, a.clear, fill_holes=a.fill_holes, min_sinks=a.min_sinks, fill_rounds=a.fill_rounds, atom_span_frac=a.atom_span_frac, new_penalty=a.new_penalty, pair_rounds=a.pair_rounds, method=a.method, hi=a.hi, min_keep_frac=a.min_keep_frac)
    if a.json:
        Path(a.json).write_text(json.dumps(dict(rep, per_tap=per), indent=1, sort_keys=True))
    if a.assign:
        Path(a.assign).write_text("".join(f"{s[0]}\t{t}\n" for s, t in zip(d["sinks"], b_tap) if t))
    if a.grid:
        Path(a.grid).write_text(json.dumps([dict(name=n, xy=[x, y], existing=e) for n, x, y, e in cands], indent=1))
    print(summary(rep))
    return 0 if rep["verdict"] == "PASS" else 2


if __name__ == "__main__":
    sys.exit(main())
