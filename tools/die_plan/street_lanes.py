#!/usr/bin/env python3
"""C-STREET-LANES (QC-R3-STREET 11-29, class C-STREET): keep ft station rows out of the two places where the kit
stacks other wiring, and de-stack the per-bit station spine of a hub.  A plan-generator pass (rule, not hand seats).

Measured cause (QC 77f2, R6V4 route reports):
  * SPINE.  kit_istations is_bits puts bit b of an E/W-face per-bit chain on the L route pin -> (leaf_x, pin_y) ->
    leaf (normal_first), so every E/W chain of one hub runs its vertical leg, and the station flops on it, on ONE
    column x = leaf_x (N/S faces: one row y = leaf_y).  sle_fe_v2 hub (311, 915): 27 chains, ~11k bits on x 300-325.
    sle_fw_v2 cl6740750e has the same spine; its sibling cl69f5e854 was de-stacked by hand (VISQC-FEFW-1, leg_order
    channel) and is the GOOD form.
  * HUBLEG.  An ft slot whose station rows sit on that spine column: sle_fe_v2 x_su_l0_ctl (456 b, x 250-345) rows
    y 782-791 / 1045-1053 sit on the spine; DRT 30.9k, 19.8k marks in x300-350 y750-800 on u_ist_x_fw_o / u_ist_rd_wo
    nets and u_ft_x_su_l0_ctl_o_3 flops (5_route_drc.rpt-10).
  * EDGE.  ft station rows parallel to a hard-core edge closer than one street (43.2 um, street_rule street_min_um):
    slw_sc_v2 / slw_sc_v1 station rows at the core top edge y 1500-1540 and the core W edge x 275-300 (DRT 51-62k,
    383/388 marks of cl4590432d in x250-300 y1500-1550 on u_ft_x_ctl_su_c_p1_o_0 / fe_stm_p1_o_2 / fw_ctl_p1_o_4).

Rules (all distances are plan constants, no per-type numbers):
  KEEP-OUT  spine box  = [leaf_x - SPINE_HALF, leaf_x + SPINE_HALF] x [y-span of the stacked legs] (N/S: transposed)
                         of every hub with >= SPINE_MIN per-bit normal_first chains on one face axis;
            street band = the EDGE_D-deep strip outside each face of every hard core.
            No ft station row may intersect a keep-out.  A violating slot is re-sited by ft_corridor.place_slot (same
            station count, same windows, same pins: zero cycles, positions only) with the keep-outs added to its
            obstacles, trying the jog coordinates of the slot's free channel; the candidate with the least leg length
            inside keep-outs wins, ties by path length.  Hop budget = max(REACH x 0.98 - 2, the slot's base worst hop).
  DE-STACK  every stacked chain of a SPINE hub gets leg_order channel (KIT-CHAN-1, istation_channel): a channel per
            chain inside the free span between face and leaf, ordered so channels never cross, width bits x CH_UM_PER_BIT
            (>= CH_MIN_UM), clear of ft rows; a sibling type with the same chain (conn, from, to, bits, stations) that
            already carries a channel passes it on (family form).  Routes stay monotone, so every per-bit length and
            hop is unchanged.

    street_lanes.py check PLAN [--types RE] [--out JSON]
    street_lanes.py fix   PLAN --types T1,T2 --out-plan NEW.json --ops OPS.json [--ledger L.json] [--no-destack]
exit 0; `check` lists findings per type (rule, slot/hub, overlap um).  Never a gate.
"""
import argparse
import copy
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]))
import schema as S  # noqa: E402
from gen_phys import type_pins  # noqa: E402
import ft_corridor as FC  # noqa: E402
import istation_channel as IC  # noqa: E402
from tools.die_trial.legal_sites import RowAllocator  # noqa: E402

