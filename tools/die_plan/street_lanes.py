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

  LEAFLEG   a channel / along_first per-bit chain (>= LEAF_MIN bits) whose leaf-side leg is SHARED by every bit (all
            bits run one line y = leaf_y from the channel to the leaf, >= LEAF_LEN): sle_fw st_eo 1087 b, three ranks
            5-7 um tall at y 1428-1458 (FABLE-QC-CONGEST 11-29: H 1.5-1.6 at x 125-425).  Fix (band): the chain gets
            explicit per-bit sites (kit_istations exact banks, same station count, same leaf / pins / regs count) on
            the route pin -> channel column -> band row -> leaf column -> leaf, band rows bits / BAND_BITS_PER_UM um
            across the leg, so each rank lies across its hop; bit order chosen so turning legs never cross.
  RANK      an explicit-site station (ft slot) of >= LEAF_MIN bits whose outgoing hop runs along one axis while the
            station spans less than bits / BAND_BITS_PER_UM across it (st_a b_hw_ctl_hc0 S1: 1574 b in a 28-um strip
            x 367-542, hop west; FABLE-QC-CONGEST: needs a 54-um band).  Fix (--rank): the station is re-seated as a
            column (row) across the hop, band = bits / BAND_BITS_PER_UM, bits in the order of their next-station
            coordinate, centred on the old centroid; refused when any per-bit hop exceeds the slot's base worst hop.
  MOVE      (fix --move T:RE:DX) shift the hard cores of T whose inst matches RE by DX um (grid-preserving multiple of
            4.32), refused when a moved core (+ halo) leaves the outline or meets another core (+ halo); relay sites,
            station regs and explicit sites inside a moved footprint are projected out (RE_PROTECT names refuse).
  LANDFACE  (opt-in, check / fix --landface --bound-rtl DIR; landface.py) a dense core pin window takes one landing bank: a
            landing-pad line whose kit segment form puts more than one stage per bit on the capture station gets
            budgets.r_dly_lockup.<type>.pad_min_stations; other station buses' sites leave the window's 25-um landing zone.

    street_lanes.py check PLAN [--types RE] [--out JSON] [--landface --bound-rtl DIR [--ref-dirs D ..] [--repo DIR]]
    street_lanes.py fix   PLAN --types T1,T2 --out-plan NEW.json --ops OPS.json [--ledger L.json] [--no-destack] [--landface ...]
    street_lanes.py colcheck PLAN [--types RE] [--out JSON]          (C-STREET-COL plan-level col_v / channel_h proxy)
    street_lanes.py colfix   PLAN --types T1,T2 --out-plan NEW.json --ops OPS.json [--ledger L.json]