SPINE_MIN = 3            # per-bit chains of one hub on one face axis that make a spine
SPINE_HEAVY = 6000       # ... carrying at least this many bits (sle_fe_v3 2.7k / slw_fe_v2 clf110fab2 5.5k route clean; sle_fe_v2 10.5k not)
SPINE_PAR = {"x": {"M2", "M3", "M5"}, "y": {"M2", "M4"}}   # ft layers that share the stacked per-bit leg direction
# kit-faithful demand / capacity (demand()) in a 25-um core-street bin that makes an EDGE finding, per direction.
# Calibrated on QC 77f2 vs R6V4 route reports: core-N street H (M4/M6) 0.05 sle_sc_v3 (2 DRT) / 1.0-1.16 slw_sc_v1
# cl4590432d (388 at it40) / 1.75-2.06 slw_sc_v2, sle_sc_v2 (33-37k, 16-17k marks in x250-350 y1500-1550); core-W
# street V (M5/M7) 2.0-3.0 on every sc form, GOOD ones included (1-2k marks), so V only past every GOOD form.
HOT = {"H": 1.25, "V": 3.5}
RISK = {"H": 1.0, "V": 3.0}
EDGE_SEATED = 2           # distinct ft slots with station rows at a hot bin
EDGE_RUN = 3              # hot bins of one street and direction that make a run (a lone bin at a face pin row does not)
BIN = 25.0
SUB = 4
FILL = 0.6
TRK = 1 / 0.048 + 1 / 0.064
SPINE_HALF = 21.6        # half width of the spine keep-out column (5 placement sites of 4.32)
EDGE_D = 43.2            # street_rule street_min_um
CH_UM_PER_BIT = 0.10     # VISQC-FEFW-1 channels: 51 um / 512 b, 55 um / 548 b
CH_MIN_UM = 21.6
CH_FLOOR_PER_BIT = 0.05
CLEAR = 8.64             # channel clearance to an ft row / to the spine column
REACH = 300.0            # cbc_rules.REACH_UM_PER_HOP (QC generator hop)
JOG_STEP = 21.6
MAX_JOGS = 24           # jog coordinates tried per slot, nearest the type centre first
CELL = FC.CELL


# ------------------------------------------------------------------ geometry helpers
def rect_hit(r, s):
    return r[0] < s[2] and s[0] < r[2] and r[1] < s[3] and s[1] < r[3]


def seg_len_in(a, b, box):
    """length of the axis-parallel (or any) segment a-b inside box, sampled every 1 um"""
    L = abs(b[0] - a[0]) + abs(b[1] - a[1])
    n = max(1, int(L))
    t = (np.arange(n) + .5) / n
    x = a[0] + (b[0] - a[0]) * t
    y = a[1] + (b[1] - a[1]) * t
    return float(((x > box[0]) & (x < box[2]) & (y > box[1]) & (y < box[3])).sum() * L / n)


def core_rects(t):
    return [(h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + h["outline_um"][0],
             h["origin_um"][1] + h["outline_um"][1]) for h in t.get("hard_cores", []) or []]


def street_bands(t):
    W, H = t["outline_um"]
    out = []
    for i, (x0, y0, x1, y1) in enumerate(core_rects(t)):
        D = EDGE_D                                            # each band runs on past both corners by one street
        for nm, r in (("N", (x0 - D, y1, x1 + D, y1 + D)), ("S", (x0 - D, y0 - D, x1 + D, y0)),
                      ("E", (x1, y0 - D, x1 + D, y1 + D)), ("W", (x0 - D, y0 - D, x0, y1 + D))):
            r = (max(0.0, r[0]), max(0.0, r[1]), min(W, r[2]), min(H, r[3]))
            if r[2] - r[0] > 1 and r[3] - r[1] > 1:
                out.append((f"street:core{i}.{nm}", r))
    return out


def pins_by_bus(P, tn):
    at = defaultdict(dict)
    for name, bit, _ln, x, y, face in type_pins(P, tn):
        at[name][bit] = (x, y, face)
    return at