exit 0; `check` lists findings per type (rule, slot/hub, overlap um).  Never a gate.
"""
import argparse
import copy
import hashlib
import json
import math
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
import landface as LF  # noqa: E402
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
LEAF_MIN = 1024          # bits of a per-bit chain / ft slot that make a LEAFLEG / RANK finding (FABLE-QC-CONGEST measured: 1088-b st_eo, 1574-b hc0)
LEAF_LEN = 2 * BIN       # shared leaf-leg length that makes it (one bit-um per bit on ONE line)
BAND_BITS_PER_UM = 48.2 * 0.6   # FABLE-QC-CONGEST band rule: M2+M4+M6 (or M3+M5+M7) 48.2 tracks/um at 0.6 use
BAND_CLEAR = 8.64        # band keeps this far inside the outline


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
    for i, e, face, L, nb in leaf_legs(t, at):
        out.append(dict(rule="LEAFLEG", conn=e["conn"], bits=nb, face=face, shared_um=round(L, 1), entry=i,
                        leg_order=e.get("leg_order")))
    for name, j, d, span, need in thin_ranks(t, at):
        out.append(dict(rule="RANK", slot=name, station=j + 1, hop_dir=d, span_um=round(span, 1), need_um=round(need, 1)))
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


# ------------------------------------------------------------------ LEAFLEG: shared leaf leg -> explicit band sites
def _tr(face, p):
    """E/W faces keep (x, y); N/S faces are the transpose (so the shared leg is always horizontal)"""
    return (p[1], p[0]) if face in ("N", "S") else (p[0], p[1])


def _bandable(e):
    return (e.get("bit_route") == "per_bit" and str(e.get("conn", "")).startswith("bus:") and e.get("leaf_um")
            and not e.get("bit_sites_um") and not e.get("core") and not e.get("start_core")
            and e.get("leg_order") in ("channel", "along_first") and len(e.get("regs_um") or []) >= 1)


def leaf_legs(t, at):
    """[(entry index, entry, face, shared length, nbits)] chains whose leaf-side leg is one line for every bit"""
    buses = {b["name"]: b for b in t.get("buses", [])}
    out = []
    for i, e in enumerate(t.get("internal_stations", []) or []):
        if not _bandable(e):
            continue
        b = buses.get(e["conn"][4:])
        bat = at.get(e["conn"][4:], {})
        if not b or b.get("face") not in ("N", "S", "E", "W") or len(bat) < LEAF_MIN:
            continue
        face = b["face"]
        lx, _ly = _tr(face, e["leaf_um"])
        if e["leg_order"] == "channel":
            lo, hi = IC.entry_channel(e)
            L = max(0.0, lo - lx, lx - hi)
        else:   # along_first: pin column (the face) -> leaf, all bits on y = leaf_y
            L = abs(lx - float(np.median([_tr(face, v[:2])[0] for v in bat.values()])))
        if L >= LEAF_LEN:
            out.append((i, e, face, L, len(bat)))
    return out


def band_paths(t, e, bat, face):
    """{bit: in-direction polyline (pin -> leaf)} with the shared leaf leg spread over a band of rows"""
    W, H = t["outline_um"]
    W, H = (H, W) if face in ("N", "S") else (W, H)
    lx, ly = _tr(face, e["leaf_um"])
    bits = sorted(bat)
    nb = len(bits)
    P = {b: _tr(face, bat[b][:2]) for b in bits}
    if e["leg_order"] == "channel":
        lo, hi = IC.entry_channel(e)
        col = {b: IC.column(lo, hi, b, nb) for b in bits}
    else:
        col = {b: P[b][0] for b in bits}
    hb = max(CH_MIN_UM, nb / BAND_BITS_PER_UM)
    y0 = min(max(ly - hb / 2, BAND_CLEAR), H - BAND_CLEAR - hb)
    below = float(np.mean([P[b][1] for b in bits])) < ly
    # the bit whose vertical leg turns first (column nearest the leaf; along_first: pin nearest the band) takes the
    # row nearest the pins, so no turning leg crosses a later bit's band row
    key = (lambda b: abs(col[b] - lx)) if e["leg_order"] == "channel" else (lambda b: abs(P[b][1] - ly))
    order = sorted(bits, key=lambda b: (key(b), b))
    rows = {}
    for r, b in enumerate(order):
        f = (r + .5) / nb
        rows[b] = y0 + hb * (f if below else 1 - f)
    out = {}
    for b in bits:
        px, py = P[b]
        pts = [(px, py), (col[b], py), (col[b], rows[b]), (lx, rows[b]), (lx, ly)]
        out[b] = [_tr(face, q) for q in pts]
    return out, hb


def band_entry(t, e, bat, face, d_in, alloc):
    """explicit per-bit sites for a LEAFLEG chain: (bit_sites_um per station in data order, regs_um, ledger)"""
    n = len(e["regs_um"])
    paths, hb = band_paths(t, e, bat, face)
    bits = sorted(bat)
    pts = np.zeros((n, len(bits), 2))
    for j, b in enumerate(bits):
        poly = paths[b] if d_in else paths[b][::-1]
        L = IC.length(poly)
        for k in range(n):
            pts[k, j] = IC.point_at(poly, L * (k + 1) / (n + 1))
    sites = np.zeros_like(pts)
    for k in range(n):
        across = pts[k, :, 1] if face in ("E", "W") else pts[k, :, 0]
        for j in np.argsort(across, kind="stable"):
            p, _ = alloc.allocate(pts[k, j], 1, max_radius_um=40.0)
            sites[k, j] = p[0]
    ends_a = np.array([bat[b][:2] for b in bits], float)
    ends_b = np.repeat(np.asarray(e["leaf_um"], float)[None], len(bits), axis=0)
    chain = [ends_a, *sites, ends_b] if d_in else [ends_b, *sites, ends_a]
    hops = [float(np.abs(q - p).sum(axis=1).max()) for p, q in zip(chain, chain[1:])]
    disp = float(np.abs(sites - pts).sum(axis=2).max())
    reps = [s_[np.argmin(np.abs(s_ - s_.mean(axis=0)).sum(axis=1))].round(4).tolist() for s_ in sites]
    corner = [(s_ - np.array([CELL[0] / 2, CELL[1] / 2])).round(6).tolist() for s_ in sites]
    return corner, reps, dict(band_um=round(hb, 1), hops_um=[round(h, 1) for h in hops], max_alloc_disp_um=round(disp, 2))


def base_entry_hop(e, bat, face, d_in):
    """worst planned per-bit hop of the chain as the kit routes it now"""
    lx, ly = e["leaf_um"]
    n = len(e["regs_um"])
    worst = 0.0
    for b, (px, py, _f) in sorted(bat.items()):
        if e.get("leg_order") == "channel":
            lo, hi = IC.entry_channel(e)
            worst = max(worst, IC.worst_hop(px, py, lx, ly, face, "in", lo, hi, b, len(bat), n))
        else:
            worst = max(worst, (abs(px - lx) + abs(py - ly)) / (n + 1))
    return worst


def fix_band(P, tn, t, log):
    at = pins_by_bus(P, tn)
    found = leaf_legs(t, at)
    if not found:
        return
    W, H = t["outline_um"]
    macro_boxes = list(S.placed_macro_boxes(t, halo=FC.KEEPOFF).values())
    alloc = RowAllocator((4.32, 4.32, W - 4.32, H - 4.32), blocked=macro_boxes, cell_size=CELL,
                         column_pitch=2.16, row_pitch=.27, origin=(4.32, 4.32))
    for s in t.get("ft_slots", []) or []:
        cw, ch = s.get("bit_site_cell_um") or CELL
        for st in s.get("bit_sites_um") or []:
            for x, y in st:
                alloc.reserve_rectangle((x, y, x + cw, y + ch))
    for e in t.get("internal_stations", []) or []:
        cw, ch = e.get("bit_site_cell_um") or CELL
        for st in list(e.get("bit_sites_um") or []) + ([e["face_bit_sites_um"]] if e.get("face_bit_sites_um") else []):
            for x, y in st:
                alloc.reserve_rectangle((x, y, x + cw, y + ch))
    buses = {b["name"]: b for b in t.get("buses", [])}
    for i, e, face, L, nb in sorted(found, key=lambda f: -f[4]):
        bus = e["conn"][4:]
        d_in = buses[bus].get("dir") == "in"
        base = base_entry_hop(e, at[bus], face, d_in)
        keep = set(alloc.used)
        corner, reps, led = band_entry(t, e, at[bus], face, d_in, alloc)
        budget = max(IC.KIT_LIMIT_UM - 3.0, base)
        if max(led["hops_um"]) > budget + 1e-6:
            alloc.used = keep
            log.append(dict(rule="LEAFLEG", conn=e["conn"], result="OVER-BUDGET", base_worst_hop_um=round(base, 1), **led))
            continue
        for k in ("bit_route", "leg_order", "channel_um"):
            e.pop(k, None)
        e["bit_sites_um"], e["bit_site_cell_um"], e["regs_um"] = corner, list(CELL), reps
        e["note"] = (str(e.get("note", "")) + " | C-STREET-2 LEAFLEG band (street_lanes.py): shared leaf leg spread "
                     f"over a {led['band_um']} um band, explicit per-bit sites").strip(" |")
        log.append(dict(rule="LEAFLEG", conn=e["conn"], bits=nb, shared_um=round(L, 1), result="BANDED",
                        base_worst_hop_um=round(base, 1), **led))


# ------------------------------------------------------------------ RANK: explicit station laid along its hop
def _slot_chain(s, at):
    """[in pins, station sites..., out pins] centres (n x 2 arrays), or None"""
    a, b = at.get(s["name"] + "_i", {}), at.get(s["name"] + "_o", {})
    wd = int(s["width"]) + 1
    if len(a) < wd or len(b) < wd or not s.get("bit_sites_um"):
        return None
    cw, ch = s.get("bit_site_cell_um") or CELL
    st = [np.asarray(x, float) + np.array([cw / 2, ch / 2]) for x in s["bit_sites_um"]]
    if any(len(x) != wd for x in st):
        return None
    A = np.array([a[k][:2] for k in range(wd)], float)
    B = np.array([b[k][:2] for k in range(wd)], float)
    return [A, *st, B]


def thin_ranks(t, at):
    """[(slot, station index, 'H'|'V', across-hop span, needed span)]"""
    out = []
    for s in t.get("ft_slots", []) or []:
        if int(s["width"]) + 1 < LEAF_MIN:
            continue
        ch = _slot_chain(s, at)
        if ch is None:
            continue
        need = (int(s["width"]) + 1) / BAND_BITS_PER_UM
        for j in range(1, len(ch) - 1):
            d = ch[j + 1].mean(axis=0) - ch[j].mean(axis=0)
            hdir = "H" if abs(d[0]) >= abs(d[1]) else "V"
            span = float(np.ptp(ch[j][:, 1 if hdir == "H" else 0]))
            if span < 0.75 * need:
                out.append((s["name"], j - 1, hdir, span, need))
    return out


def local_peak(t, prv, cur, nxt):
    """(in-hop peak, out-hop peak): demand / capacity (25-um bins, max over H/V) of the per-bit hops prv -> cur and
    cur -> nxt alone (each hop an L, longer axis first, as demand())"""
    return tuple(_hop_peak(t, a_, b_, len(cur)) for a_, b_ in ((prv, cur), (cur, nxt)))


def _hop_peak(t, a_, b_, nb):
    dem = defaultdict(float)
    for _one in (0,):
        for k in range(0, nb, SUB):
            p, q = a_[k], b_[k]
            c = (q[0], p[1]) if abs(q[0] - p[0]) >= abs(q[1] - p[1]) else (p[0], q[1])
            for (x0, y0), (x1, y1) in ((p, c), (c, q)):
                L = abs(x1 - x0) + abs(y1 - y0)
                if L < 1e-6:
                    continue
                d = "H" if abs(x1 - x0) >= abs(y1 - y0) else "V"
                n = max(1, int(L / 5.0))
                tt = (np.arange(n) + .5) / n
                for kx, ky in zip(((x0 + (x1 - x0) * tt) // BIN).astype(int), ((y0 + (y1 - y0) * tt) // BIN).astype(int)):
                    dem[((kx, ky), d)] += SUB * L / n
    cores = core_rects(t)

    def cap(k):
        bx0, by0 = k[0] * BIN, k[1] * BIN
        ca = sum(max(0, min(bx0 + BIN, c[2]) - max(bx0, c[0])) * max(0, min(by0 + BIN, c[3]) - max(by0, c[1])) for c in cores)
        ca = min(ca, BIN * BIN)
        return FILL * (TRK * (BIN * BIN - ca) + (1 / 0.064) * ca)
    return max((v / cap(kd[0]) for kd, v in dem.items()), default=0.0)


def fix_rank(P, tn, t, log):
    at = pins_by_bus(P, tn)
    thin = thin_ranks(t, at)
    if not thin:
        return
    W, H = t["outline_um"]
    macro_boxes = list(S.placed_macro_boxes(t, halo=FC.KEEPOFF).values())
    by = defaultdict(list)
    for name, j, d, span, need in thin:
        by[name].append((j, d, need))
    for s in t.get("ft_slots", []) or []:
        if s["name"] not in by:
            continue
        alloc = RowAllocator((4.32, 4.32, W - 4.32, H - 4.32), blocked=macro_boxes, cell_size=CELL,
                             column_pitch=2.16, row_pitch=.27, origin=(4.32, 4.32))
        for o in t.get("ft_slots", []) or []:
            cw, ch_ = o.get("bit_site_cell_um") or CELL
            for k, st in enumerate(o.get("bit_sites_um") or []):
                if o is s and k in {j for j, _, _ in by[s["name"]]}:
                    continue
                for x, y in st:
                    alloc.reserve_rectangle((x, y, x + cw, y + ch_))
        for e in t.get("internal_stations", []) or []:
            cw, ch_ = e.get("bit_site_cell_um") or CELL
            for st in list(e.get("bit_sites_um") or []) + ([e["face_bit_sites_um"]] if e.get("face_bit_sites_um") else []):
                for x, y in st:
                    alloc.reserve_rectangle((x, y, x + cw, y + ch_))
        chain = _slot_chain(s, at)
        base = max(float(np.abs(q - p).sum(axis=1).max()) for p, q in zip(chain, chain[1:]))
        new = [c.copy() for c in chain]
        done = []
        for j, d, need in sorted(by[s["name"]]):
            # tilt the rank: the across-hop coordinate of each site moves by slope x (its along-hop offset) + shift, so
            # the bundle leaves over `need` um instead of one strip; bit layout and order unchanged.  The smallest
            # |slope| that reaches `need` with every in / out hop of the station <= the slot's base worst hop wins.
            ax = 1 if d == "H" else 0
            cur, prv, nxt = new[j + 1], new[j], new[j + 2]
            m = cur[:, 1 - ax].mean()
            feas = {}
            for sl in np.arange(-1.0, 1.0001, 0.025):
                for sh in np.arange(-48.0, 48.01, 2.0):
                    T = cur.copy()
                    T[:, ax] += sl * (T[:, 1 - ax] - m) + sh
                    if float(np.ptp(T[:, ax])) < need:
                        continue
                    T, _d = FC.project(T, macro_boxes, (4.32 + 1, 4.32 + 1, W - 4.32 - 1, H - 4.32 - 1))
                    h = max(float(np.abs(T - prv).sum(axis=1).max()), float(np.abs(nxt - T).sum(axis=1).max()))
                    if h <= base - 0.5 and (round(sl, 3) not in feas or h < feas[round(sl, 3)][0]):
                        feas[round(sl, 3)] = (h, sl, sh, T)
            # among the hop-feasible tilts, the one with the lowest peak demand of the station's own two hops wins;
            # none when no tilt beats the station as it is
            # the out hop (the bundle the thin rank launches) must get lower and the in hop no higher than it was
            pick, (i0, o0) = None, local_peak(t, prv, cur, nxt)
            for h, sl, sh, T in feas.values():
                pi, po = local_peak(t, prv, T, nxt)
                if po < o0 - 0.05 and pi <= max(i0, po) + 1e-6 and (pick is None or max(pi, po) < pick[0]):
                    pick = (max(pi, po), sl, sh, T, pi, po)
            log.append(dict(rule="RANK", slot=s["name"], station=j + 1, peak_in_out_before=[round(i0, 2), round(o0, 2)],
                            peak_in_out_after=[round(pick[4], 2), round(pick[5], 2)] if pick else None,
                            tilt=round(pick[1], 3) if pick else None))
            if pick is None:
                continue
            done.append(j)
            q = pick[3]
            out = np.zeros_like(q)
            for b in np.argsort(q[:, ax], kind="stable"):
                p, _ = alloc.allocate(q[b], 1, max_radius_um=40.0)
                out[b] = p[0]
            new[j + 1] = out
        hops = [float(np.abs(q_ - p_).sum(axis=1).max()) for p_, q_ in zip(new, new[1:])]
        if not done:
            log.append(dict(rule="RANK", slot=s["name"], result="NO-TILT within the base worst hop", base_worst_hop_um=round(base, 1)))
            continue
        if max(hops) > base + 1e-6:
            log.append(dict(rule="RANK", slot=s["name"], result="OVER-BUDGET", base_worst_hop_um=round(base, 1),
                            hops_um=[round(h, 1) for h in hops]))
            continue
        s["bit_sites_um"] = [(x - np.array([CELL[0] / 2, CELL[1] / 2])).round(6).tolist() for x in new[1:-1]]
        s["bit_site_cell_um"] = list(CELL)
        reps = [x[np.argmin(np.abs(x - x.mean(axis=0)).sum(axis=1))].round(4).tolist() for x in new[1:-1]]
        if len(s.get("regs_um") or []) == len(reps) + 1:
            s["regs_um"] = [s["regs_um"][0]] + reps
        log.append(dict(rule="RANK", slot=s["name"], result="RESEATED", stations=[j + 1 for j in done],
                        band_um=[round(nd, 1) for _, _, nd in by[s["name"]]], base_worst_hop_um=round(base, 1),
                        hops_um=[round(h, 1) for h in hops]))


# ------------------------------------------------------------------ MOVE: shift a hard-core column (re-floor)
RE_PROTECT = re.compile(r"u_rrl_|reset|rst|ctap|clk_t")


def move_cores(P, tn, t, rx, dx, log):
    W, H = t["outline_um"]
    if abs(dx / 4.32 - round(dx / 4.32)) > 1e-6:
        raise SystemExit(f"--move {tn}: dx {dx} is not a multiple of 4.32 (placement / track grid)")
    pat = re.compile(rx)
    cores = t.get("hard_cores", []) or []
    mv = [k for k, h in enumerate(cores) if pat.search(h.get("inst", ""))]
    if not mv:
        raise SystemExit(f"--move {tn}: no hard core matches {rx}")

    def box(h, halo=True):
        g = float(h.get("halo_um") or 0.0) if halo else 0.0
        x, y = h["origin_um"]; w, hh = h["outline_um"]
        return (x - g, y - g, x + w + g, y + hh + g)
    grow = lambda b: (b[0] - FC.KEEPOFF, b[1] - FC.KEEPOFF, b[2] + FC.KEEPOFF, b[3] + FC.KEEPOFF)  # noqa: E731
    old_foot = [grow(box(h)) for h in cores]
    keep = copy.deepcopy({k: t[k] for k in ("hard_cores", "relay_sites", "internal_stations") if k in t})
    try:
        _move_cores(t, tn, mv, cores, dx, box, grow, old_foot, log)
    except SystemExit:
        t.update(keep)          # a refused move leaves the type as it was
        raise


_RELAY_RE = (re.compile(r"(.*)\.r\[(\d+)\]\[(\d+)\]$"), re.compile(r"(.*)\.q\[(\d+)\]$"))


def relay_chain_hops(rs):
    """{(chain, bit): max Manhattan hop between consecutive relay stages}: relay sites named X.r[stage][bit] ... X.q[bit]
    (the q register is the chain's last stage)"""
    ch = defaultdict(dict)
    for n, p in rs.items():
        m = _RELAY_RE[0].match(n)
        if m:
            ch[(m.group(1), int(m.group(3)))][int(m.group(2))] = p
            continue
        m = _RELAY_RE[1].match(n)
        if m:
            ch[(m.group(1), int(m.group(2)))][10 ** 6] = p
    out = {}
    for k, st in ch.items():
        pts = [st[s] for s in sorted(st)]
        if len(pts) > 1:
            out[k] = max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:]))
    return out