def spines(t, at, heavy=None):
    """[(name, box, axis, [entry index], bits)] stacked normal_first per-bit legs: E/W-face chains whose leaf x lie within
    one SPINE_HALF*2 column (N/S faces: leaf y in one row), >= SPINE_MIN chains and >= `heavy` bits (SPINE_HEAVY)"""
    heavy = SPINE_HEAVY if heavy is None else heavy
    buses = {b["name"]: b for b in t.get("buses", [])}
    ents = t.get("internal_stations", []) or []
    legs = {"x": [], "y": []}
    for i, e in enumerate(ents):
        if e.get("bit_route") != "per_bit" or not e.get("conn", "").startswith("bus:") or not e.get("leaf_um"):
            continue
        if e.get("leg_order", "normal_first") != "normal_first" or e.get("bit_sites_um") or e.get("core"):
            continue
        b = buses.get(e["conn"][4:])
        if not b or b.get("face") not in ("N", "S", "E", "W") or int(e.get("bits", 1)) < 2:
            continue
        axis = "x" if b["face"] in ("E", "W") else "y"          # the stacked leg runs at x = leaf_x (E/W faces)
        legs[axis].append((e["leaf_um"][0 if axis == "x" else 1], i))
    out = []
    for axis, L in legs.items():
        L.sort()
        k = 0
        while k < len(L):
            j = k
            while j + 1 < len(L) and L[j + 1][0] - L[k][0] <= 2 * SPINE_HALF:
                j += 1
            idx = [i for _, i in L[k:j + 1]]
            k = j + 1
            bits = sum(int(ents[i].get("bits", 1)) for i in idx)
            if len(idx) < SPINE_MIN or bits < heavy:
                continue
            c = float(np.mean([ents[i]["leaf_um"][0 if axis == "x" else 1] for i in idx]))
            lo, hi = [], []
            for i in idx:
                pc = [p[1] if axis == "x" else p[0] for p in at.get(ents[i]["conn"][4:], {}).values()]
                lv = ents[i]["leaf_um"][1 if axis == "x" else 0]
                if pc:
                    lo.append(min(min(pc), lv)); hi.append(max(max(pc), lv))
            if not lo:
                continue
            box = (c - SPINE_HALF, min(lo), c + SPINE_HALF, max(hi)) if axis == "x" else (min(lo), c - SPINE_HALF, max(hi), c + SPINE_HALF)
            out.append((f"spine:{axis}{c:.0f}/{len(idx)}ch/{bits}b", tuple(float(v) for v in box), axis, idx, bits))
    return out


def station_rows(slot):
    cw, ch = slot.get("bit_site_cell_um") or CELL
    rows = []
    for st in slot.get("bit_sites_um") or []:
        a = np.asarray(st, float)
        if len(a):
            rows.append((float(a[:, 0].min()), float(a[:, 1].min()), float(a[:, 0].max() + cw), float(a[:, 1].max() + ch)))
    return rows


def keepouts(t, at, with_spines=True):
    ko = list(street_bands(t))
    if with_spines:
        ko += [(n, b) for n, b, _, _, _ in spines(t, at)]
    return ko