def station_hops(e):
    """max Manhattan hop along an internal station chain from_um -> regs_um -> to_um"""
    pts = [p for p in [e.get("from_um")] + list(e.get("regs_um") or []) + [e.get("to_um")] if p]
    return max((abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:])), default=0.0)


def _move_cores(t, tn, mv, cores, dx, box, grow, old_foot, log):
    W, H = t["outline_um"]
    # REVA B2/B3 (11-29): a move may not lengthen any relay or station hop past max(its base hop, KIT_LIMIT - 3)
    hop0 = relay_chain_hops(t.get("relay_sites") or {})
    st0 = {e.get("conn"): station_hops(e) for e in t.get("internal_stations", []) or []}
    for k in mv:
        cores[k]["origin_um"] = [round(cores[k]["origin_um"][0] + dx, 4), cores[k]["origin_um"][1]]
    for k in mv:
        b = box(cores[k], halo=False)
        if b[0] < 0 or b[2] > W:
            raise SystemExit(f"--move {tn}: {cores[k]['inst']} leaves the outline")
        for j, h in enumerate(cores):
            if j != k and rect_hit(box(cores[k]), box(h)) and min(box(cores[k])[2], box(h)[2]) - max(box(cores[k])[0], box(h)[0]) > 1e-6:
                raise SystemExit(f"--move {tn}: {cores[k]['inst']} meets {h['inst']}")
    foot = [(lambda b: (b[0] - FC.KEEPOFF, b[1] - FC.KEEPOFF, b[2] + FC.KEEPOFF, b[3] + FC.KEEPOFF))(box(cores[k])) for k in mv]
    # REVA/REVB B1 (11-29): only the footprints of cores that STAY count as "already covered"; a site in a moved core's own old
    # halo / keep-off ring is swept by that core and must move with it (60 relays landed inside SRAM bodies otherwise)
    stay_foot = [f for j, f in enumerate(old_foot) if j not in set(mv)]

    def inside(p):
        """newly covered: inside a moved footprint and not inside any footprint before the move (a site already in a
        halo between two cores of the column stays where the plan put it)"""
        return (any(f[0] < p[0] < f[2] and f[1] < p[1] < f[3] for f in foot)
                and not any(f[0] < p[0] < f[2] and f[1] < p[1] < f[3] for f in stay_foot))
    bounds = (4.32 + 1, 4.32 + 1, W - 4.32 - 1, H - 4.32 - 1)
    pushed = []
    rs = t.get("relay_sites") or {}
    hits = [n for n, p in rs.items() if inside(p)]
    bad = [n for n in hits if RE_PROTECT.search(n)]
    if bad:
        raise SystemExit(f"--move {tn}: protected relay sites inside the moved footprint: {bad[:5]}")
    now_foot = [grow(box(h)) for h in cores]

    def free(p):
        return not any(f[0] < p[0] < f[2] and f[1] < p[1] < f[3] for f in now_foot) and bounds[0] <= p[0] <= bounds[2]
    for n in hits:
        p = [rs[n][0] + dx, rs[n][1]]                 # a site the column swept over moves with the column
        if not free(p):
            q, _d = FC.project(np.array([rs[n]], float), now_foot, bounds)
            p = q[0].tolist()
        rs[n] = [round(float(p[0]), 4), round(float(p[1]), 4)]
    pushed += [("relay", n) for n in hits]
    for e in t.get("internal_stations", []) or []:
        regs = e.get("regs_um") or []
        hi = [j for j, p in enumerate(regs) if inside(p)]
        if hi:
            q, _d = FC.project(np.array([regs[j] for j in hi], float), [grow(box(h)) for h in cores], bounds)
            for j, p in zip(hi, q):
                regs[j] = [round(float(p[0]), 4), round(float(p[1]), 4)]
            pushed.append(("regs", e["conn"]))
        for st in e.get("bit_sites_um") or []:
            if any(inside(p) for p in st):
                raise SystemExit(f"--move {tn}: explicit sites of {e['conn']} inside the moved footprint")
    for s in t.get("ft_slots", []) or []:
        for st in s.get("bit_sites_um") or []:
            if any(inside(p) for p in st):
                raise SystemExit(f"--move {tn}: ft slot {s['name']} sites inside the moved footprint")
    for tp in (t.get("clock") or {}).get("taps") or []:
        if inside(tp.get("xy") or (-1, -1)):
            raise SystemExit(f"--move {tn}: clock tap {tp['name']} inside the moved footprint (TOOL-RESET / tap owner)")
    body = [box(h) for h in cores]                    # by construction: nothing the plan places may end in a core + halo
    stuck = [n for n, p in rs.items() if any(c[0] < p[0] < c[2] and c[1] < p[1] < c[3] for c in body)]
    stuck += [e["conn"] for e in t.get("internal_stations", []) or [] for p in e.get("regs_um") or []
              if any(c[0] < p[0] < c[2] and c[1] < p[1] < c[3] for c in body)]
    if stuck:
        raise SystemExit(f"--move {tn}: {len(stuck)} relay / station sites inside a core + halo after the move: {stuck[:5]}")
    lim = IC.KIT_LIMIT_UM - 3
    long_r = sorted(((h, k) for k, h in relay_chain_hops(rs).items() if h > max(hop0.get(k, 0.0), lim) + 1e-6), reverse=True)
    long_s = sorted(((station_hops(e), e.get("conn")) for e in t.get("internal_stations", []) or []
                     if station_hops(e) > max(st0.get(e.get("conn"), 0.0), lim) + 1e-6), reverse=True)
    if long_r or long_s:
        raise SystemExit(f"--move {tn}: hops past max(base, {lim:.0f} um): {len(long_r)} relay chains {[(round(h, 1), k[0][-40:]) for h, k in long_r[:3]]}, "
                         f"{len(long_s)} station chains {[(round(h, 1), c) for h, c in long_s[:3]]}")
    gaps = sorted({round(min((box(h, False)[0] for h in cores if box(h, False)[0] >= box(cores[k], False)[2] - 1e-6
                                and box(h, False)[1] < box(cores[k], False)[3] and box(h, False)[3] > box(cores[k], False)[1]),
                               default=W) - box(cores[k], False)[2], 2) for k in mv})
    log.append(dict(rule="MOVE", cores=[cores[k]["inst"] for k in mv], dx_um=dx, relay_pushed=sum(1 for k, _ in pushed if k == "relay"),
                    regs_pushed=[n for k, n in pushed if k == "regs"], east_clear_um=gaps))


# ------------------------------------------------------------------ COLUMN (C-STREET-COL, QC-R3-SUL1ST 11-29)
# Measured cause (77f2 su_l1 place probes, geom_rules demand attributed per net): the free strip between a hard-core
# stack and its pin face has the capacity (E column average 0.45 slw / 0.62 sle at the worst cuts) but every per-bit
# chain and ft bundle runs its vertical leg in the same few x columns: slw x_su_c_i x3 share ONE channel [440, 524]
# (1,770 bits) over the cws0 station blocks (x 453-493); sle x_su_c_i -> lane6/lane7 along_first legs stack on x 610-620
# (col_v 3.4) and the lane4/5 chain + rsf on x 433-443 (3.0).  Rule: every vertical-running per-bit chain of the strip
# gets its OWN channel band (KIT-CHAN-1 leg_order channel) and every N/S ft bundle its own station band; bands whose
# y spans overlap are disjoint, width = bits x um_per_bit (COL_DPB, densest COL_DPB[-1] = CH_FLOOR_PER_BIT), placed
# nearest the item's current legs, off every macro (kit chain_macro_hits on the bit routes), every bit hop <= the
# kit channel limit (403) / the slot's base worst hop.  Positions only: station counts, pins, windows unchanged (0 cycles).
COL_DPB = (0.1, 0.08, 0.065, CH_FLOOR_PER_BIT, 0.04, 0.034)
COL_MIN_DY = 43.2          # a chain whose vertical leg is shorter than one street does not run along the strip
COL_MIN_BITS = 16
COL_GAP = 0.54             # band to band (two M3 tracks)
COL_EDGE = 4.32            # band to a core face / the outline
COL_STEP = 0.54
COL_CAP = 0.75 / 0.036 + 0.75 / 0.048      # geom_rules V tracks / um (M3 + M5, TRACK_DERATE 0.75)
COL_CAPH = 0.75 / 0.036 + 0.75 / 0.048     # H (M2 + M4)
COL_WIN = 10.0
COL_CUT = 5.0
KIT_HOP = 403.0
COL_FT_HOP = 385.0         # an ft re-site may lengthen a hop up to 385 um (18 um margin to the kit 403 limit)


def _kit():
    import kit_istations as KI
    return KI


def col_strip(t, face):
    """(x0, x1) free strip between the hard-core stack and the face (E: right of the stack, W: left of it), or None"""
    W, H = t["outline_um"]
    big = [c for c in core_rects(t) if (c[3] - c[1]) >= 0.15 * H and (c[2] - c[0]) >= 0.3 * W]
    if not big:
        return None
    if face == "E":
        x0 = max(c[2] for c in big) + COL_EDGE
        return (x0, W - COL_EDGE) if W - COL_EDGE - x0 >= 43.2 else None
    x1 = min(c[0] for c in big) - COL_EDGE
    return (COL_EDGE, x1) if x1 - COL_EDGE >= 43.2 else None


def _pins(P, tn):
    out = {}
    for name, bit, _ln, x, y, _f in type_pins(P, tn):
        out.setdefault(name, {})[int(bit)] = (float(x), float(y))
    return out


def chain_starts(P, tn, t, e, b, pins):
    """{bit: (x, y)} kit starts of a per-bit chain (core chains: kit_istations.chain_starts; bus chains: the face pins)"""
    bp = pins.get(b["name"], {})
    W = len(bp) - 1
    if e.get("core"):
        st = _kit().chain_starts(tn, t, e, b, None if e.get("start_core") else W, None, bp)
        keep = {int(x) for x in e["core_bits"]} | {max(st)}
        return {k: v for k, v in st.items() if k in keep}, max(st) + 1
    return dict(bp), W + 1


def bit_path(e, b, px, py, bit, nb, chan=None):
    """the kit's planned per-bit polyline of a chain (pin side first)"""
    lx, ly = e["leaf_um"]
    face = b["face"]
    lo_hi = chan if chan is not None else (IC.entry_channel(e) if e.get("leg_order") == "channel" else None)
    if lo_hi is not None:
        return IC.path(px, py, lx, ly, face, "in", IC.column(lo_hi[0], lo_hi[1], bit, nb))
    along = e.get("leg_order", "normal_first") == "along_first"
    c = (lx, py) if (face in "EW") != along else (px, ly)
    return [(px, py), c, (lx, ly)]


def ft_paths(t, s, at):
    a, b = at.get(s["name"] + "_i", {}), at.get(s["name"] + "_o", {})
    cw, ch = s.get("bit_site_cell_um") or CELL
    sites = s.get("bit_sites_um") or []
    out = []
    for bit in sorted(a):
        if bit not in b:
            continue
        chain = [a[bit][:2]] + [(st[bit][0] + cw / 2, st[bit][1] + ch / 2) for st in sites if bit < len(st)] + [b[bit][:2]]
        pts = [chain[0]]
        for p, q in zip(chain, chain[1:]):
            pts += [(q[0], p[1]), q] if abs(q[0] - p[0]) >= abs(q[1] - p[1]) else [(p[0], q[1]), q]
        out.append(pts)
    return out


def col_polys(P, tn, t):
    """[(item, [polyline per bit])] the kit-planned routes of every per-bit chain and every ft bundle"""
    pins = _pins(P, tn)
    at = pins_by_bus(P, tn)
    buses = {b["name"]: b for b in t.get("buses", [])}
    out = []
    for i, e in enumerate(t.get("internal_stations", []) or []):
        b = buses.get(str(e.get("conn", ""))[4:])
        if b is None or e.get("bit_route") != "per_bit" or not e.get("leaf_um") or b.get("face") not in ("N", "S", "E", "W"):
            continue
        try:
            st, nb = chain_starts(P, tn, t, e, b, pins)
        except SystemExit:
            continue
        out.append((f"is:{i}:{e['conn'][4:]}", [bit_path(e, b, x, y, k, nb) for k, (x, y) in sorted(st.items())]))
    for s in t.get("ft_slots", []) or []:
        out.append((f"ft:{s['name']}", ft_paths(t, s, at)))
    return out


def col_metric(t, polys):
    """plan-level geom_rules proxy: col_v (10-um columns on horizontal cuts), channel_h (10-um windows on vertical cuts
    outside cores) = planned per-bit leg crossings / (window x tracks per um); every bit leg crosses a cut once.
    -> dict(col_v, col_v_at, channel_h, channel_h_at, top contributors)"""
    W, H = t["outline_um"]
    cores = core_rects(t)
    V = defaultdict(lambda: defaultdict(float))     # (cut y) -> {(x bin): n}
    Hh = defaultdict(lambda: defaultdict(float))
    whoV, whoH = defaultdict(Counter), defaultdict(Counter)
    ycuts = np.arange(COL_CUT / 2, H, COL_CUT)
    xcuts = np.arange(COL_CUT / 2, W, COL_CUT)
    for name, lines in polys:
        for pts in lines:
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                if abs(x1 - x0) < 1e-6 and abs(y1 - y0) > 1e-6:          # vertical leg crosses horizontal cuts
                    lo, hi = sorted((y0, y1))
                    xb = int(x0 // COL_WIN)
                    for c in ycuts[(ycuts > lo) & (ycuts < hi)]:
                        V[c][xb] += 1.0
                        whoV[(c, xb)][name] += 1
                elif abs(y1 - y0) < 1e-6 and abs(x1 - x0) > 1e-6:
                    lo, hi = sorted((x0, x1))
                    yb = int(y0 // COL_WIN)
                    for c in xcuts[(xcuts > lo) & (xcuts < hi)]:
                        Hh[c][yb] += 1.0
                        whoH[(c, yb)][name] += 1

    def free(x, y):
        return not any(c[0] < x < c[2] and c[1] < y < c[3] for c in cores)
    bestv, besth = (0.0, None), (0.0, None)
    for c, row in V.items():
        for xb, n in row.items():
            if free((xb + .5) * COL_WIN, c) and n / (COL_WIN * COL_CAP) > bestv[0]:
                bestv = (n / (COL_WIN * COL_CAP), (xb * COL_WIN, float(c)))
    for c, row in Hh.items():
        for yb, n in row.items():
            if 0 < yb < int(H // COL_WIN) and free(c, (yb + .5) * COL_WIN) and n / (COL_WIN * COL_CAPH) > besth[0]:
                besth = (n / (COL_WIN * COL_CAPH), (float(c), yb * COL_WIN))
    res = dict(col_v=round(bestv[0], 3), col_v_at=bestv[1], channel_h=round(besth[0], 3), channel_h_at=besth[1])
    if bestv[1]:
        res["col_v_top"] = whoV[(bestv[1][1], int(bestv[1][0] // COL_WIN))].most_common(5)
    if besth[1]:
        res["channel_h_top"] = whoH[(besth[1][0], int(besth[1][1] // COL_WIN))].most_common(5)
    return res


def _boxes(t, halo=0.0):
    return [(c[0] - halo, c[1] - halo, c[2] + halo, c[3] + halo) for c in core_rects(t)]


def col_items(P, tn, t, face, strip):
    """vertical-running per-bit chains of the face bus side and N/S ft bundles with stations in the strip"""
    pins = _pins(P, tn)
    at = pins_by_bus(P, tn)
    buses = {b["name"]: b for b in t.get("buses", [])}
    items = []
    for i, e in enumerate(t.get("internal_stations", []) or []):
        b = buses.get(str(e.get("conn", ""))[4:])
        if b is None or b.get("face") != face or e.get("bit_route") != "per_bit" or not e.get("leaf_um"):
            continue
        if e.get("bit_sites_um") or e.get("face_bit_sites_um"):
            continue
        try:
            st, nb = chain_starts(P, tn, t, e, b, pins)
        except SystemExit:
            continue
        lx, ly = e["leaf_um"]
        ys = [y for _, y in st.values()]
        ylo, yhi = min(min(ys), ly), max(max(ys), ly)
        if yhi - ylo < COL_MIN_DY:
            continue
        xs = [x for x, _ in st.values()]
        # any strip column is a legal channel (kit chain_macro_hits + hop decide); pref = the chain's current legs
        hull = strip
        legs = [p for pts in [bit_path(e, b, x, y, k, nb) for k, (x, y) in sorted(st.items())]
                for p, q in zip(pts, pts[1:]) if abs(p[0] - q[0]) < 1e-6 and abs(p[1] - q[1]) > COL_MIN_DY / 2]
        # pref: straddle the leaf (the tail from the band to the leaf runs on ONE row: keep it short); a leaf beyond
        # the strip (in a lane gap) prefers the strip edge facing it
        pref = min(max(lx, strip[0]), strip[1])
        old_x = [p[0] for p in legs]
        # IC.column spreads bit k over (k + .5) / nb of the band: the chain's own bits fill span / nb of it
        span = (max(st) - min(st) + 1) / max(1, nb)
        items.append(dict(kind="is", idx=i, name=f"{e['conn'][4:]}>{'+'.join(_kit().core_list(e)) if e.get('core') else 'leaf'}",
                          bits=len(st), ylo=ylo, yhi=yhi, hull=hull, pref=pref, starts=st, nb=nb, bus=b, span=span,
                          ly=float(ly), lx=float(lx), old_lo=min(old_x) if old_x else None, old_hi=max(old_x) if old_x else None))
    for j, s in enumerate(t.get("ft_slots", []) or []):
        if {s.get("in_face"), s.get("out_face")} != {"N", "S"} or not s.get("bit_sites_um"):
            continue
        cw, ch = s.get("bit_site_cell_um") or CELL
        cx = [float(np.mean([p[0] for p in stn])) for stn in s["bit_sites_um"]]
        if not any(strip[0] <= x <= strip[1] for x in cx):
            continue
        items.append(dict(kind="ft", idx=j, name=f"ft:{s['name']}", bits=len(s["bit_sites_um"][0]), ylo=0.0,
                          yhi=float(t["outline_um"][1]), hull=strip, pref=float(np.mean(cx)), slot=s))
    return items


def _ft_respace_y(s, a, b, lo, hi, strip):
    """station y targets for the in-strip stations of slot s re-spaced at equal arclength (KIT-CHAN-1 L*e/(n+1)) on the
    path anchor -> (band centre, anchor y) -> (band centre, next anchor y) -> next anchor; anchors are the in / out pin
    centroids and the stations kept outside the strip.  Same station count (no latency change)."""
    cw, ch = CELL
    xc = (lo + hi) / 2
    cen = [np.asarray(st, float).mean(axis=0) + np.array([cw / 2, ch / 2]) for st in s["bit_sites_um"]]
    ins = [strip is None or strip[0] <= c[0] <= strip[1] for c in cen]
    pts = [a.mean(axis=0)] + cen + [b.mean(axis=0)]
    flags = [False] + ins + [False]
    ys = {}
    i = 0
    while i < len(pts):
        if not flags[i]:
            i += 1
            continue
        j = i
        while flags[j]:
            j += 1
        A, B, k = pts[i - 1], pts[j], j - i
        seg = [(A[0], A[1]), (xc, A[1]), (xc, B[1]), (B[0], B[1])]
        L = [abs(q[0] - p[0]) + abs(q[1] - p[1]) for p, q in zip(seg, seg[1:])]
        tot = sum(L)
        ylo, yhi = sorted((A[1], B[1]))
        for e in range(1, k + 1):
            d = tot * e / (k + 1)
            if d <= L[0]:
                y = A[1]
            elif d <= L[0] + L[1]:
                y = A[1] + (d - L[0]) * (1 if B[1] >= A[1] else -1)
            else:
                y = B[1]
            ys[i + e - 2] = float(min(max(y, ylo + 20.0), yhi - 20.0))
        i = j
    return ys


def _ft_band_sites(t, s, at, lo, hi, reserved, macro_boxes, strip=None, respace=False):
    """re-site every station of slot s inside the band [lo, hi] at its station y (respace: at equal arclength along the
    band path, _ft_respace_y): same count, same order of bits by pin x; -> (regs, bit_sites, worst hop) or None"""
    W, H = t["outline_um"]
    cw, ch = CELL
    a, b = at.get(s["name"] + "_i", {}), at.get(s["name"] + "_o", {})
    nbit = len(s["bit_sites_um"][0])
    if any(k not in a or k not in b for k in range(nbit)):
        return None
    order = sorted(range(nbit), key=lambda k: (a[k][0], k))
    new, kept = [], set()
    ry = _ft_respace_y(s, np.array([a[k][:2] for k in range(nbit)], float), np.array([b[k][:2] for k in range(nbit)], float),
                       lo, hi, strip) if respace else {}
    for stn in s["bit_sites_um"]:
        if strip is not None and not (strip[0] <= float(np.mean([p[0] for p in stn])) + cw / 2 <= strip[1]):
            kept.add(len(new))
            new.append(np.asarray(stn, float) + np.array([cw / 2, ch / 2]))     # a station outside the strip stays
            continue
        yc = ry.get(len(new), float(np.mean([p[1] for p in stn])) + ch / 2)
        rows = int(math.ceil(nbit / max(1, int((hi - lo) / 2.16)))) + 2
        half = rows * 0.27 / 2 + 1.0
        for grow in (1.0, 1.5, 2.5, 4.0):
            alloc = RowAllocator((lo, max(4.32, yc - half * grow), hi, min(H - 4.32, yc + half * grow)), blocked=macro_boxes,
                                 cell_size=CELL, column_pitch=2.16, row_pitch=.27, origin=(4.32, 4.32))
            alloc.used |= set()
            for r in reserved:
                alloc.reserve_rectangle(r)
            try:
                sites, _ = alloc.allocate(((lo + hi) / 2, yc), nbit, max_radius_um=max(hi - lo, half * grow * 2) + 20)
            except (ValueError, RuntimeError):
                sites = None
            if sites is not None and len(sites) == nbit:
                break
            sites = None
        if sites is None:
            return None
        sites = np.asarray(sites, float)
        srt = sites[np.lexsort((sites[:, 1], sites[:, 0]))]          # x-major: bit order by pin x -> site columns
        st = np.zeros_like(srt)
        for r, k in enumerate(order):
            st[k] = srt[r]
        new.append(st)
        for x, y in st:
            reserved.append((x - cw / 2, y - ch / 2, x + cw / 2, y + ch / 2))
    ain = np.array([a[k][:2] for k in range(nbit)], float)
    bout = np.array([b[k][:2] for k in range(nbit)], float)
    band_y = [float(st[:, 1].mean()) for j, st in enumerate(new) if j not in kept]
    if band_y and any(rect_hit((lo, min(band_y) - 12, hi, max(band_y) + 12), m) for m in macro_boxes):
        return None                 # station-to-station legs in the band never cross a macro
    chain = [ain, *new, bout]
    worst = max(float(np.abs(q - p).sum(axis=1).max()) for p, q in zip(chain, chain[1:]))
    reps = [st[np.argmin(np.abs(st - st.mean(axis=0)).sum(axis=1))] for st in new]
    regs = [list(s["regs_um"][0])] + [list(s["regs_um"][j + 1]) if j in kept else r.round(4).tolist() for j, r in enumerate(reps)]
    return regs, [(st - np.array([cw / 2, ch / 2])).round(6).tolist() for st in new], worst


COL_FT_HALO = 4.32    # ft station blocks keep the full placement halo off every core (review su_l A B2)


def _ft_blocked(t, sl, at, sites, cell=None):
    """number of (bit, leg) of slot sl (sites = bit_sites_um, cell origins) whose BOTH L routes cross a hard core:
    pin -> station 0 -> .. -> pin.  A band move never raises it (review su_l A B2 / B B2)"""
    cw, ch = cell or sl.get("bit_site_cell_um") or CELL
    nb_ = len(sites[0])
    a = np.array([at[sl["name"] + "_i"][k][:2] for k in range(nb_)], float)
    b = np.array([at[sl["name"] + "_o"][k][:2] for k in range(nb_)], float)
    chain = [a] + [np.asarray(st, float) + np.array([cw / 2, ch / 2]) for st in sites] + [b]
    boxes = core_rects(t)

    def hseg(y, xa, xb):
        x0, x1 = np.minimum(xa, xb), np.maximum(xa, xb)
        m = np.zeros(len(y), bool)
        for c in boxes:
            m |= (c[1] < y) & (y < c[3]) & (x0 < c[2]) & (c[0] < x1)
        return m

    def vseg(x, ya, yb):
        y0, y1 = np.minimum(ya, yb), np.maximum(ya, yb)
        m = np.zeros(len(x), bool)
        for c in boxes:
            m |= (c[0] < x) & (x < c[2]) & (y0 < c[3]) & (c[1] < y1)
        return m
    n = 0
    for p, q in zip(chain, chain[1:]):
        r1 = hseg(p[:, 1], p[:, 0], q[:, 0]) | vseg(q[:, 0], p[:, 1], q[:, 1])      # H then V
        r2 = vseg(p[:, 0], p[:, 1], q[:, 1]) | hseg(q[:, 1], p[:, 0], q[:, 0])      # V then H
        n += int((r1 & r2).sum())
    return n


FT_BLK_SPLIT = 10.0   # um: a station's bit sites split into separate blocks at an x gap wider than this


def _ftblks(name, st):
    """station blocks of one ft station: one block per x cluster of its bit sites (review su_l r2 A: rsn split into two
    halves 440 um apart was one 0..470 box: false tail rejects and missed crossings)"""
    a_ = np.asarray(st, float)
    a_ = a_[np.argsort(a_[:, 0])]
    cut = np.where(np.diff(a_[:, 0]) > FT_BLK_SPLIT)[0] + 1
    out = []
    for g in np.split(a_, cut):
        out.append(dict(kind="ftblk", name=name, lo=float(g[:, 0].min()), hi=float(g[:, 0].max()) + CELL[0],
                        blo=float(g[:, 1].min()), bhi=float(g[:, 1].max()) + CELL[1], ylo=-1.0, yhi=-1.0))
    return out


def _tail(p):
    """(x0, x1, y) of the H tail a column chain runs on its leaf row: from the far side of its band (or kept legs) to the leaf"""
    return min(p["lx"], p["lo"]), max(p["lx"], p["hi"]), p["ly"]


COL_ORDERS = ("ft", "wide")   # packing orders cmd_colfix tries per type: ft bundles first / widest item first


def col_fix(P, tn, t, log, faces=("E", "W"), order="ft", abut=True):
    """assign the strip bands; returns the number of changed entries (t edited in place).  order: "ft" packs the ft
    bundles first, "wide" the widest item first (a wide chain whose leaf sits at the stack edge keeps that edge)"""
    KI = _kit()
    at = pins_by_bus(P, tn)
    macro = _boxes(t, 2.0)
    changed = 0
    for face in faces:
        strip = col_strip(t, face)
        if strip is None:
            continue
        if abut:
            col_reshape(t, face, strip, log)
            col_abut(t, face, strip, log)        # the closed strips are verified on the final routes (cmd_colfix)
        macro = _boxes(t, 2.0)
        macro_ft = _boxes(t, COL_FT_HALO)
        items = col_items(P, tn, t, face, strip)
        if not items:
            continue
        reserved0 = []
        for s_ in t.get("ft_slots", []) or []:
            cw_, ch_ = s_.get("bit_site_cell_um") or CELL
            for st in s_.get("bit_sites_um") or []:
                for x, y in st:
                    reserved0.append((x, y, x + cw_, y + ch_))
        for k, v in (t.get("relay_sites") or {}).items():
            reserved0.append((v[0] - 0.7, v[1] - 0.135, v[0] + 0.7, v[1] + 0.135))
        best = None
        blk0 = []
        band_ft = {it["slot"]["name"] for it in items if it["kind"] == "ft"}
        for s_ in t.get("ft_slots", []) or []:
            if s_["name"] in band_ft:
                continue
            for st in s_.get("bit_sites_um") or []:
                blk0 += _ftblks("ft:" + s_["name"], st)
        def keep_obst(it):
            """obstacles of an item that keeps its route: its current vertical legs / bundle x range + station blocks"""
            out = []
            if it["kind"] == "is" and it.get("old_lo") is not None:
                out.append(dict(it, kind="obst", lo=it["old_lo"] - 0.5, hi=it["old_hi"] + 0.5, hop=None, w=0, ftr=None))
            if it["kind"] == "ft":
                xs = [p[0] for st in it["slot"]["bit_sites_um"] for p in st if strip[0] <= p[0] <= strip[1]]
                if xs:
                    out.append(dict(it, kind="obst", lo=min(xs), hi=max(xs) + CELL[0], hop=None, w=0, ftr=None))
                for st in it["slot"]["bit_sites_um"]:
                    out += _ftblks(it["name"], st)
            return out
        ft_base = {}
        for it in items:
            if it["kind"] == "ft":
                ft_base[it["name"]] = _ft_blocked(t, it["slot"], at, it["slot"]["bit_sites_um"])
        # (review su_l A B3 / B B1) an item that cannot fit keeps its route: it is pinned as an obstacle BEFORE packing
        # and the packing is redone, until the unfit set is stable
        pinned = []
        for _round in range(6):
            best = None
            pin0 = [o for it in items if it["name"] in pinned for o in keep_obst(it)]
            for dpb in COL_DPB:
                whyu = {}
                placed, unfit = list(blk0) + list(pin0), []
                resv = list(reserved0)
                # most constrained first: narrowest hull per bit (the start_core chains are pinned between their landing
                # macro and the stack), then the widest bundles
                okey = (lambda x: (x["kind"] != "ft", -x["bits"], x["name"])) if order == "ft" else (lambda x: (-x["bits"], x["kind"] != "ft", x["name"]))
                for it in sorted([x for x in items if x["name"] not in pinned], key=okey):
                    w = max(1.08, it["bits"] * (min(dpb, CH_FLOOR_PER_BIT) if it["kind"] == "ft" else dpb / max(0.05, it.get("span", 1.0))))
                    cands = []
                    x = it["hull"][0]
                    while x + w <= it["hull"][1] + 1e-9:
                        cands.append(x)
                        x += COL_STEP
                    cands.sort(key=lambda v: abs(v + w / 2 - it["pref"]))
                    ok = None
                    ft_tries = 0
                    why = Counter()
                    for lo in cands:
                        hi = lo + w
                        if any(p["ylo"] < it["yhi"] and it["ylo"] < p["yhi"] and lo < p["hi"] + COL_GAP and p["lo"] < hi + COL_GAP
                               for p in placed):
                            why["band overlap"] += 1
                            continue
                        if it["kind"] == "is":
                            tx0, tx1 = min(it["lx"], lo), max(it["lx"], hi)      # the whole tail: far band side -> leaf
                            if any(p["kind"] == "ftblk" and p["blo"] - 1.0 < it["ly"] < p["bhi"] + 1.0 and
                                   tx0 < p["hi"] and p["lo"] < tx1 for p in placed):
                                why["tail through ft block"] += 1
                                continue
                            if any(p["kind"] == "ftblk" and p["blo"] - 1.0 < it["yhi"] and it["ylo"] < p["bhi"] + 1.0 and
                                   lo < p["hi"] + COL_GAP and p["lo"] < hi + COL_GAP for p in placed):
                                why["band over ft station cells"] += 1
                                continue
                            e = t["internal_stations"][it["idx"]]
                            trial = dict(e, leg_order="channel", channel_um=[round(lo, 3), round(hi, 3)])
                            if KI.chain_macro_hits(t, trial, it["bus"], it["starts"], nbits=it["nb"]):
                                why["macro hit"] += 1
                                continue
                            n = len(e["regs_um"])
                            lx, ly = e["leaf_um"]
                            hop = max(IC.worst_hop(px, py, lx, ly, it["bus"]["face"], "in", lo, hi, k, it["nb"], n)
                                      for k, (px, py) in it["starts"].items())
                            if hop > KIT_HOP - 3.0:
                                why[f"hop>{KIT_HOP - 3.0:g}"] += 1
                                continue
                            ok = (lo, hi, hop)
                        else:
                            sl = it["slot"]
                            ys = [float(np.mean([p[1] for p in st])) for st in sl["bit_sites_um"] if
                                  strip[0] <= float(np.mean([p[0] for p in st])) <= strip[1]]
                            if not ys:
                                break
                            ft_tries += 1
                            if ft_tries > 400:
                                break
                            nb_ = len(sl["bit_sites_um"][0])
                            own = {(round(x, 4), round(y, 4)) for st in sl["bit_sites_um"] for x, y in st}
                            res = [r for r in resv if (round(r[0], 4), round(r[1], 4)) not in own]
                            base_hop = base_worst_hop(sl, np.array([at[sl["name"] + "_i"][k][:2] for k in range(nb_)], float),
                                                      np.array([at[sl["name"] + "_o"][k][:2] for k in range(nb_)], float))
                            tails = [_tail(p) for p in placed if p["kind"] in ("is", "obst") and "ly" in p]
                            # (review su_l r2 A) chains not placed yet: their leaf row across the whole strip (any band)
                            done = {p["name"] for p in placed if p["kind"] in ("is", "obst")}
                            tails += [(min(x["lx"], strip[0]), max(x["lx"], strip[1]), x["ly"]) for x in items
                                      if x["kind"] == "is" and x["name"] not in done]

                            def ft_ok(r):
                                if r is None or r[2] > max(base_hop, COL_FT_HOP) + 1e-6:
                                    return False
                                for st in r[1]:
                                    a_ = np.asarray(st, float)
                                    bx = (a_[:, 0].min(), a_[:, 1].min() - 1.0, a_[:, 0].max() + CELL[0], a_[:, 1].max() + CELL[1] + 1.0)
                                    if any(bx[1] < ty < bx[3] and tx0 < bx[2] and bx[0] < tx1 for tx0, tx1, ty in tails):
                                        return False          # a placed / kept chain's leaf tail runs through this block
                                return _ft_blocked(t, sl, at, r[1], CELL) <= ft_base[it["name"]]
                            r = _ft_band_sites(t, sl, at, lo, hi, list(res), macro_ft, strip)
                            if not ft_ok(r):
                                r = _ft_band_sites(t, sl, at, lo, hi, list(res), macro_ft, strip, respace=True)
                            if not ft_ok(r):
                                why["ft seat/hop/tail/blockage"] += 1
                                continue          # the next band (by distance from the bundle's current x) is tried
                            resv = res + [(x, y, x + CELL[0], y + CELL[1]) for st in r[1] for x, y in st]
                            ok = (lo, hi, None, r, base_hop)
                            for st in r[1]:
                                placed += _ftblks(it["name"], st)
                        break
                    if ok is None:
                        unfit.append(it["name"])
                        whyu[it["name"]] = dict(why, width_um=round(w, 2), cands=len(cands))
                        placed += keep_obst(it)          # this round still packs around it; the next round pins it first
                        continue
                    placed.append(dict(it, lo=ok[0], hi=ok[1], hop=ok[2], w=w, ftr=ok[3] if len(ok) > 3 else None,
                                       base_hop=ok[4] if len(ok) > 4 else None))
                score = (len(unfit), -dpb)
                if best is None or score < best[0]:
                    best = (score, dpb, placed, unfit, whyu)
                if not unfit:
                    break
            new_unfit = [u for u in best[3] if u not in pinned]
            if not new_unfit:
                break
            pinned += new_unfit
            log.append(dict(rule="COLUMN", face=face, result="PINNED", why="unfit items keep their routes; packing redone", items=new_unfit,
                            reasons={u: best[4].get(u) for u in new_unfit}))
        _, dpb, placed, unfit, _w = best
        unfit = pinned + unfit
        log.append(dict(rule="COLUMN", face=face, strip=[round(v, 2) for v in strip], um_per_bit=dpb,
                        bands=[(p["name"], p["bits"], round(p["lo"], 2), round(p["hi"], 2)) for p in placed if p["kind"] in ("is", "ft")],
                        kept_obstacles=[(p["name"], round(p["lo"], 2), round(p["hi"], 2)) for p in placed if p["kind"] == "obst"],
                        unfit=unfit))
        for p in placed:
            if p["kind"] != "ft":
                continue
            s_ = p["slot"]
            regs, sites, worst = p["ftr"]
            s_["regs_um"], s_["bit_sites_um"], s_["bit_site_cell_um"] = regs, sites, list(CELL)
            changed += 1
            log.append(dict(rule="COLUMN", slot=s_["name"], result="BAND", band=[round(p["lo"], 2), round(p["hi"], 2)],
                            worst_hop_um=round(worst, 1), base_worst_hop_um=round(p["base_hop"], 1)))
        relay = t.get("relay_sites") or {}
        for p in placed:
            if p["kind"] != "is":
                continue
            e = t["internal_stations"][p["idx"]]
            bus = p["bus"]
            cur = IC.entry_channel(e) if e.get("leg_order") == "channel" else None
            if cur is not None and abs(cur[0] - p["lo"]) < 0.01 and abs(cur[1] - p["hi"]) < 0.01:
                continue
            lo, hi = round(p["lo"], 3), round(p["hi"], 3)
            lx, ly = e["leaf_um"]
            n = len(e["regs_um"])
            acc = np.zeros((n, 2))
            d_io = "in" if bus.get("dir") == "in" else "out"
            for k, (px, py) in p["starts"].items():
                acc += np.asarray(IC.sites(px, py, lx, ly, bus["face"], d_io, lo, hi, k, p["nb"], n))
            regs = (acc / max(1, len(p["starts"]))).round(4).tolist()
            e["leg_order"], e["channel_um"], e["regs_um"] = "channel", [lo, hi], regs
            # FIRM relay sites of this chain's stations sit on its old route: the kit re-seats them on the channel
            gi = [x for x in t["internal_stations"] if x.get("conn") == e["conn"] and x.get("core")].index(e) if e.get("core") else None
            drop = []
            if gi is not None:
                import gen_rtl
                tag = f"u_ist_{gen_rtl.sv_id(bus['name'])}__" + "_".join(gen_rtl.sv_id(c) for c in KI.core_list(e)) + f"_{gi}_"
                drop = [k for k in relay if k.startswith(tag)]
                for k in drop:
                    relay.pop(k)
            changed += 1
            log.append(dict(rule="COLUMN", chain=p["name"], bits=p["bits"], result="CHANNEL", channel_um=[lo, hi],
                            worst_hop_um=round(p["hop"], 1), relay_sites_dropped=len(drop)))
    return changed


COL_GAP_DPB = 0.05         # um per bit of an H run spread across an inter-core gap


def col_gap_spread(P, tn, t, log):
    """the per-bit chains whose leaf sits in the street between two vertically stacked hard cores all run their H leg
    on the one leaf y (77f2 slw_su_l1 y 1058.4: 950 bits in one 10-um window, channel_h peak 2.09). Each chain gets
    its own y band across the gap (bits x COL_GAP_DPB, the widest nearest the core the chain feeds), the leaf y moves
    to the band centre; leaf x, stations count, pins unchanged. A chain whose worst hop would exceed the kit limit keeps
    its leaf."""
    pins = _pins(P, tn)
    buses = {b["name"]: b for b in t.get("buses", [])}
    cores = sorted(core_rects(t), key=lambda c: c[1])
    hc = {h["inst"]: h for h in t.get("hard_cores", []) or []}
    gaps = []
    for a in cores:
        for b in cores:
            if b[1] > a[3] and b[1] - a[3] <= 130.0 and min(a[2], b[2]) - max(a[0], b[0]) > 100.0:
                gaps.append((max(a[0], b[0]), a[3], min(a[2], b[2]), b[1]))
    n = 0
    for g in gaps:
        mem = []
        for i, e in enumerate(t.get("internal_stations", []) or []):
            if e.get("bit_route") != "per_bit" or not e.get("leaf_um"):
                continue
            lx, ly = e["leaf_um"]
            # leaf in the gap's y span, in front of it (the free column) or inside it, never inside a core
            if not (g[1] < ly < g[3]) or any(c[0] < lx < c[2] and c[1] < ly < c[3] for c in cores):
                continue
            b = buses.get(str(e.get("conn", ""))[4:])
            if b is None:
                continue
            mem.append((i, e, b))
        tot = sum(int(e.get("bits", 1)) + 1 for _, e, _ in mem)
        if len(mem) < 2 or tot < 64:
            continue
        lo, hi = g[1] + COL_EDGE / 2, g[3] - COL_EDGE / 2
        dpb = min(COL_GAP_DPB * 2, (hi - lo) / tot)
        top, bot = hi, lo
        # chains feeding the core above the gap fill from the top, the others from the bottom
        for i, e, b in sorted(mem, key=lambda m: -int(m[1].get("bits", 1))):
            cl = _kit().core_list(e) if e.get("core") else []
            above = any(c in hc and abs(hc[c]["origin_um"][1] - g[3]) < 1.0 for c in cl)
            w = (int(e.get("bits", 1)) + 1) * dpb
            if above:
                ny, top = top - w / 2, top - w
            else:
                ny, bot = bot + w / 2, bot + w
            lx, ly = e["leaf_um"]
            try:
                st, nb = chain_starts(P, tn, t, e, b, pins)
            except SystemExit:
                continue
            nr = len(e.get("regs_um") or [])
            ch = IC.entry_channel(e) if e.get("leg_order") == "channel" else None

            def hop(yy):
                if ch is not None:
                    return max(IC.worst_hop(px, py, lx, yy, b["face"], "in", ch[0], ch[1], k, nb, nr) for k, (px, py) in st.items())
                return max(IC.length(bit_path(dict(e, leaf_um=[lx, yy]), b, px, py, k, nb)) / (nr + 1) for k, (px, py) in st.items())
            # (review su_l r2 B adv 1) the leaf move also lengthens the leg from the leaf back to the core pins, which the
            # kit hop model does not see: guard the worst hop plus the leaf displacement
            h0, h1 = hop(ly), hop(ny) + abs(ny - ly)
            if h1 > KIT_HOP - 3.0 and h1 > h0:
                log.append(dict(rule="COL-GAP", chain=i, result="KEPT", why=f"worst hop {h1:.1f}"))
                continue
            e["leaf_um"] = [lx, round(ny, 4)]
            if nr:
                # regs follow the kit's arclength stations of the mean bit route (launch side first)
                acc = np.zeros((nr, 2))
                d_io = "in" if b.get("dir") == "in" else "out"
                for k, (px, py) in st.items():
                    if ch is not None:
                        acc += np.asarray(IC.sites(px, py, lx, ny, b["face"], d_io, ch[0], ch[1], k, nb, nr))
                    else:
                        pts = bit_path(e, b, px, py, k, nb)
                        L = IC.length(pts)
                        q = [IC.point_at(pts, L * (j + 1) / (nr + 1)) for j in range(nr)]
                        acc += np.array(q if d_io == "in" else q[::-1])
                e["regs_um"] = (acc / len(st)).round(4).tolist()
            n += 1
            log.append(dict(rule="COL-GAP", chain=i, conn=e["conn"], bits=e.get("bits"), gap=[round(g[1], 2), round(g[3], 2)],
                            leaf_y=[ly, round(ny, 4)], worst_hop_um=[round(h0, 1), round(h1, 1)]))
    return n


def core_tap_nudge(t, log):
    """a core clock tap (the type's clock entry for that core) must sit outside every macro outline (geom
    clock_on_macro): a tap inside a core box by < 1 um (snap residue of the core clk pin on the core edge) moves to the
    nearest edge, 0.108 um (half an M4 track pitch... 0.054 x 2) outside"""
    n = 0
    boxes = core_rects(t)
    for tp in (t.get("clock") or {}).get("taps", []) or []:
        x, y = tp["xy"]
        for (x0, y0, x1, y1) in boxes:
            if x0 < x < x1 and y0 < y < y1:
                d = {"S": y - y0, "N": y1 - y, "W": x - x0, "E": x1 - x}
                f = min(d, key=d.get)
                if d[f] >= 1.0:
                    if tp.get("kind") == "core":
                        log.append(dict(rule="CLOCK-ENTRY", tap=tp["name"], result="KEPT", why=f"core tap {d[f]:.1f} um inside"))
                        break
                    # a glue / added tap planned on top of a macro: nearest point >= 4.32 um off every core
                    best = None
                    for f2, (qx, qy) in {"S": (x, y0 - 4.32), "N": (x, y1 + 4.32), "W": (x0 - 4.32, y), "E": (x1 + 4.32, y)}.items():
                        W_, H_ = t["outline_um"]
                        if not (4.32 <= qx <= W_ - 4.32 and 4.32 <= qy <= H_ - 4.32):
                            continue
                        if any(c[0] - 4.32 < qx < c[2] + 4.32 and c[1] - 4.32 < qy < c[3] + 4.32 for c in boxes):
                            continue
                        dd = abs(qx - x) + abs(qy - y)
                        if best is None or dd < best[0]:
                            best = (dd, qx, qy)
                    if best is None:
                        log.append(dict(rule="CLOCK-ENTRY", tap=tp["name"], result="KEPT", why="no free point beside the core"))
                        break
                    log.append(dict(rule="CLOCK-ENTRY", tap=tp["name"], old=[x, y], new=[round(best[1], 6), round(best[2], 6)],
                                    inside_um=round(d[f], 4), moved_um=round(best[0], 2)))
                    tp["xy"] = [round(best[1], 6), round(best[2], 6)]
                    n += 1
                    break
                nx, ny = {"S": (x, y0 - 0.108), "N": (x, y1 + 0.108), "W": (x0 - 0.108, y), "E": (x1 + 0.108, y)}[f]
                log.append(dict(rule="CLOCK-ENTRY", tap=tp["name"], old=[x, y], new=[round(nx, 6), round(ny, 6)], inside_um=round(d[f], 4)))
                tp["xy"] = [round(nx, 6), round(ny, 6)]
                n += 1
                break
    return n


def cmd_colcheck(a):
    raw, P = load(a.plan)
    pat = re.compile(a.types or ".")
    rep = {}
    for tn in sorted(P.types):
        if not pat.search(tn):
            continue
        t = P.types[tn]
        m = col_metric(t, col_polys(P, tn, t))
        rep[tn] = m
        print(f"{tn}: col_v {m['col_v']} @{m['col_v_at']} {m.get('col_v_top')} | channel_h {m['channel_h']} @{m['channel_h_at']} {m.get('channel_h_top')}")
    if a.out:
        Path(a.out).write_text(json.dumps(rep, indent=1, default=list) + "\n")
    return 0


def cmd_colfix(a):
    raw, P = load(a.plan)
    ops, ledger = [], {}
    for tn in a.types.split(","):
        t = P.types[tn]
        keys = ("internal_stations", "ft_slots", "relay_sites", "clock", "hard_cores", "relay_rank_sites")
        before = copy.deepcopy({k: t.get(k) for k in keys})
        m0 = col_metric(t, col_polys(P, tn, t))
        g0 = set(_kit().core_chain_geometry_errors(P, tn))

        def restore():
            for k in keys:
                if before.get(k) is None:
                    t.pop(k, None)
                else:
                    t[k] = copy.deepcopy(before[k])

        # acceptance (Opus review B6): a packing order is kept only with no new kit core-chain geometry error and no
        # proxy metric worse than before; of the accepted orders the lowest max(col_v, channel_h) wins
        best, log = None, []
        for order, abut in [(o, ab) for ab in (True, False) for o in COL_ORDERS]:
            restore()
            lg = []
            col_gap_spread(P, tn, t, lg)
            col_fix(P, tn, t, lg, order=order, abut=abut)
            core_tap_nudge(t, lg)
            order = f"{order}{'' if abut else '/no-abut'}"
            mv = [r for r in lg if r.get("rule") in ("COL-ABUT", "COL-RESHAPE") and r.get("result") == "MOVED"]
            if mv:
                legs = col_legs(P, tn, t)
                thru = {r["core"]: Counter(n for n, sc, x, ylo, yhi in legs if sc != r["core"] and r["closed"][0] < x <= r["closed"][2]
                                           and ylo < r["closed"][3] and r["closed"][1] < yhi) for r in mv}
                thru = {k: v for k, v in thru.items() if v}
                if thru:
                    log.append(dict(rule="COLUMN", order=order, result="REJECTED", why="bit legs run in the strip a core move closes",
                                    legs={k: v.most_common(4) for k, v in thru.items()}))
                    continue
            g1 = set(_kit().core_chain_geometry_errors(P, tn))
            m1 = col_metric(t, col_polys(P, tn, t))
            worse = [k for k in ("col_v", "channel_h") if m1[k] > m0[k] + 0.02]
            if g1 - g0:
                log.append(dict(rule="COLUMN", order=order, result="REJECTED", why="new kit core-chain geometry errors", errors=sorted(g1 - g0)[:6]))
                continue
            if worse:
                log.append(dict(rule="COLUMN", order=order, result="REJECTED", why=f"proxy worse on {worse}: {[(m0[k], m1[k]) for k in worse]}"))
                continue
            sc = max(m1["col_v"], m1["channel_h"])
            log.append(dict(rule="COLUMN", order=order, result="ACCEPTABLE", score=sc))
            if best is None or sc < best[0] - 1e-9:
                best = (sc, order, copy.deepcopy({k: t.get(k) for k in keys}), lg)
        if best is None:
            restore()
            log.append(dict(rule="COLUMN", result="REVERTED", why="no packing order accepted"))
        else:
            for k in keys:
                if best[2].get(k) is None:
                    t.pop(k, None)
                else:
                    t[k] = best[2][k]
            log = [dict(rule="COLUMN", result="KEPT", order=best[1])] + log + best[3]
        m1 = col_metric(t, col_polys(P, tn, t))
        o = entry_ops(tn, before, t)
        for k in ("hard_cores",):
            for i, (a_, b_) in enumerate(zip(before.get(k) or [], t.get(k) or [])):
                if a_ != b_:
                    o.append(dict(op="replace", path=f"/partition_types/{tn}/{k}/{i}", old=a_, value=b_))
        if before.get("relay_rank_sites") != t.get("relay_rank_sites"):
            o.append(dict(op="replace", path=f"/partition_types/{tn}/relay_rank_sites", old=before["relay_rank_sites"], value=t["relay_rank_sites"]))
        if before.get("relay_sites") != t.get("relay_sites"):
            o.append(dict(op="replace", path=f"/partition_types/{tn}/relay_sites", old=before["relay_sites"], value=t["relay_sites"]))
        if before.get("clock") != t.get("clock"):
            for ck in before["clock"]:
                if before["clock"][ck] != t["clock"].get(ck):
                    o.append(dict(op="replace", path=f"/partition_types/{tn}/clock/{ck}", old=before["clock"][ck], value=t["clock"][ck]))
        ops += o
        ledger[tn] = dict(log=log, before=m0, after=m1, ops=len(o))
        print(f"{tn}: {len(o)} ops; model col_v {m0['col_v']} -> {m1['col_v']} channel_h {m0['channel_h']} -> {m1['channel_h']}")
        for r in log:
            print("   ", r)
        print("    after top", m1.get("col_v_top"), m1.get("channel_h_top"))
    for tn in a.types.split(","):
        raw["partition_types"][tn] = P.types[tn]
    Path(a.out_plan).write_text(json.dumps(raw) + "\n")
    Path(a.ops).write_text(json.dumps(dict(schema="plan_ops.v1", tool="tools/die_plan/street_lanes.py colfix", base=a.plan,
                                           base_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(), ops=ops)) + "\n")
    if a.ledger:
        Path(a.ledger).write_text(json.dumps(ledger, indent=1, default=list) + "\n")
    return 0


def _plan_points(t, skip_inst):
    """(name, x, y) of the type's planned point geometry outside the hard-core records (taps, resets, sites, regs)"""
    pts = []
    ck = t.get("clock") or {}
    for tp in ck.get("taps", []) or []:
        if not str(tp.get("name", "")).startswith(skip_inst + "."):
            pts.append(("tap:" + tp["name"], *tp["xy"]))
    for r in (t.get("reset") or {}).get("consumer_sites_um", []) or []:
        pts.append(("rst:" + str(r[0]), r[1], r[2]))
    for r in ck.get("landing_local_resets", []) or []:
        pts.append(("lres:" + r["name"], *r["xy_um"]))
    for k, r in ((ck.get("reset_tree_anchor") or {}).get("relays") or {}).items():
        pts.append(("rrl:" + k, *r["xy"]))
    for k, v in (t.get("relay_sites") or {}).items():
        pts.append(("relay:" + k, *v))
    for s in t.get("ft_slots", []) or []:
        for st in s.get("bit_sites_um") or []:
            for x, y in st:
                pts.append(("ft:" + s["name"], x, y))
    for e in t.get("internal_stations", []) or []:
        if e.get("start_core") == skip_inst:
            continue
        for x, y in e.get("regs_um") or []:
            pts.append(("reg:" + e["conn"], x, y))
    return pts


def col_legs(P, tn, t):
    """[(item name, start_core or None, x, ylo, yhi)] every planned vertical bit leg (per-bit chains + ft bundles)"""
    out = []
    ist = t.get("internal_stations", []) or []
    for name, lines in col_polys(P, tn, t):
        sc = ist[int(name.split(":")[1])].get("start_core") if name.startswith("is:") else None
        for pts in lines:
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                if abs(x1 - x0) < 1e-6 and abs(y1 - y0) > 1e-6:
                    out.append((name, sc, x0, min(y0, y1), max(y0, y1)))
    return out


COL_RESHAPE_W = 25.92     # um: a landing ring child standing in the column is re-shaped to this width (same area), face-anchored
LAT_G = 0.432


def _ceil_lat(v):
    return round(math.ceil(round(v / LAT_G, 6)) * LAT_G, 3)


def col_reshape(t, face, strip, log, width=COL_RESHAPE_W):
    """C-STREET-COL lever 'move or split the small cores out of the column' for landing ring children (clock
    landing_contract band with hard_core): the child is re-shaped to a tall thin form of the same area (>= its face-pin
    minimum span), anchored on the face edge (COL_EDGE off the outline), its y centre kept (slid clear of other cores).
    The band records the plan-driven shape (band['shape']) that the ring-child generator honours; band rect, clock tap,
    chain starts (start_um / from_um) and rank lines move with the centred q-pin column.  The new master is UNSIGNED
    until its own kit signs off.  Refused when the new footprint meets another core or planned point."""
    if face != "E":
        return []
    W, H = t["outline_um"]
    ck = t.get("clock") or {}
    bands = (ck.get("landing_contract") or {}).get("bands") or {}
    by_core = {bd.get("hard_core"): (bn, bd) for bn, bd in bands.items() if isinstance(bd, dict) and bd.get("hard_core")}
    out = []
    for h in t.get("hard_cores", []) or []:
        if h["inst"] not in by_core:
            continue
        x0, y0 = h["origin_um"]
        w0, h0 = h["outline_um"]
        if x0 < strip[0] - 1e-6 or w0 <= width + 1e-6:
            continue
        bn, bd = by_core[h["inst"]]
        Wb = int(((h.get("param_wrap") or {}).get("params") or {}).get("W", 0))
        hmin = _ceil_lat((Wb + 16) * 0.096 + 4.32) if Wb else 0.0
        nh = max(_ceil_lat(w0 * h0 / width), hmin)
        nx = round(math.floor((W - COL_EDGE - width) / LAT_G + 1e-9) * LAT_G, 3)
        cy = y0 + h0 / 2
        others = [o for o in t["hard_cores"] if o is not h]
        best = None
        for d in sorted({0.0} | {round(k * LAT_G * s_, 3) for k in range(1, 800) for s_ in (1, -1)}, key=abs):
            ny = round(math.floor((cy - nh / 2 + d) / LAT_G + 1e-9) * LAT_G, 3)
            if ny < COL_EDGE or ny + nh > H - COL_EDGE:
                continue
            nb = (nx, ny, nx + width, ny + nh)
            if any(rect_hit((nb[0] - 2.16, nb[1] - 2.16, nb[2] + 2.16, nb[3] + 2.16),
                            (o["origin_um"][0], o["origin_um"][1], o["origin_um"][0] + o["outline_um"][0], o["origin_um"][1] + o["outline_um"][1]))
                   for o in others):
                continue
            best = (ny, nb)
            break
        if best is None:
            log.append(dict(rule="COL-RESHAPE", core=h["inst"], result="KEPT", why="no free face-anchored slot"))
            continue
        ny, nb = best
        bad = [p for p in _plan_points(t, h["inst"]) if nb[0] - 0.5 < p[1] < nb[2] + 0.5 and nb[1] - 0.5 < p[2] < nb[3] + 0.5
               and not p[0].startswith(("tap:" + h["inst"], "reg:bus:" + bn))]
        if bad:
            log.append(dict(rule="COL-RESHAPE", core=h["inst"], result="KEPT", why=f"{len(bad)} planned points under the new footprint", first=bad[:3]))
            continue
        # the q / clk column is centred on the face span: everything on it moves by (dx, dy of the centres)
        dx, dy = nx - x0, (ny + nh / 2) - cy
        h["origin_um"], h["outline_um"] = [nx, ny], [round(width, 3), nh]
        h["note"] = (h.get("note") or "") + f" | C-STREET-COL col_reshape 11-29: {w0:g}x{h0:g} -> {width:g}x{nh:g} um face-anchored (same area); new master UNSIGNED until its kit signs off"
        bd["rect_um"] = [nx, ny, round(nx + width, 3), round(ny + nh, 3)]
        bd["shape"] = dict(outline_um=[round(width, 3), nh], anchor=face, source="street_lanes col_reshape")
        for tp in ck.get("taps", []) or []:
            if tp.get("name") == h["inst"] + ".clk":
                tp["xy"] = [round(tp["xy"][0] + dx, 6), round(tp["xy"][1] + dy, 6)]
        nst = 0
        for e in t.get("internal_stations", []) or []:
            if e.get("start_core") == h["inst"]:
                e["start_um"] = [[round(p[0] + dx, 6), round(p[1] + dy, 6)] for p in e["start_um"]]
                if e.get("from_um"):
                    e["from_um"] = [round(e["from_um"][0] + dx, 6), round(e["from_um"][1] + dy, 6)]
                nst += 1
        nrk = 0
        for k, v in (t.get("relay_rank_sites") or {}).items():
            if k.startswith(f"u_lpad_{bn[:-2] if bn.endswith('_i') else bn}.") or k.startswith(f"u_lpad_{bn}."):
                v["line_um"] = [[round(p[0] + dx, 6), round(p[1] + dy, 6)] for p in v["line_um"]]
                nrk += 1
        out.append(h["inst"])
        log.append(dict(rule="COL-RESHAPE", core=h["inst"], result="MOVED", band=bn, old=[x0, y0, w0, h0], new=[nx, ny, width, nh],
                        dx_um=round(dx, 3), dy_um=round(dy, 3), chains=nst, rank_lines=nrk,
                        closed=[round(min(x0, nx) - 0.5, 3), round(min(y0, ny) - 4.32, 3), round(W + 1e-6, 6), round(max(y0 + h0, ny + nh) + 4.32, 3)]))
    return out


def col_abut(t, face, strip, log, legs=()):
    """legs (col_legs) non-empty: refuse a move whose closed strip carries foreign bit legs now; cmd_colfix also checks
    the closed strips against the FINAL routes after packing (review su_l A B1)"""
    """move every small hard core standing in the strip with a 4.32..43.2-um sliver to the face onto the face edge
    (core area edge, COL_EDGE off the outline): its landing band, clock tap, chain starts and rank lines move with it.
    Refused (core stays) if any other planned point would fall inside its new footprint."""
    W, H = t["outline_um"]
    moved = []
    ck = t.get("clock") or {}
    bands = (ck.get("landing_contract") or {}).get("bands") or {}
    for h in t.get("hard_cores", []) or []:
        x0, y0 = h["origin_um"]
        w, hh = h["outline_um"]
        if face != "E" or x0 < strip[0] - 1e-6:
            continue
        gap = W - COL_EDGE - (x0 + w)
        if not (4.32 - 1e-6 <= gap < 43.2):
            continue
        dx = math.floor(gap / 4.32 + 1e-9) * 4.32
        nb = (x0 + dx, y0, x0 + dx + w, y0 + hh)
        hit = [o["inst"] for o in t.get("hard_cores", []) or [] if o is not h and
               rect_hit((nb[0] - 2.16, nb[1] - 2.16, nb[2] + 2.16, nb[3] + 2.16),
                        (o["origin_um"][0], o["origin_um"][1], o["origin_um"][0] + o["outline_um"][0], o["origin_um"][1] + o["outline_um"][1]))]
        if hit:
            log.append(dict(rule="COL-ABUT", core=h["inst"], result="KEPT", why=f"new footprint meets core(s) {hit}"))
            continue
        # (review su_l A B1) the strip the move closes (old core edge .. outline) must carry no other chain's bit legs
        thru = Counter(n for n, sc, x, ylo, yhi in legs if sc != h["inst"] and x0 + w - 0.5 < x <= W + 1e-6
                       and ylo < y0 + hh + 4.32 and y0 - 4.32 < yhi)
        if thru:
            log.append(dict(rule="COL-ABUT", core=h["inst"], result="KEPT", why=f"{sum(thru.values())} bit legs run in the strip the move closes",
                            first=thru.most_common(4)))
            continue
        bad = [p for p in _plan_points(t, h["inst"]) if nb[0] - 0.5 < p[1] < nb[2] + 0.5 and nb[1] - 0.5 < p[2] < nb[3] + 0.5]
        if bad:
            log.append(dict(rule="COL-ABUT", core=h["inst"], result="KEPT", why=f"{len(bad)} planned points under the new footprint",
                            first=bad[:3]))
            continue
        h["origin_um"] = [round(x0 + dx, 6), y0]
        bus = None
        for bn, bd in bands.items():
            if bd.get("hard_core") == h["inst"]:
                r = bd["rect_um"]
                bd["rect_um"] = [round(r[0] + dx, 6), r[1], round(r[2] + dx, 6), r[3]]
                bus = bn[:-2] if bn.endswith("_i") else bn
        for tp in ck.get("taps", []) or []:
            if tp.get("name") == h["inst"] + ".clk":
                tp["xy"] = [round(tp["xy"][0] + dx, 6), tp["xy"][1]]
        nst = 0
        for e in t.get("internal_stations", []) or []:
            if e.get("start_core") == h["inst"]:
                e["start_um"] = [[round(p[0] + dx, 6), p[1]] for p in e["start_um"]]
                if e.get("from_um"):
                    e["from_um"] = [round(e["from_um"][0] + dx, 6), e["from_um"][1]]
                nst += 1
        nrk = 0
        for k, v in (t.get("relay_rank_sites") or {}).items():
            if bus and k.startswith(f"u_lpad_{bus}."):
                v["line_um"] = [[round(p[0] + dx, 6), p[1]] for p in v["line_um"]]
                nrk += 1
        moved.append(h["inst"])
        log.append(dict(rule="COL-ABUT", core=h["inst"], result="MOVED", dx_um=round(dx, 3), old_gap_um=round(gap, 3),
                        landing_bus=bus, chains=nst, rank_lines=nrk,
                        closed=[round(x0 + w - 0.5, 3), round(y0 - 4.32, 3), round(W + 1e-6, 6), round(y0 + hh + 4.32, 3)]))
    return moved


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
                elif x["rule"] == "RANK":
                    print(f"   RANK {x['slot']} station {x['station']} hop {x['hop_dir']} span {x['span_um']} < need {x['need_um']}")
                elif x["rule"] == "LEAFLEG":
                    print(f"   LEAFLEG {x['conn']} {x['bits']}b face {x['face']} {x['leg_order']} shared {x['shared_um']} um")
                elif x["rule"] in ("EDGE", "EDGE-RISK"):
                    print(f"   {x['rule']} bin x{x['bin'][0]:.0f} y{x['bin'][1]:.0f} {x['street']} {x['dir']} {x['util']} (other {x['util_other']}) :: {' '.join(x['chains'])}")
                else:
                    print("  ", x)
    if getattr(a, "landface", False):
        for tn, f in LF.check_plan(raw, a, a.types).items():
            rep.setdefault(tn, []).extend(f)
            print(f"{tn}: " + " ".join(f"{k}={v}" for k, v in sorted(Counter(x["rule"] for x in f).items())))
    if a.out:
        Path(a.out).write_text(json.dumps(dict(schema="opentallas.street_lanes.check.v1", plan=a.plan,
                                               plan_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(),
                                               types=rep), indent=1) + "\n")
    return 0


def entry_ops(tn, before, after):
    """plan_ops.v1 replace ops, one per changed ft_slots / internal_stations entry (whole entry: row_gate apply_ops
    replaces existing keys only, and leg_order / channel_um are new keys on a normal_first chain)"""
    ops = []
    for key in ("internal_stations", "ft_slots", "hard_cores"):
        for i, (o, n) in enumerate(zip(before.get(key) or [], after.get(key) or [])):
            if o != n:
                ops.append(dict(op="replace", path=f"/partition_types/{tn}/{key}/{i}", old=o, value=n))
    ob, nb = before.get("relay_sites") or {}, after.get("relay_sites") or {}
    for k in sorted(nb):
        if ob.get(k) != nb[k]:
            ops.append(dict(op="replace", path=f"/partition_types/{tn}/relay_sites/{k.replace('~', '~0').replace('/', '~1')}",
                            old=ob.get(k), value=nb[k]))
    return ops


def cmd_fix(a):
    raw, P = load(a.plan)
    ops, ledger = [], {}
    risk = set((a.edge_risk or "").split(","))
    moves = defaultdict(list)
    for m in a.move or []:
        tn_, rx, dx = m.split(":", 2)
        moves[tn_].append((rx, float(dx)))
    for tn in a.types.split(","):
        t = P.types[tn]
        before = copy.deepcopy({k: t.get(k) for k in ("internal_stations", "ft_slots", "hard_cores", "relay_sites")})
        pre = findings(P, tn, t)
        log = []
        for m in moves.get(tn, []):
            move_cores(P, tn, t, m[0], m[1], log)
        if not a.no_destack:
            destack(P, tn, t, log)
        if not a.no_ft:
            fix_ft(P, tn, t, log, ("EDGE", "EDGE-RISK") if tn in risk else ("EDGE",))
        if a.band:
            fix_band(P, tn, t, log)
        if a.rank:
            fix_rank(P, tn, t, log)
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
    if a.landface:                                # LANDFACE (landface.py) on the street-fixed types
        die_dir, repo = LF._setup(a)
        for tn in a.types.split(","):
            t, log = raw["partition_types"][tn], []
            lo = LF.fix_type(raw, tn, t, LF._rtl(a.bound_rtl, tn, t), die_dir, repo, log)
            for o in lo:                          # one op per path: the first old (base plan), the last value
                hit = next((p_ for p_ in ops if p_["path"] == o["path"]), None)
                if hit is None:
                    ops.append(o)
                else:
                    hit["value"] = o["value"]
            ledger.setdefault(tn, {})["landface"] = log
            print(f"{tn}: landface {len(lo)} ops", *log, sep="\n    ")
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
    f.add_argument("--rank", action="store_true", help="RANK stations re-seated across their hop")
    f.add_argument("--band", action="store_true", help="LEAFLEG chains get explicit band sites")
    f.add_argument("--move", action="append", help="T:INST_RE:DX shift matching hard cores of T by DX um")
    f.add_argument("--edge-risk", help="types whose EDGE-RISK streets are re-sited too (family members of an EDGE type)")
    for p_ in (c, f):
        p_.add_argument("--landface", action="store_true", help="also the LANDFACE rule (landface.py; needs --bound-rtl)")
        LF.add_args(p_)
    cc = sub.add_parser("colcheck"); cc.add_argument("plan"); cc.add_argument("--types"); cc.add_argument("--out")
    cf = sub.add_parser("colfix"); cf.add_argument("plan"); cf.add_argument("--types", required=True)
    cf.add_argument("--out-plan", required=True); cf.add_argument("--ops", required=True); cf.add_argument("--ledger")
    a = ap.parse_args(argv)
    return dict(check=cmd_check, fix=cmd_fix, colcheck=cmd_colcheck, colfix=cmd_colfix)[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