# ------------------------------------------------------------------ check
def demand(t, at, ft_only=False):
    """kit-faithful per-bit wire demand (kitmodel): {(bin, 'H'|'V'): util}, {bin: {chain: bit-um}}.  Internal per-bit
    stations follow kit_istations (normal_first corner / istation_channel route); ft bits follow pin -> bit sites -> pin,
    each hop an L (longer axis first).  Every SUB-th bit, weight SUB."""
    W, H = t["outline_um"]
    polys = []
    if not ft_only:
        buses = {b["name"]: b for b in t.get("buses", [])}
        for e in t.get("internal_stations", []) or []:
            if not e.get("conn", "").startswith("bus:") or e.get("bit_route") != "per_bit" or not e.get("leaf_um"):
                continue
            bus = e["conn"][4:]
            if bus not in buses:
                continue
            lx, ly = e["leaf_um"]
            bat = at.get(bus, {})
            bits = sorted(bat)
            for i, bit in enumerate(bits):
                if i % SUB:
                    continue
                px, py, face = bat[bit]
                if e.get("leg_order") == "channel":
                    lo, hi = IC.entry_channel(e)
                    pts = IC.path(px, py, lx, ly, face, "in", IC.column(lo, hi, bit, len(bits)))
                else:
                    along = e.get("leg_order", "normal_first") == "along_first"
                    cx, cy = (lx, py) if (face in ("E", "W")) != along else (px, ly)
                    pts = [(px, py), (cx, cy), (lx, ly)]
                polys.append(("is:" + bus, pts))
    for s in t.get("ft_slots", []) or []:
        a, b = at.get(s["name"] + "_i", {}), at.get(s["name"] + "_o", {})
        cw, ch = s.get("bit_site_cell_um") or CELL
        sites = s.get("bit_sites_um") or []
        for bit in range(0, len(a), SUB):
            if bit not in a or bit not in b:
                continue
            chain = [a[bit][:2]] + [(st[bit][0] + cw / 2, st[bit][1] + ch / 2) for st in sites if bit < len(st)] + [b[bit][:2]]
            pts = [chain[0]]
            for p, q in zip(chain, chain[1:]):
                pts += [(q[0], p[1]), q] if abs(q[0] - p[0]) >= abs(q[1] - p[1]) else [(p[0], q[1]), q]
            polys.append(("ft:" + s["name"], pts))
    dem = defaultdict(float)
    who = defaultdict(lambda: defaultdict(float))
    for name, pts in polys:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = abs(x1 - x0) + abs(y1 - y0)
            if L < 1e-6:
                continue
            d = "H" if abs(x1 - x0) >= abs(y1 - y0) else "V"
            n = max(1, int(L / 5.0))
            t_ = (np.arange(n) + .5) / n
            xs, ys = x0 + (x1 - x0) * t_, y0 + (y1 - y0) * t_
            ok = (xs >= 0) & (xs <= W) & (ys >= 0) & (ys <= H)
            for kx, ky in zip((xs[ok] // BIN).astype(int), (ys[ok] // BIN).astype(int)):
                dem[((kx, ky), d)] += SUB * L / n
                who[(kx, ky)][name] += SUB * L / n
    cores = core_rects(t)

    def cap(k):
        bx0, by0 = k[0] * BIN, k[1] * BIN
        ca = sum(max(0, min(bx0 + BIN, c[2]) - max(bx0, c[0])) * max(0, min(by0 + BIN, c[3]) - max(by0, c[1])) for c in cores)
        ca = min(ca, BIN * BIN)
        return FILL * (TRK * (BIN * BIN - ca) + (1 / 0.064) * ca)
    return {kd: v / cap(kd[0]) for kd, v in dem.items()}, who


def street_bins(t):
    """{bin: (core street name, parallel direction)} for 25-um bins whose centre lies in a core street band (outside
    every core); the two bands of a corner both claim its corner bins"""
    out = {}
    cores = core_rects(t)
    for name, r in street_bands(t):
        par = "H" if name[-1] in "NS" else "V"
        for kx in range(int(r[0] // BIN), int(r[2] // BIN) + 1):
            for ky in range(int(r[1] // BIN), int(r[3] // BIN) + 1):
                cx, cy = (kx + .5) * BIN, (ky + .5) * BIN
                if not (r[0] - BIN / 2 <= cx <= r[2] + BIN / 2 and r[1] - BIN / 2 <= cy <= r[3] + BIN / 2):
                    continue
                if any(c[0] < cx < c[2] and c[1] < cy < c[3] for c in cores):
                    continue
                out.setdefault((kx, ky), []).append((name, par))
    return out


def edge_hot(t, at, level=None):
    """[(bin, street, dir, util, util_other, top chains)] core-street bins whose demand in either direction reaches
    level[dir] (default RISK)"""
    level = level or RISK
    util, who = demand(t, at, ft_only=True)     # ft bundles only: explicit bit sites, rigid; kit per-bit station L routes
    #                                             overstate (GOOD su_l0 forms model 2.1-2.9 on is: legs and route clean)
    out = []
    W, H = t["outline_um"]
    nx, ny = int((W - 1e-6) // BIN), int((H - 1e-6) // BIN)
    for k, lst in street_bins(t).items():
        if k[0] in (0, nx) or k[1] in (0, ny):
            continue      # face pin-row bins: the ft pins fan in there by construction (st_a 72-mark residual is macro pin access)
        u = {d: util.get((k, d), 0.0) for d in "HV"}
        for d in "HV":
            if u[d] >= level[d]:
                top = sorted(who[k].items(), key=lambda kv: -kv[1])[:5]
                out.append((k, lst[0][0], d, round(u[d], 2), round(u["V" if d == "H" else "H"], 2), [n for n, _ in top]))
    return out


def findings(P, tn, t=None):
    t = t if t is not None else P.types[tn]
    at = pins_by_bus(P, tn)
    out = []
    sp = spines(t, at)
    for n, box, axis, idx, bits in sp:
        out.append(dict(rule="SPINE", where=n, box=[round(v, 1) for v in box], bits=bits,
                        chains=[t["internal_stations"][i]["conn"] for i in idx]))
        for s in t.get("ft_slots", []) or []:
            if not (set(s.get("layers") or []) & SPINE_PAR[axis]):
                continue
            for j, r in enumerate(station_rows(s)):
                if rect_hit(r, box):
                    out.append(dict(rule="HUBLEG", slot=s["name"], width=int(s["width"]), layers=s.get("layers"),
                                    station=j + 1, row=[round(v, 1) for v in r], keepout=n))
    sib, form = sibling_form(P, tn)
    if len(form) >= SPINE_MIN:
        out.append(dict(rule="FORM", sibling=sib, chains=sorted(k[0] for k in form),
                        why="normal_first per-bit chains whose exact sibling chain carries the channel de-stack form"))
    if core_rects(t):
        hot = edge_hot(t, at)
        runs = Counter((name, d) for k, name, d, u, uo, top in hot if u >= HOT[d])
        rows = [(s["name"], r) for s in t.get("ft_slots", []) or [] for r in station_rows(s)]

        def seated(k):
            """distinct ft slots with a station row within one bin of bin k"""
            g = ((k[0] - 1) * BIN, (k[1] - 1) * BIN, (k[0] + 2) * BIN, (k[1] + 2) * BIN)
            return {n for n, r in rows if rect_hit(r, g)}
        for k, name, d, u, uo, top in hot:
            # a street bin is a defect when the bundles running it also seat station rows there (sc core-N street:
            # x_fe_stm_p1 / x_stm_fe_p1 / x_stm_fe rows + the N-S x_ctl_su_c_p* rows); one straight bundle passing a
            # street with its stations elsewhere routes (st_a b_hw_ctl_hc0 H 2.6 in core11.N, 72-mark pin-access residual)
            rule = ("EDGE" if u >= HOT[d] and runs[(name, d)] >= EDGE_RUN and len(seated(k)) >= EDGE_SEATED
                    else "EDGE-RISK")
            out.append(dict(rule=rule, bin=[k[0] * BIN, k[1] * BIN], street=name, dir=d,
                            util=u, util_other=uo, chains=top))
    return out


# ------------------------------------------------------------------ fix: ft slots
def base_worst_hop(slot, a, b):
    cw, ch = slot.get("bit_site_cell_um") or CELL
    st = [np.asarray(x, float) + np.array([cw / 2, ch / 2]) for x in slot.get("bit_sites_um") or []]
    if not st or any(len(x) != len(a) for x in st):
        return 0.0
    chain = [a, *st, b]
    return max(float(np.abs(q - p).sum(axis=1).max()) for p, q in zip(chain, chain[1:]))


def leg_in_keepouts(path, ko, lane):
    tot = 0.0
    for p, q in zip(path, path[1:]):
        for _, box in ko:
            g = (box[0] - lane, box[1] - lane, box[2] + lane, box[3] + lane)
            tot += seg_len_in(p, q, g)
    return tot


def resite_slot(t, slot, a, b, macro_boxes, ko, alloc, log):
    W, H = t["outline_um"]
    fin, fout = slot["in_face"], slot["out_face"]
    base_hop = base_worst_hop(slot, a, b)
    budget = max(REACH * .98 - 2.0, base_hop)
    lane = (len(a)) * FC.LANE_UM_PER_BIT
    boxes = list(macro_boxes) + [box for _, box in ko]
    cands = [None]
    if S.OPP[fin] == fout:
        span = H if fin in "NS" else W
        mid = span / 2
        cands += sorted((float(v) for v in np.arange(JOG_STEP, span - JOG_STEP / 2, JOG_STEP)), key=lambda v: abs(v - mid))
    best = None
    base_used = set(alloc.used)
    tried = 0
    for jog in cands:
        if tried >= MAX_JOGS:
            break
        alloc.used = set(base_used)
        tried += 1
        try:
            sites, cents, path, led = FC.place_slot(slot, a, b, fin, fout, W, H, boxes, alloc, budget, jog=jog,
                                                     jog_lane=lane if jog is not None else None)
        except (ValueError, FC.NoChain):   # noqa: PERF203
            continue
        rows = [(float(s_[:, 0].min()) - CELL[0] / 2, float(s_[:, 1].min()) - CELL[1] / 2,
                 float(s_[:, 0].max()) + CELL[0] / 2, float(s_[:, 1].max()) + CELL[1] / 2) for s_ in sites]
        hit = sum(1 for r in rows for _, box in ko if rect_hit(r, box))
        inko = leg_in_keepouts(path, ko, lane / 2)
        score = (hit, round(inko / 10.0), led["len_um"])
        if best is None or score < best[0]:
            best = (score, jog, sites, cents, path, led, set(alloc.used))
        if score[0] == 0 and score[1] == 0:
            break
    alloc.used = set(base_used)
    if best is None:
        log.append(dict(slot=slot["name"], result="NO-CHAIN", budget_um=round(budget, 1)))
        return None
    score, jog, sites, cents, path, led, used = best
    alloc.used = used
    reps = [np.asarray(st)[np.argmin(np.abs(np.asarray(st) - c).sum(axis=1))] for st, c in zip(sites, cents)]
    regs = [a.mean(axis=0).round(4).tolist()] + [r.round(4).tolist() for r in reps]
    bit_sites = [(p - np.array([CELL[0] / 2, CELL[1] / 2])).round(6).tolist() for p in sites]
    log.append(dict(slot=slot["name"], width=int(slot["width"]), result="RESITED", jog_um=jog, rows_in_keepout=score[0],
                    spine_leg_um=score[1], len_um=led["len_um"], hops_um=led.get("hops_um"), base_worst_hop_um=round(base_hop, 1),
                    budget_um=round(budget, 1), path=led.get("path")))
    return regs, bit_sites


def fix_ft(P, tn, t, log, edge_rules=("EDGE",)):
    """re-site the ft slots named by HUBLEG findings and the ft chains carrying a hot street bin (EDGE), with the
    heavy spines and the hot street bands as extra obstacles"""
    at = pins_by_bus(P, tn)
    f = findings(P, tn, t)
    hot_streets = {x["street"] for x in f if x["rule"] in edge_rules}
    bad = {x["slot"] for x in f if x["rule"] == "HUBLEG"}
    names = {s["name"] for s in t.get("ft_slots", [])}
    for x in f:
        if x["rule"] in edge_rules:
            bad |= {c[3:] for c in x["chains"] if c.startswith("ft:") and c[3:] in names}
    ko = [(n, b) for n, b, _, _, _ in spines(t, at)] + [(n, r) for n, r in street_bands(t) if n in hot_streets]
    bad = sorted(bad)
    if not bad:
        return []
    W, H = t["outline_um"]
    macro_boxes = list(S.placed_macro_boxes(t, halo=FC.KEEPOFF).values())
    alloc = RowAllocator((4.32, 4.32, W - 4.32, H - 4.32), blocked=macro_boxes + [b for _, b in ko], cell_size=CELL,
                         column_pitch=2.16, row_pitch=.27, origin=(4.32, 4.32))
    for s in t.get("ft_slots", []):
        if s["name"] in bad:
            continue
        cw, ch = s.get("bit_site_cell_um") or CELL
        for st in s.get("bit_sites_um") or []:
            for x, y in st:
                alloc.reserve_rectangle((x, y, x + cw, y + ch))
    for e in t.get("internal_stations", []) or []:
        cw, ch = e.get("bit_site_cell_um") or CELL
        for st in list(e.get("bit_sites_um") or []) + ([e["face_bit_sites_um"]] if e.get("face_bit_sites_um") else []):
            for x, y in st:
                alloc.reserve_rectangle((x, y, x + cw, y + ch))
    ops = []
    slots = t["ft_slots"]
    for name in sorted(bad, key=lambda n: -next(int(s["width"]) for s in slots if s["name"] == n)):
        i = next(k for k, s in enumerate(slots) if s["name"] == name)
        s = slots[i]
        wd = int(s["width"]) + 1
        try:
            a = np.array([at[name + "_i"][k][:2] for k in range(wd)], float)
            b = np.array([at[name + "_o"][k][:2] for k in range(wd)], float)
        except KeyError as ex:
            log.append(dict(slot=name, result="NO-PINS", why=str(ex)))
            continue
        r = resite_slot(t, s, a, b, macro_boxes, ko, alloc, log)
        if r is None:
            continue
        regs, bit_sites = r
        base = f"/partition_types/{tn}/ft_slots/{i}"
        ops.append(dict(op="replace", path=base + "/regs_um", old=s.get("regs_um"), value=regs))
        ops.append(dict(op="replace", path=base + "/bit_sites_um", old=s.get("bit_sites_um"), value=bit_sites))
        if s.get("bit_site_cell_um") != list(CELL):
            ops.append(dict(op="replace", path=base + "/bit_site_cell_um", old=s.get("bit_site_cell_um"), value=list(CELL)))
        s["regs_um"], s["bit_sites_um"], s["bit_site_cell_um"] = regs, bit_sites, list(CELL)
    return ops


# ------------------------------------------------------------------ fix: spine de-stack (internal stations)
def chain_key(e):
    return (e.get("conn"), int(e.get("bits", 0)), tuple(e.get("from_um") or ()), tuple(e.get("to_um") or ()),
            len(e.get("regs_um") or []))


def _destackable(e):
    return (e.get("bit_route") == "per_bit" and e.get("leg_order", "normal_first") == "normal_first"
            and str(e.get("conn", "")).startswith("bus:") and e.get("leaf_um") and not e.get("bit_sites_um")
            and not e.get("core") and not e.get("start_core") and int(e.get("bits", 0)) >= 16)


def sibling_form(P, tn):
    """(sibling type, {chain_key: entry}) -- the same-family type (same side + family prefix) whose channel chains match
    the most of this type's destackable chains exactly (conn, bits, from, to, station count): that chain's channel and
    stations are the sibling's proven form (VISQC-FEFW-1 cl69f5e854 for sle_fw_v2 cl6740750e)"""
    fam = tn.split("__")[0][:6]
    mine = {chain_key(e) for e in P.types[tn].get("internal_stations", []) or [] if _destackable(e)}
    best = (0, None, {})
    for un in sorted(P.types):
        if un == tn or un.split("__")[0][:6] != fam:
            continue
        ch = {chain_key(e): e for e in P.types[un].get("internal_stations", []) or []
              if e.get("leg_order") == "channel" and e.get("channel_um") and chain_key(e) in mine}
        if len(ch) > best[0]:
            best = (len(ch), un, ch)
    return best[1], best[2]


def channel_regs(e, bat, face, d_in, lo, hi):
    """station centroids of a channel chain, chain order (IC.sites per bit, as taps.per_bit_station_sites)"""
    lx, ly = e["leaf_um"]
    n = len(e["regs_um"])
    acc = np.zeros((n, 2))
    for bit, (px, py, _f) in sorted(bat.items()):
        acc += np.asarray(IC.sites(px, py, lx, ly, face, "in" if d_in else "out", lo, hi, bit, len(bat), n))
    return (acc / max(1, len(bat))).round(4).tolist()


def _set(ops, base, e, k, v):
    ops.append(dict(op="replace", path=f"{base}/{k}", old=e.get(k), value=v))
    e[k] = v


def destack(P, tn, t, log):
    """FORM (sibling inheritance) then SPINE (packer, adv_bus_channel band rule) -> leg_order channel ops"""
    import adv_bus_channel as ABC
    at = pins_by_bus(P, tn)
    ents = t.get("internal_stations", []) or []
    buses = {b["name"]: b for b in t.get("buses", [])}
    ops = []
    sib, form = sibling_form(P, tn)
    for i, e in enumerate(ents):
        if _destackable(e) and chain_key(e) in form:
            f = form[chain_key(e)]
            base = f"/partition_types/{tn}/internal_stations/{i}"
            _set(ops, base, e, "leg_order", "channel")
            _set(ops, base, e, "channel_um", list(f["channel_um"]))
            _set(ops, base, e, "regs_um", copy.deepcopy(f["regs_um"]))
            log.append(dict(rule="FORM", conn=e["conn"], bits=int(e["bits"]), channel_um=f["channel_um"], source=sib))
    for name, box, axis, idx, bits in spines(t, at):
        if axis != "x":
            log.append(dict(rule="SPINE", spine=name, result="N/S-face spine: no packer (adv_bus_channel is E/W only)"))
            continue
        for face in ("E", "W"):
            fixed, todo = ABC._items(t, face)
            want = {ents[i]["conn"] for i in idx if buses[ents[i]["conn"][4:]]["face"] == face}
            todo = [it for it in todo if it["conn"] in want]
            if not todo:
                continue
            # ft station rows are fixed obstacles for the bands (a band never runs through an ft station row)
            for s in t.get("ft_slots", []) or []:
                for r in station_rows(s):
                    fixed.append(dict(conn="ft:" + s["name"], w=r[2] - r[0], px=r[0], lx=r[2], ylo=r[1], yhi=r[3],
                                      lo=r[0] - CLEAR, hi=r[2] + CLEAR))
            W = float(t["outline_um"][0])
            placed = list(fixed)
            for it in sorted(todo, key=lambda x: (-x["w"], -(x["yhi"] - x["ylo"]), x["conn"])):
                r = ABC._place(dict(it), placed, W, 0.0, face)
                if r is None:
                    log.append(dict(rule="SPINE", spine=name, conn=it["conn"], result="UNFIT (strip; adv_bus_channel growth ask)"))
                    continue
                placed.append(dict(it, lo=r[0], hi=r[1]))
                i = next(k for k in idx if ents[k]["conn"] == it["conn"])
                e = ents[i]
                bus = e["conn"][4:]
                base = f"/partition_types/{tn}/internal_stations/{i}"
                _set(ops, base, e, "leg_order", "channel")
                _set(ops, base, e, "channel_um", [r[0], r[1]])
                _set(ops, base, e, "regs_um", channel_regs(e, at[bus], face, buses[bus].get("dir") == "in", r[0], r[1]))
                log.append(dict(rule="SPINE", spine=name, conn=e["conn"], bits=int(e["bits"]), channel_um=[r[0], r[1]]))
    return ops


# ------------------------------------------------------------------ driver
def load(path):
    raw = json.loads(Path(path).read_text())
    return raw, S.Plan(raw)


def cmd_check(a):
    raw, P = load(a.plan)
    pat = re.compile(a.types or ".")
    rep = {}
    for tn in sorted(P.types):
        if not pat.search(tn):
            continue
        try:
            f = findings(P, tn)
        except Exception as ex:  # noqa: BLE001
            f = [dict(rule="ERROR", why=f"{type(ex).__name__}: {ex}")]
        if f:
            rep[tn] = f
            c = Counter(x["rule"] for x in f)
            print(f"{tn}: " + " ".join(f"{k}={v}" for k, v in sorted(c.items())))
            for x in f:
                if x["rule"] == "FORM":
                    print(f"   FORM {len(x['chains'])} chains from {x['sibling']}")
                elif x["rule"] == "SPINE":
                    print(f"   SPINE {x['where']} box {x['box']}")
                elif x["rule"] == "HUBLEG":
                    print(f"   HUBLEG {x['slot']}/{x['width']}b {x['layers']} station {x['station']} row {x['row']} in {x['keepout']}")
                elif x["rule"] in ("EDGE", "EDGE-RISK"):
                    print(f"   {x['rule']} bin x{x['bin'][0]:.0f} y{x['bin'][1]:.0f} {x['street']} {x['dir']} {x['util']} (other {x['util_other']}) :: {' '.join(x['chains'])}")
                else:
                    print("  ", x)
    if a.out:
        Path(a.out).write_text(json.dumps(dict(schema="opentallas.street_lanes.check.v1", plan=a.plan,
                                               plan_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(),
                                               types=rep), indent=1) + "\n")
    return 0


def entry_ops(tn, before, after):
    """plan_ops.v1 replace ops, one per changed ft_slots / internal_stations entry (whole entry: row_gate apply_ops
    replaces existing keys only, and leg_order / channel_um are new keys on a normal_first chain)"""
    ops = []
    for key in ("internal_stations", "ft_slots"):
        for i, (o, n) in enumerate(zip(before.get(key) or [], after.get(key) or [])):
            if o != n:
                ops.append(dict(op="replace", path=f"/partition_types/{tn}/{key}/{i}", old=o, value=n))
    return ops


def cmd_fix(a):
    raw, P = load(a.plan)
    ops, ledger = [], {}
    risk = set((a.edge_risk or "").split(","))
    for tn in a.types.split(","):
        t = P.types[tn]
        before = copy.deepcopy({k: t.get(k) for k in ("internal_stations", "ft_slots")})
        pre = findings(P, tn, t)
        log = []
        if not a.no_destack:
            destack(P, tn, t, log)
        if not a.no_ft:
            fix_ft(P, tn, t, log, ("EDGE", "EDGE-RISK") if tn in risk else ("EDGE",))
        o = entry_ops(tn, before, t)
        ops += o
        after = findings(P, tn, t)
        ledger[tn] = dict(log=log, before=Counter(f["rule"] for f in pre), after=Counter(f["rule"] for f in after),
                          after_findings=after, ops=len(o))
        print(f"{tn}: {len(o)} entry ops; before {dict(Counter(f['rule'] for f in pre))} after {dict(Counter(f['rule'] for f in after))}")
        for r in log:
            print("   ", {k: v for k, v in r.items() if k != "path"})
    for tn in a.types.split(","):                 # schema.Plan may hold its own copy of the type dicts
        raw["partition_types"][tn] = P.types[tn]
    Path(a.out_plan).write_text(json.dumps(raw) + "\n")
    Path(a.ops).write_text(json.dumps(dict(schema="plan_ops.v1", tool="tools/die_plan/street_lanes.py", base=a.plan,
                                           base_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(), ops=ops)) + "\n")
    if a.ledger:
        Path(a.ledger).write_text(json.dumps(ledger, indent=1, default=list) + "\n")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("plan"); c.add_argument("--types"); c.add_argument("--out")
    f = sub.add_parser("fix"); f.add_argument("plan"); f.add_argument("--types", required=True)
    f.add_argument("--out-plan", required=True); f.add_argument("--ops", required=True); f.add_argument("--ledger")
    f.add_argument("--no-destack", action="store_true"); f.add_argument("--no-ft", action="store_true")
    f.add_argument("--edge-risk", help="types whose EDGE-RISK streets are re-sited too (family members of an EDGE type)")
    a = ap.parse_args(argv)
    return cmd_check(a) if a.cmd == "check" else cmd_fix(a)


if __name__ == "__main__":
    sys.exit(main())
