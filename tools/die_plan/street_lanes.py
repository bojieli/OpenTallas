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
  LANDFACE  (opt-in, check / fix --landface --bound-rtl DIR; landface.py) no landing-pad segment on a dense core pin window:
            a lockup-split pad line read by a FIRM u_pc_nk_* pipe register gets the out latch (the reader joins
            budgets.r_dly_lockup.<family base>.out_latch_re), so its last segment no longer sits on the window.

    street_lanes.py check PLAN [--types RE] [--out JSON] [--landface --bound-rtl DIR [--ref-dirs D ..] [--repo DIR]]
    street_lanes.py fix   PLAN --types T1,T2 --out-plan NEW.json --ops OPS.json [--ledger L.json] [--no-destack] [--landface ...]
    street_lanes.py colcheck PLAN [--types RE] [--out JSON]          (C-STREET-COL plan-level col_v / channel_h proxy)
    street_lanes.py colfix   PLAN --types T1,T2 --out-plan NEW.json --ops OPS.json [--ledger L.json] [--pins-dir D] [--bound-rtl D]
             (places through col_occupancy.py; exit 1 when a type is REVERTED by the fail-closed occupancy audit)
    street_lanes.py colaudit PLAN --types T1,T2 [--base BASE] [--out JSON]   (occupancy audit; exit 1 on a reject vs BASE)
    street_lanes.py colgrow  PLAN --types T1,T2 [--steps UM,..] [--out JSON] (dry run: E-strip widening the kept items need)
    street_lanes.py colslots PLAN --types T1,T2 [--out JSON]                 (read only: relocation slots of landing ring children)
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
import col_occupancy as CO  # noqa: E402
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
KIT_HOP = CO.KIT_HOP       # (D7) the one hop limit; colfix places and audits at CO.HOP_LIMIT = KIT_HOP - 3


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


BOUND_W = {}   # {(type, bus): bound face-register width}; the kit sizes channel columns from it (W + 1), not the plan width


def register_bound_widths(tn, t, rtl_dirs):
    """read the face-register widths of the type's bound RTL (as kit_istations.bound_bus_width); a bus narrower than the
    plan puts the epoch on pin [W] and column bit b at (b + .5) / (W + 1)"""
    for k in [k for k in BOUND_W if k[0] == tn]:
        del BOUND_W[k]
    f = next((p for p in (Path(d) / f"{tn}.sv" for d in rtl_dirs or ()) if p.exists()), None)
    if f is None:
        return
    import gen_rtl
    txt = f.read_text()
    for b in t.get("buses", []) or []:
        w = re.findall(rf"\bot_dp_ste?\s+#\(\.W\((\d+)\)\)\s+u_b(?:in|out)_{re.escape(gen_rtl.sv_id(b['name']))}\s*\(", txt)
        if len(w) == 1 and 0 < int(w[0]) < b.get("width", 0):
            BOUND_W[(tn, b["name"])] = int(w[0])


def chain_starts(P, tn, t, e, b, pins):
    """{bit: (x, y)} kit starts of a per-bit chain (core chains: kit_istations.chain_starts; bus chains: the face pins)"""
    bp = pins.get(b["name"], {})
    W = len(bp) - 1
    if e.get("core"):
        if not e.get("start_core"):
            W = BOUND_W.get((tn, b["name"]), W)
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


def _ft_movable(stn, strip):
    """(D8 / U11) ONE strip-membership test for an ft station: every x cluster (block) of its bit sites lies inside the
    strip.  A split station with a cluster outside the strip is never re-sited (it stays fixed geometry)"""
    return all(strip[0] - 1e-6 <= b["lo"] and b["hi"] <= strip[1] + 1e-6 for b in _ftblks("x", stn))


def col_items(ctx, face, strip, any_face=False):
    """the items colfix may place in the strip of a face: vertical-running per-bit chains of the face buses and N/S ft
    bundles with a movable station in the strip.  Names are the occupancy owners (unique by index, D1).  Every other
    chain / slot is fixed geometry of the occupancy model (U5)."""
    t = ctx.t
    items = []
    for i, e in enumerate(t.get("internal_stations", []) or []):
        b = ctx.buses.get(str(e.get("conn", ""))[4:])
        if b is None or b.get("face") != face or e.get("bit_route") != "per_bit" or not e.get("leaf_um"):
            continue
        if e.get("bit_sites_um") or e.get("face_bit_sites_um"):
            continue
        st = ctx.starts(i, e)
        if isinstance(st, str):
            continue
        ks, xy, nb, std = st
        lx, ly = e["leaf_um"]
        ylo, yhi = min(float(xy[:, 1].min()), ly), max(float(xy[:, 1].max()), ly)
        if yhi - ylo < COL_MIN_DY:
            continue
        # IC.column puts bit k at (k + .5) / nb of the band [lo, hi]: a chain that carries a slice of its bus (+ the epoch
        # bit at the top of the bus) fills only that slice of the band.  The band width that gives the slice the wanted
        # pitch is um_per_bit x nb x rho, rho = the densest run of the chain's bits on the bus index (1 = contiguous).
        # (11-29 kept-reason census: the width was taken over kmin..kmax, epoch bit included, so an 85-bit slice of a
        # 456-bit bus got a 4.3-um band and put its 85 legs in 0.8 um: 'vdem CAPACITY' at every candidate.)
        pay = ks[:-1] if len(ks) > 2 and int(ks[-1]) - int(ks[-2]) > COL_EPOCH_GAP else ks
        m_ = min(16, len(pay))
        rho = float(max(m_ / (int(pay[j + m_ - 1]) - int(pay[j]) + 1) for j in range(len(pay) - m_ + 1)))
        span = len(ks) / max(1.0, nb * rho)
        items.append(dict(kind="is", idx=i, name=ctx.chain_name(i), bits=len(ks), ylo=ylo, yhi=yhi, hull=strip, strip=strip,
                          pref=min(max(lx, strip[0]), strip[1]), starts=std, nb=nb, bus=b, span=span, face=face,
                          f0=int(pay.min()) / max(1, nb), f1=(int(pay.max()) + 1) / max(1, nb)))
    for j, s in enumerate(t.get("ft_slots", []) or []):
        # any_face (FT-LANE orders): an ft slot of any faces with a station wholly in the strip (sle_su_l1 x_st_a_fe N -> E:
        # its one block stands on the lane-core pin fans)
        if (not any_face and {s.get("in_face"), s.get("out_face")} != {"N", "S"}) or not s.get("bit_sites_um"):
            continue
        mv = [k for k, stn in enumerate(s["bit_sites_um"]) if _ft_movable(stn, strip)]
        if not mv:
            continue
        cx = [float(np.mean([p[0] for p in s["bit_sites_um"][k]])) for k in mv]
        items.append(dict(kind="ft", idx=j, name=ctx.ft_name(j), bits=len(s["bit_sites_um"][0]), ylo=0.0,
                          yhi=float(t["outline_um"][1]), hull=strip, pref=float(np.mean(cx)), slot=s, movable=mv, face=face))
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


FT_BLK_SPLIT = 10.0   # um: a station's bit sites split into separate blocks at an x gap wider than this
FT_COL_PITCH = 2.16
FT_ROW_PITCH = 0.27
FT_Y_SEARCH = 150.0   # um a station block may slide along the band to find a clear seat
FT_SEAT_CLASSES = ("core", "halo", "soft", "ft", "sta", "pt", "vband", "row", "pinwin")   # CO.RULES FORBID objects of "ft"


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


def _ft_seat(ctx, occ, it, lo, hi, strip, respace=False):
    """re-site every movable station of an ft item inside the band [lo, hi] as one full-row block on the site grid, at
    the clear seat (occ.site_mask of every class an ft cell may not meet + no foreign bit leg) nearest its station y
    (respace: its equal-arclength y).  Same count, bits by pin x -> site columns.  -> slot copy or None"""
    s = it["slot"]
    H = ctx.H
    cw, ch = CELL
    a, b = ctx.at.get(s["name"] + "_i", {}), ctx.at.get(s["name"] + "_o", {})
    nbit = len(s["bit_sites_um"][0])
    if any(k not in a or k not in b for k in range(nbit)):
        return None
    c0 = int(math.ceil((lo - 4.32) / FT_COL_PITCH - 1e-9))
    ncol = int(math.floor((hi - cw - 4.32) / FT_COL_PITCH + 1e-9)) - c0 + 1
    if ncol < 1:
        return None
    nrow = int(math.ceil(nbit / ncol))
    x0 = 4.32 + c0 * FT_COL_PITCH
    bh = nrow * FT_ROW_PITCH
    order = sorted(range(nbit), key=lambda k: (a[k][0], k))
    ry = _ft_respace_y(s, np.array([a[k][:2] for k in range(nbit)], float), np.array([b[k][:2] for k in range(nbit)], float),
                       lo, hi, strip) if respace else {}
    new = [list(map(list, stn)) for stn in s["bit_sites_um"]]
    taken = []
    xr = (x0, x0 + (ncol - 1) * FT_COL_PITCH + cw)
    blocked = occ.row_profile(xr[0], xr[1], FT_SEAT_CLASSES, legs=True)       # per site row (raster rows = site rows)
    need = nrow + 2
    cs = np.concatenate([[0], np.cumsum(blocked)])
    free0 = np.flatnonzero(cs[need:] - cs[:-need] == 0)                        # first raster row of every clear seat
    for k in it["movable"]:
        yc = ry.get(k, float(np.mean([p[1] for p in s["bit_sites_um"][k]])) + ch / 2)
        seat = None
        want = int(round((yc - bh / 2) / FT_ROW_PITCH)) - 1
        for j in free0[np.argsort(np.abs(free0 - want), kind="stable")]:
            y0 = (int(j) + 1) * FT_ROW_PITCH
            if abs(int(j) - want) * FT_ROW_PITCH > FT_Y_SEARCH:
                break
            if y0 < 4.32 or y0 + bh > H - 4.32:
                continue
            rect = (xr[0], y0 - FT_ROW_PITCH, xr[1], y0 + bh + FT_ROW_PITCH)
            if any(rect[1] < q[3] and q[1] < rect[3] for q in taken):
                continue
            seat = (y0, rect)
            break
        if seat is None:
            return None
        taken.append(seat[1])
        xs = x0 + np.arange(ncol) * FT_COL_PITCH
        ys = seat[0] + np.arange(nrow) * FT_ROW_PITCH
        grid = np.array([(x, y) for x in xs for y in ys])[:nbit]          # x-major: bit order by pin x -> site columns
        st = np.zeros((nbit, 2))
        for r, kbit in enumerate(order):
            st[kbit] = grid[r]
        new[k] = st.round(6).tolist()
    s2 = dict(s, bit_sites_um=new, bit_site_cell_um=list(CELL))
    regs = [list(s["regs_um"][0])]
    for k, stn in enumerate(new):
        c = np.asarray(stn, float) + np.array([cw / 2, ch / 2])
        regs.append(list(s["regs_um"][k + 1]) if k not in it["movable"] else c[np.argmin(np.abs(c - c.mean(axis=0)).sum(axis=1))].round(4).tolist())
    regs += [list(r) for r in s["regs_um"][len(new) + 1:]]
    s2["regs_um"] = regs
    return s2


# packing orders cmd_colfix tries per type: chains only (ft bundles keep their seats; a chain may take a denser pitch by
# itself) / FT-LANE (ft lane on the stack side, chains first in the chain zone; lane-n: narrow lanes) / ft bundles first /
# widest item first / chains first
COL_ORDERS = ("chains", "lane", "lane-n", "ft", "wide", "is")
# core moves cmd_colfix tries (abut, landing reshape anchor): every variant is audited on the final plan
COL_MOVES = ((True, "stack"), (True, "face"), (False, "stack"), (False, "face"), (True, None), (False, None))
COL_GAP_MAX = 130.0        # um: a street between two vertically stacked cores is a gap up to this height
COL_GUARD_MAX = 6          # chains the PROXY-GUARD may hold back per order before the order is given up
COL_LEAF_SLIDE = 43.2      # um a leaf may slide to a clear row
COL_LEAF_STEPS = (-6.0, 6.0, -10.0, 10.0, -14.0, 14.0, -20.0, 20.0)   # um: plain leaf slides a wide chain also tries
COL_FAN_PREF = 20.0        # um: a gap row that lengthens the leaf -> core-pin leg by more is tried after the unmoved leaf


def col_gap_rows(ctx):
    """{chain index: leaf y} proposal for the per-bit chains whose leaf sits in the street between two vertically
    stacked hard cores and all run their H leg on about one y (77f2 slw_su_l1 y 1058.4: 950 bits in one 10-um window).
    Each chain gets its own row of its thickness (bits / (FILL x H tracks per um)); the rows keep the order of the
    current leaf y and move the least that un-stacks them (review su_l r3 A B2 / B adv b: a row is seated by its
    distance to the pin face it feeds, never widest-first; a leaf that need not move does not).  Proposal only: the
    chain is placed through the occupancy model with this leaf first, its own leaf second."""
    t = ctx.t
    cores = sorted(core_rects(t), key=lambda c: c[1])
    out = {}
    for a in cores:
        for b in cores:
            if not (b[1] > a[3] and b[1] - a[3] <= COL_GAP_MAX and min(a[2], b[2]) - max(a[0], b[0]) > 100.0):
                continue
            g = (max(a[0], b[0]), a[3], min(a[2], b[2]), b[1])
            mem = []
            for i, e in enumerate(t.get("internal_stations", []) or []):
                if e.get("bit_route") != "per_bit" or not e.get("leaf_um") or str(e.get("conn", ""))[4:] not in ctx.buses:
                    continue
                lx, ly = e["leaf_um"]
                if not (g[1] < ly < g[3]) or any(c[0] < lx < c[2] and c[1] < ly < c[3] for c in cores):
                    continue
                mem.append((ly, i, (int(e.get("bits", 1)) + 1) / (CO.FILL * COL_CAPH) + COL_GAP))
            if len(mem) < 2 or sum(int(t["internal_stations"][i].get("bits", 1)) + 1 for _, i, _ in mem) < 64:
                continue
            # the row BANDS may use the whole street (a row over a core halo is wiring); the row centre lines, where the
            # stations ride, stay clear of the halos ('sta x halo'): slw_su_l1 gap y 1019.5-1062.7, 925 bits = 37.3 um of
            # rows in a 43.2-um street did not fit COL_EDGE margins and stayed stacked on one line (channel_h 2.54)
            lo, hi = g[1] + COL_GAP, g[3] - COL_GAP
            clo, chi = g[1] + CO.HALO + COL_GAP, g[3] - CO.HALO - COL_GAP
            mem.sort()
            pos, cur = [], lo
            for ly, i, th in mem:                      # forward pass: no overlap, never below the wanted y
                y = max(ly - th / 2, cur)
                pos.append(y)
                cur = y + th
            cur = hi
            for k in range(len(mem) - 1, -1, -1):      # backward pass: back inside the gap
                y = min(pos[k], cur - mem[k][2])
                pos[k] = y
                cur = y
            if pos and pos[0] < lo - 1e-6:
                continue                               # the rows do not fit the gap: no proposal
            for (ly, i, th), y in zip(mem, pos):
                ny = round(min(max(y + th / 2, clo), chi), 4)
                if abs(ny - ly) > 0.05:
                    out[i] = ny
    return out


FT_LANE_NEAR = 60.0        # um: a fixed ft block this near the stack edge of the strip belongs to the ft lane
FT_LANE_GAP = 2.16
COL_EPOCH_GAP = 8          # bus indices: a top bit this far above the rest of a chain's bits is the epoch bit, not payload
COL_BAY_MIN_BITS = 128     # a chain this wide may take the bay (FT-LANE)
FT_LANE_UM_PER_BIT = (CH_FLOOR_PER_BIT, 0.03)     # lane width per ft item bit: order "lane" / "lane-n" (narrow lanes, taller blocks)


def col_lanes(ctx, face, strip, items, um_per_bit=CH_FLOOR_PER_BIT, bay=True):
    """FT-LANE (QC-R3-SUL1ST 11-29 kept-reason census: the N/S ft station blocks stand scattered across the strip, so
    every chain channel meets one ('leg x ft') and no block can be re-seated between the pin rows ('no clear seat')).
    The strip is split by construction: the ft lane on the stack side holds every N/S ft bundle (its own columns, V
    legs and station blocks), the chain zone on the face side holds every chain channel.  Pin rows (face -> channel)
    then never cross an ft block; only leaf rows and fans cross the lane, and the blocks are seated clear of them.
    The lane starts past the fixed (non-item) ft blocks that stand at the stack edge and is one band per ft item wide.
    BAY: a chain whose leaf lies at the stack edge beside its own pin rows (sle_su_l1 is20, 696 bits, leaf y 328 = top of
    its pin rows y 168-328) is local to the stack side: in a channel there its station ranks ride its pin rows; in the
    chain zone they would all sit on its leaf row (density).  Such chains get the bay, between the stack edge and the
    lane, CH_FLOOR_PER_BIT wide per bit.
    -> (ft hull, chain hull, bay hull or None, bay chain names) or None (no ft item on this face / no room)"""
    fts = [it for it in items if it["kind"] == "ft" and it["face"] == face]
    if not fts:
        return None
    east = face == "E"
    mine = {it["idx"] for it in fts}
    edge = strip[0] if east else strip[1]
    for j, s in enumerate(ctx.t.get("ft_slots", []) or []):
        if j in mine:
            continue
        for stn in s.get("bit_sites_um") or []:
            for b in _ftblks("x", stn):
                if b["hi"] <= strip[0] or b["lo"] >= strip[1]:
                    continue
                if east and b["lo"] - strip[0] < FT_LANE_NEAR:
                    edge = max(edge, b["hi"] + FT_LANE_GAP)
                elif not east and strip[1] - b["hi"] < FT_LANE_NEAR:
                    edge = min(edge, b["lo"] - FT_LANE_GAP)
    wid = sum(max(4.32, it["bits"] * um_per_bit) + FT_LANE_GAP for it in fts)
    wid = math.ceil(wid / FT_COL_PITCH - 1e-9) * FT_COL_PITCH
    bay_names, bw = [], 0.0
    if bay:
        for it in items:
            if it["kind"] != "is" or it["face"] != face:
                continue
            lx, ly = ctx.t["internal_stations"][it["idx"]]["leaf_um"]
            ys = [p[1] for p in it["starts"].values()]
            near = (strip[0] <= lx < strip[0] + FT_LANE_NEAR) if east else (strip[1] - FT_LANE_NEAR < lx <= strip[1])
            if near and min(ys) - COL_FAN_PREF <= ly <= max(ys) + COL_FAN_PREF and it["bits"] >= COL_BAY_MIN_BITS:
                bay_names.append(it["name"])
                bw += it["bits"] * CH_FLOOR_PER_BIT
        bw = math.ceil(bw / FT_COL_PITCH - 1e-9) * FT_COL_PITCH + (FT_LANE_GAP if bw else 0.0)
    if east:
        bay_hull, ft_hull, ch_hull = (edge, edge + bw), (edge + bw, edge + bw + wid), (edge + bw + wid + COL_GAP, strip[1])
    else:
        bay_hull, ft_hull, ch_hull = (edge - bw, edge), (edge - bw - wid, edge - bw), (strip[0], edge - bw - wid - COL_GAP)
    if ch_hull[1] - ch_hull[0] < 21.6 or ft_hull[0] < strip[0] - 1e-6 or ft_hull[1] > strip[1] + 1e-6:
        return None
    return ft_hull, ch_hull, (bay_hull if bay_names else None), bay_names


def _set_pinwin(occ, rects):
    """replace the pin-entry windows of the model (col_occupancy.Ctx.pinwin_rects)"""
    for n in [n for n in occ.geoms if n.startswith("pinwin:")]:
        occ.free_site(n)
    for bn, r in rects.items():
        g = CO.Geom("pinwin:" + bn)
        g.add("pinwin", [r])
        occ.pin(g)


_ROOM = ("vdem", "hdem", "density", "ft x vband", "ft x row", "ft x sta", "vband x ft", "row x ft", "sta x ft", "leg x ft", "no clear seat")


def _chain_trial(e, lo, hi, leaf_y=None):
    e2 = dict(e, leg_order="channel", channel_um=[round(lo, 3), round(hi, 3)])
    if leaf_y is not None:
        e2["leaf_um"] = [e["leaf_um"][0], leaf_y]
    return e2


def _place_chain(ctx, occ, it, dpb, gap_y, why):
    """the first legal channel of a chain item (occupancy model: no FORBID, no capacity overflow, every hop including
    the leaf -> core-pin leg <= CO.HOP_LIMIT, kit chain_macro_hits clean) -> (trial entry, Geom) or None"""
    KI = _kit()
    t = ctx.t
    e = t["internal_stations"][it["idx"]]
    strip = it["hull"]
    leafs = [None]
    if gap_y is not None:
        g0 = ctx.chain_geom(it["idx"], e)
        g1 = ctx.chain_geom(it["idx"], dict(e, leaf_um=[e["leaf_um"][0], gap_y]))
        l0, l1 = g0.info.get("lp"), g1.info.get("lp")
        leafs = [gap_y, None] if (l0 is None or l1 is None or l1 <= l0 + COL_FAN_PREF) else [None, gap_y]
    # a leaf row that grazes a fixed block (an ft station block, a core): the leaf slides to the nearest clear rows of
    # its thickness between leaf and strip (occ.row_profile), least displacement first, up to COL_LEAF_SLIDE; the hop
    # limit and the model decide (the fan to the core pins is part of every candidate)
    th = it["bits"] / (CO.FILL * COL_CAPH)
    lx0, ly0 = e["leaf_um"]
    need = int(math.ceil(th / CO.GY)) + 2
    # ... and clear of core halos too (a station on a leaf row inside a halo is 'sta x halo')
    for classes in (("ft", "corein"), ("ft", "corein", "halo")):
        blocked = occ.row_profile(min(lx0, strip[0]), max(lx0, strip[1]), classes, legs=False)
        if len(blocked) <= need:
            continue
        cs = np.concatenate([[0], np.cumsum(blocked)])
        free0 = np.flatnonzero(cs[need:] - cs[:-need] == 0)
        want = int(round((ly0 - th / 2) / CO.GY)) - 1
        seats = []
        for j in free0[np.argsort(np.abs(free0 - want), kind="stable")]:
            yc = round((int(j) + need / 2) * CO.GY, 4)
            if abs(yc - ly0) > COL_LEAF_SLIDE:
                break
            if abs(yc - ly0) > 0.3 and all(abs(yc - q) > th / 2 for q in seats):
                seats.append(yc)
            if len(seats) >= (4 if len(classes) == 2 else 3):
                break
        leafs += [q for q in seats if all(abs(q - (p if p is not None else ly0)) > 0.3 for p in leafs)]
    # a wide chain (the peak of its column) also tries plain steps: the profile above asks for the whole row thickness
    # clear from the leaf to the strip, the model below judges the real row
    if it["bits"] >= COL_BAY_MIN_BITS:
        for dy in COL_LEAF_STEPS:
            q = round(ly0 + dy, 4)
            if all(abs(q - (p if p is not None else ly0)) > 1.0 for p in leafs):
                leafs.append(q)
    fn = it["name"] + CO.FAN
    fan_bad = set()
    # the pass pitch first; an item that finds no room at it may take a denser one by itself (FT-LANE orders: the big
    # chains then need not starve the small ones of a whole pass)
    pitches = [dpb] + ([d for d in COL_DPB if d < dpb - 1e-9] if it.get("own_pitch") else [])
    for d_, ly in [(d_, ly) for d_ in pitches for ly in leafs]:
        # the band [lo, lo + w] lies in the strip; the chain's payload slice of it lies in the item's hull (the epoch
        # leg at the top of the band may stand outside the hull: one leg)
        w = max(1.08, it["bits"] * d_ / max(1e-3, it["span"]))
        full = it.get("strip") or strip
        f0, f1 = it.get("f0", 0.0), it.get("f1", 1.0)
        cands = []
        x = max(full[0], strip[0] - w * f0)
        x = full[0] + math.ceil((x - full[0]) / (COL_STEP * 4) - 1e-9) * COL_STEP * 4
        while x + w <= full[1] + 1e-9 and x + w * f1 <= strip[1] + 1e-9:
            cands.append(x)
            x += COL_STEP * 4
        cands.sort(key=lambda v: abs(v + w * (f0 + f1) / 2 - it["pref"]))
        moved_leaf = ly is not None and abs(ly - ly0) > 1e-6
        if ly in fan_bad:
            continue
        swap = None
        if moved_leaf and cands:
            # a moved leaf has a new fan (leaf -> core pins): it must be clean by itself, whatever the channel, and the
            # channel candidates are judged with the new fan in the model in place of the old one (their tracks add up)
            gf = ctx.chain_geom(it["idx"], _chain_trial(e, cands[0], cands[0] + w, ly)).fan
            if gf is not None:
                f0 = occ.free_site(fn)
                vf = occ.try_geom(gf, first=True)
                if vf:
                    if f0 is not None:
                        occ.pin(f0)
                    fan_bad.add(ly)
                    for (rl, kind, other), n in vf.items():
                        why[f"fan of a moved leaf: {rl} {other.split(':')[0] if kind == CO.FORBID else kind}"] += 1
                    continue
                occ.pin(gf)
                swap = (f0,)
        for lo in cands:
            e2 = _chain_trial(e, lo, lo + w, ly)
            g = ctx.chain_geom(it["idx"], e2)
            tot = g.info.get("hop_total")
            if tot is None:
                why["core pins unresolved"] += 1
                if swap is not None:
                    occ.free_site(fn)
                    if swap[0] is not None:
                        occ.pin(swap[0])
                return None
            if tot > CO.HOP_LIMIT:
                why[f"hop>{CO.HOP_LIMIT:g}"] += 1
                continue
            v = occ.try_geom(g, first=True)
            if v:
                for (rl, kind, other), n in v.items():
                    why[f"{rl} {other.split(':')[0] if kind == CO.FORBID else kind}"] += 1
                continue
            if KI.chain_macro_hits(t, e2, it["bus"], it["starts"], nbits=it["nb"]):
                why["macro hit"] += 1
                continue
            g.info["leaf_moved"] = moved_leaf
            g.info["um_per_bit"] = d_
            return e2, g
        if swap is not None:                           # no channel for this leaf: the old fan back
            occ.free_site(fn)
            if swap[0] is not None:
                occ.pin(swap[0])
    return None


def _place_ft(ctx, occ, it, dpb, why):
    """the first legal band of an ft item -> (slot copy, Geom, band) or None"""
    strip = it["hull"]
    for wf in ((1.0,) if it.get("lane_um_per_bit") else (1.0, 1.5, 2.25)):
        w = max(4.32, it["bits"] * (it.get("lane_um_per_bit") or min(dpb, CH_FLOOR_PER_BIT)) * wf)
        cands = []
        x = strip[0]
        while x + w <= strip[1] + 1e-9:
            cands.append(x)
            x += COL_STEP * 4
        cands.sort(key=lambda v: abs(v + w / 2 - it["pref"]))
        for lo in cands[:120]:
            for respace in (False, True):
                s2 = _ft_seat(ctx, occ, it, lo, lo + w, strip, respace)
                if s2 is None:
                    why["no clear seat"] += 1
                    continue
                g = ctx.ft_geom(it["idx"], s2)
                if g.info.get("hop") is None or g.info["hop"] > CO.HOP_LIMIT:
                    why[f"hop>{CO.HOP_LIMIT:g}"] += 1
                    continue
                v = occ.try_geom(g, first=True)
                if v:
                    for (rl, kind, other), n in v.items():
                        why[f"{rl} {other.split(':')[0] if kind == CO.FORBID else kind}"] += 1
                    continue
                return s2, g, (lo, lo + w)
    return None


def col_core_moves(P, tn, t, log, faces=("E", "W"), abut=True, reshape="face", ctx=None):
    """the core moves of a colfix variant (col_reshape, then col_abut), each checked on the full occupancy model with
    the strip items freed; True when a core moved"""
    ctx = ctx or CO.Ctx(sys.modules[__name__], P, tn, t)
    moved_core = False
    for face in faces:
        strip = col_strip(t, face)
        if strip is None or not (reshape or abut):
            continue
        occ = ctx.build()
        skip = [it["name"] for it in col_items(ctx, face, strip)]
        if reshape and col_reshape(t, face, strip, log, anchor=reshape, occ=occ, ctx=ctx, skip=skip):
            moved_core = True
            ctx.refresh()
            occ = ctx.build()
        if abut and col_abut(t, face, strip, log, occ=occ, ctx=ctx, skip=skip):
            moved_core = True
    ctx.refresh()
    return moved_core


def col_fix(P, tn, t, log, faces=("E", "W"), order="ft", abut=True, reshape="face", ctx=None, base=None, core_moves=True, keep=()):
    """place the strip items through the occupancy model (col_occupancy); returns the number of changed entries (t
    edited in place).  order: "ft" places the ft bundles first, "wide" the widest item first, "is" the chains first.
      1. core moves (col_reshape / col_abut) are checked on the full model (free_site + legs-in-rect);
      2. the model holds the fixed geometry, every non-item chain / slot and every item that keeps its route;
         position-independent geometry of the items not placed yet is reserved (the leaf row with its thickness from a
         leaf outside the strip to the strip edge; pin-entry windows are fixed geometry of the model; the leaf -> pin fan
         is part of every candidate);
      3. each item takes its first legal candidate; an item with none KEEPS its whole base entry (leaf included) and
         the placement is redone with it in the model, until the kept set is stable (no round limit: it only grows);
      4. nothing is accepted here: cmd_colfix audits the result from the plan alone."""
    KI = _kit()
    ctx = ctx or CO.Ctx(sys.modules[__name__], P, tn, t)
    moved_core = col_core_moves(P, tn, t, log, faces, abut, reshape, ctx) if core_moves else False
    ctx.refresh()
    items = []
    for face in faces:
        strip = col_strip(t, face)
        if strip is not None:
            items += col_items(ctx, face, strip, any_face=order in ("lane", "lane-n"))
    if order == "chains":                              # the ft bundles keep their seats (fixed geometry of the model)
        items = [it for it in items if it["kind"] == "is"]
        for it in items:
            it["own_pitch"] = True
    if not items:
        return int(moved_core)
    gap_y = col_gap_rows(ctx)
    occ = ctx.build()
    if base is not None:
        occ.lim_v, occ.lim_h, occ.lim_d = base["vdem"], base["hdem"], base["dens"]
        occ.self_pk = base["self_pk"]
    G0 = {it["name"]: occ.geoms[it["name"]] for it in items}
    F0 = {it["name"] + CO.FAN: occ.geoms.get(it["name"] + CO.FAN) for it in items if it["kind"] == "is"}   # base fans stay in the model
    lane_mode = order in ("lane", "lane-n")
    okey = {"ft": lambda x: (x["kind"] != "ft", -x["bits"], x["name"]), "wide": lambda x: (-x["bits"], x["kind"] != "ft", x["name"]),
            "is": lambda x: (x["kind"] == "ft", -x["bits"], x["name"]), "lane": lambda x: (x["kind"] == "ft", -x["bits"], x["name"]),
            "chains": lambda x: (-x["bits"], x["name"]),
            "lane-n": lambda x: (x["kind"] == "ft", -x["bits"], x["name"])}[order]
    seq = sorted(items, key=okey)
    strips = {it["face"]: it["hull"] for it in items}
    # keep: chains (internal_stations index) that keep their whole base entry from the start (cmd_colfix PROXY-GUARD)
    pinned, final = [it["name"] for it in items if it["kind"] == "is" and it["idx"] in keep], None
    if pinned:
        log.append(dict(rule="COLUMN", result="PINNED", why="PROXY-GUARD: the channel route of these chains made a proxy worse than the base; they keep their base entry",
                        items=list(pinned), reasons={n: {"proxy worse": 1} for n in pinned}))
    for _round in range(len(items) + 1):
        best = None
        lanes = {}
        for it in items:                               # hulls of this round
            it["hull"] = strips[it["face"]]
            it["pref"] = it["pref0"] = it.get("pref0", it["pref"])
            it.pop("lane_um_per_bit", None)
        if lane_mode:
            upb = FT_LANE_UM_PER_BIT[order == "lane-n"]
            for face, strip in strips.items():
                # the lane holds only while an ft item of the face is still to be placed (all kept: the whole strip again)
                ln = col_lanes(ctx, face, strip, [it for it in items if it["name"] not in pinned], upb)
                if ln is None:
                    continue
                lanes[face] = ln
                for it in items:
                    if it["face"] != face:
                        continue
                    it["hull"] = ln[0] if it["kind"] == "ft" else (ln[2] if it["name"] in ln[3] else ln[1])
                    if it["kind"] == "ft":
                        it["pref"], it["lane_um_per_bit"] = (ln[0][0] if face == "E" else ln[0][1]), upb
                    else:
                        lx = t["internal_stations"][it["idx"]]["leaf_um"][0]
                        it["pref"] = min(max(lx, it["hull"][0]), it["hull"][1])
            for it in items:
                it["own_pitch"] = True
            if _round == 0 or lanes:
                log.append(dict(rule="FT-LANE", round=_round, lanes={f: dict(ft_um=[round(v, 3) for v in ln[0]], chain_um=[round(v, 3) for v in ln[1]],
                                                                             bay_um=[round(v, 3) for v in ln[2]] if ln[2] else None, bay_chains=ln[3])
                                                                      for f, ln in lanes.items()}))
        chain_idx = {it["idx"]: it["name"] for it in items if it["kind"] == "is"}
        for dpb in COL_DPB:
            # pin-entry windows while placing: lane orders place the chains first, the windows follow the placed channels
            # (below); the other orders hold the whole span to the stack as a reservation for the chains not placed yet
            _set_pinwin(occ, ctx.pinwin_rects(skip=[i for i, n in chain_idx.items() if n not in pinned]) if lanes else ctx.pinwin_rects(full=True))
            win_set = not lanes
            for it in items:                           # the model back to: fixed + kept items + base fans; the others reserved
                occ.free_site(it["name"])
                occ.free_site("resv:" + it["name"])
                fn = it["name"] + CO.FAN
                if F0.get(fn) is not None and occ.geoms.get(fn) is not F0[fn]:
                    occ.free_site(fn)
                    occ.pin(F0[fn])
            for it in items:
                if it["name"] in pinned:
                    occ.pin(G0[it["name"]])
                elif it["kind"] == "is":
                    e = t["internal_stations"][it["idx"]]
                    lx = e["leaf_um"][0]
                    # position-independent part of its leaf row: from a leaf outside the strip to the strip edge
                    x0, x1 = (lx, it["hull"][0]) if lx < it["hull"][0] else ((it["hull"][1], lx) if lx > it["hull"][1] else (lx, lx))
                    if x1 - x0 > 0.5:
                        th = it["bits"] / (CO.FILL * COL_CAPH)
                        lo_, hi_ = CO._free_span(ctx.cores, 1, e["leaf_um"][1], x0, x1, 0.0, ctx.H)
                        yc = min(max(e["leaf_um"][1], lo_ + th / 2), hi_ - th / 2) if hi_ - lo_ > th else (lo_ + hi_) / 2
                        occ.reserve_row("resv:" + it["name"], yc, min(th, hi_ - lo_), x0, x1)
            placed, unfit, whyu = {}, [], {}
            for it in seq:
                if it["name"] in pinned:
                    continue
                occ.free_site("resv:" + it["name"])
                why = Counter()
                if it["kind"] == "ft" and not win_set:     # every chain is placed or kept: the windows of the plan as it will be
                    _set_pinwin(occ, ctx.pinwin_rects(over={q["idx"]: r_[0] for q, r_ in placed.values() if q["kind"] == "is"}))
                    win_set = True
                r = _place_chain(ctx, occ, it, dpb, gap_y.get(it["idx"]), why) if it["kind"] == "is" else _place_ft(ctx, occ, it, dpb, why)
                if r is None:
                    unfit.append(it["name"])
                    whyu[it["name"]] = dict(why.most_common(8))
                    # it keeps its base route; whether that is legal beside what is placed is decided by the next round
                    occ.pin(G0[it["name"]])
                    continue
                occ.pin(r[1])
                if it["kind"] == "is" and r[1].info.get("leaf_moved"):      # the fan follows a moved leaf
                    occ.free_site(it["name"] + CO.FAN)
                    if r[1].fan is not None:
                        occ.pin(r[1].fan)
                placed[it["name"]] = (it, r)
            score = (len(unfit), -dpb)
            if best is None or score < best[0]:
                best = (score, dpb, placed, unfit, whyu)
            # a denser pitch only helps an item that lost on room (another band / row / track capacity in its way)
            if not any(any(k.startswith(_ROOM) for k in whyu[u]) for u in unfit):
                break
        if not best[3]:
            final = best
            break
        pinned += best[3]
        log.append(dict(rule="COLUMN", result="PINNED", why="items with no legal candidate keep their whole base entry; placement redone with them in the model",
                        items=best[3], reasons=best[4]))
    if final is None:
        log.append(dict(rule="COLUMN", result="KEPT-ALL", why="the kept set did not stabilise", kept=pinned))
        return int(moved_core)
    _, dpb, placed, _u, _w = final
    _set_pinwin(occ, ctx.pinwin_rects())
    log.append(dict(rule="COLUMN", order=order, um_per_bit=dpb, placed=sorted(placed), kept=sorted(pinned),
                    non_items=sorted(n for n in occ.geoms if n.startswith(("is", "ft:")) and n not in G0 and not n.endswith(CO.FAN))))
    changed = int(moved_core)
    relay = t.get("relay_sites") or {}
    for name, (it, r) in placed.items():
        if it["kind"] == "ft":
            s_, (s2, g, band) = it["slot"], r
            s_["regs_um"], s_["bit_sites_um"], s_["bit_site_cell_um"] = s2["regs_um"], s2["bit_sites_um"], s2["bit_site_cell_um"]
            changed += 1
            log.append(dict(rule="COLUMN", slot=s_["name"], result="BAND", band=[round(band[0], 2), round(band[1], 2)],
                            worst_hop_um=round(g.info["hop"], 1), base_worst_hop_um=round(G0[name].info.get("hop") or 0.0, 1)))
            continue
        e, (e2, g) = t["internal_stations"][it["idx"]], r
        bus = it["bus"]
        lo, hi = e2["channel_um"]
        old_leaf = list(e["leaf_um"])
        lx, ly = e2["leaf_um"]
        n = len(e["regs_um"])
        acc = np.zeros((n, 2))
        d_io = "in" if bus.get("dir") == "in" else "out"
        for k, (px, py) in it["starts"].items():
            acc += np.asarray(IC.sites(px, py, lx, ly, bus["face"], d_io, lo, hi, k, it["nb"], n)) if n else 0.0
        e["leg_order"], e["channel_um"], e["regs_um"] = "channel", [lo, hi], (acc / max(1, len(it["starts"]))).round(4).tolist()
        if [lx, ly] != old_leaf:
            e["leaf_um"] = [lx, ly]
            for k in ("from_um", "to_um"):             # (D2) every endpoint that equalled the moved leaf moves with it
                if e.get(k) and abs(e[k][0] - old_leaf[0]) + abs(e[k][1] - old_leaf[1]) < 0.01:
                    e[k] = [lx, ly]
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
        log.append(dict(rule="COLUMN", chain=name, bits=it["bits"], result="CHANNEL", channel_um=[lo, hi],
                        leaf_y=[old_leaf[1], ly] if ly != old_leaf[1] else None, hop_um=round(g.info["hop"], 1),
                        leaf_pin_um=round(g.info["lp"], 1), hop_total_um=round(g.info["hop_total"], 1), pins=g.info.get("lp_source"),
                        um_per_bit=g.info.get("um_per_bit"),
                        relay_sites_dropped=len(drop)))
    return changed


def _tap_move(t, tp, xy):
    """move a clock tap; (D11) its from_root_um follows by the change of its L1 distance to the type's root tap"""
    root = (t.get("clock") or {}).get("tap_um")
    if root and tp.get("from_root_um") is not None:
        d0 = abs(tp["xy"][0] - root[0]) + abs(tp["xy"][1] - root[1])
        d1 = abs(xy[0] - root[0]) + abs(xy[1] - root[1])
        tp["from_root_um"] = round(tp["from_root_um"] + d1 - d0, 3)
    tp["xy"] = xy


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
                    _tap_move(t, tp, [round(best[1], 6), round(best[2], 6)])
                    n += 1
                    break
                nx, ny = {"S": (x, y0 - 0.108), "N": (x, y1 + 0.108), "W": (x0 - 0.108, y), "E": (x1 + 0.108, y)}[f]
                log.append(dict(rule="CLOCK-ENTRY", tap=tp["name"], old=[x, y], new=[round(nx, 6), round(ny, 6)], inside_um=round(d[f], 4)))
                _tap_move(t, tp, [round(nx, 6), round(ny, 6)])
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


_CF = {}


def _colfix_type(tn):
    """colfix of one type (cmd_colfix worker; the plan and options are in _CF) -> (tn, type dict, ops, ledger, text, rc)"""
    P, a, pins_dirs, orders, moves = _CF["P"], _CF["a"], _CF["pins_dirs"], _CF["orders"], _CF["moves"]
    me = sys.modules[__name__]
    text, rc_ = [], 0
    say = text.append
    t = P.types[tn]
    keys = ("internal_stations", "ft_slots", "relay_sites", "clock", "hard_cores", "relay_rank_sites")
    before = copy.deepcopy({k: t.get(k) for k in keys})
    ctx = CO.Ctx(me, P, tn, t, pins_dirs=pins_dirs, rtl_dirs=a.bound_rtl or [])
    m0 = col_metric(t, col_polys(P, tn, t))
    g0 = set(_kit().core_chain_geometry_errors(P, tn))
    base = CO.audit(ctx)
    unres = sorted(n for n, h in base["hops"].items() if n.startswith("is") and h.get("modelled") and h.get("lp") is None)

    def restore():
        for k in keys:
            if before.get(k) is None:
                t.pop(k, None)
            else:
                t[k] = copy.deepcopy(before[k])
        ctx.refresh()

    best, log, seen = None, [], set()
    if unres:
        log.append(dict(rule="COLUMN", result="NOTE", why="core pins file not found: these core chains cannot be placed (kept)", chains=unres))
    variants = [(o, ab, rs, frozenset()) for ab, rs in moves for o in orders]
    vi = 0
    while vi < len(variants):
        order, abut, rs, keep = variants[vi]
        vi += 1
        restore()
        lg = []
        col_core_moves(P, tn, t, lg, abut=abut, reshape=rs, ctx=ctx)
        csig = (order, json.dumps(t.get("hard_cores"), sort_keys=True), tuple(sorted(keep)))
        name = f"{order}{'' if abut else '/no-abut'}{'/reshape-' + rs if rs else ''}{'/keep-' + '+'.join(f'is{i}' for i in sorted(keep)) if keep else ''}"
        order0 = order
        if csig in seen:
            log.append(dict(rule="COLUMN", order=name, result="SAME", why="same core moves and order as an earlier variant"))
            continue
        seen.add(csig)
        col_fix(P, tn, t, lg, order=order, ctx=ctx, base=base, core_moves=False, keep=keep)
        core_tap_nudge(t, lg)
        order = name
        sig = hashlib.sha1(json.dumps({k: t.get(k) for k in keys}, sort_keys=True).encode()).hexdigest()
        if sig in seen:
            log.append(dict(rule="COLUMN", order=order, result="SAME", why="same plan as an earlier order"))
            continue
        seen.add(sig)
        ctx.refresh()
        cmp_ = CO.compare(base, CO.audit(ctx, base))
        if not cmp_["ok"]:
            log.append(dict(rule="COLUMN", order=order, result="REJECTED", why="occupancy audit: FORBID / capacity / hop new, worse or on a moved owner",
                            n=len(cmp_["reject"]), first=cmp_["reject"][:8]))
            continue
        g1 = set(_kit().core_chain_geometry_errors(P, tn))
        m1 = col_metric(t, col_polys(P, tn, t))
        worse = [k for k in ("col_v", "channel_h") if m1[k] > m0[k] + 0.02]
        if g1 - g0:
            log.append(dict(rule="COLUMN", order=order, result="REJECTED", why="new kit core-chain geometry errors", errors=sorted(g1 - g0)[:6]))
            continue
        if worse:
            # PROXY-GUARD: the chains this order re-routed that stand on the worse peak keep their base entry and the
            # order runs again without them (a chain whose base route spreads its bits and whose channel brings them to
            # one leaf-row line can cost more channel_h than its column gains)
            off = set()
            for k in worse:
                for nm, _n in m1.get(k + "_top") or []:
                    p_ = nm.split(":")
                    if p_[0] == "is" and p_[1].isdigit() and int(p_[1]) not in keep and t["internal_stations"][int(p_[1])] != before["internal_stations"][int(p_[1])]:
                        off.add(int(p_[1]))
            log.append(dict(rule="COLUMN", order=order, result="REJECTED", why=f"proxy worse on {worse}: {[(m0[k], m1[k]) for k in worse]}",
                            proxy_guard=sorted(off) if off and len(keep) < COL_GUARD_MAX else None))
            if off and len(keep) < COL_GUARD_MAX:
                variants.insert(vi, (order0, abut, rs, keep | frozenset(off)))
            continue
        sc = max(m1["col_v"], m1["channel_h"])
        log.append(dict(rule="COLUMN", order=order, result="ACCEPTABLE", score=sc, moved=len(cmp_["moved"])))
        if best is None or sc < best[0] - 1e-9:
            best = (sc, order, copy.deepcopy({k: t.get(k) for k in keys}), lg, cmp_)
    if best is None:
        restore()
        rc_ = 1
        log.append(dict(rule="COLUMN", result="REVERTED", why="no packing order passed the occupancy audit"))
        cmp_ = CO.compare(base, base)
    else:
        for k in keys:
            if best[2].get(k) is None:
                t.pop(k, None)
            else:
                t[k] = best[2][k]
        ctx.refresh()
        cmp_ = best[4]
        log = [dict(rule="COLUMN", result="KEPT", order=best[1])] + log + best[3]
    m1 = col_metric(t, col_polys(P, tn, t))
    o = entry_ops(tn, before, t)
    if before.get("relay_rank_sites") != t.get("relay_rank_sites"):
        o.append(dict(op="replace", path=f"/partition_types/{tn}/relay_rank_sites", old=before["relay_rank_sites"], value=t["relay_rank_sites"]))
    if before.get("relay_sites") != t.get("relay_sites"):
        o = [x for x in o if "/relay_sites/" not in x["path"]]
        o.append(dict(op="replace", path=f"/partition_types/{tn}/relay_sites", old=before["relay_sites"], value=t["relay_sites"]))
    if before.get("clock") != t.get("clock"):
        for ck in before["clock"]:
            if before["clock"][ck] != t["clock"].get(ck):
                o.append(dict(op="replace", path=f"/partition_types/{tn}/clock/{ck}", old=before["clock"][ck], value=t["clock"][ck]))
    mv = set(cmp_["moved"])
    kept_rows = [r for r in cmp_["kept"] if r["kind"] != CO.CAPACITY]
    led = dict(log=log, before=m0, after=m1, ops=len(o), reverted=best is None,
                      audit=dict(summary=cmp_["summary"], moved=cmp_["moved"], base_by_rule=CO.by_rule(base),
                                 table=[r for r in cmp_["table"] if r["base"] or r["out"]], kept_violations=kept_rows,
                                 hops={n: h for n, h in sorted(base["hops"].items()) if n in mv}))
    s = cmp_["summary"]
    say(f"{tn}: {len(o)} ops; model col_v {m0['col_v']} -> {m1['col_v']} channel_h {m0['channel_h']} -> {m1['channel_h']}"
          f"{' REVERTED' if best is None else ''}")
    say(f"    audit: FORBID {s['forbid_base']} -> {s['forbid_out']} (new / worse / on a moved owner: {s['new_or_moved']}); capacity over bins "
          f"{s['cap_over_bins']} new {s['cap_new']}; moved owners {s['moved']}; kept-item violation rows {len(kept_rows)}; worst hop {s['worst_hop']}")
    for r in log:
        say("    " + str(r))
    say(f"    after top {m1.get('col_v_top')} {m1.get('channel_h_top')}")
    return tn, t, o, led, text, rc_


def cmd_colfix(a):
    """fail closed: an order is accepted only when the occupancy audit of the OUTPUT plan (rebuilt from the plan alone)
    shows no FORBID pair and no capacity overflow that is new or worse than the base audit or that involves a moved
    owner, every hop (leaf -> core-pin leg included) of a moved owner <= CO.HOP_LIMIT, no new kit core-chain geometry
    error and no proxy metric worse.  No accepted order: the type is REVERTED and the exit code is 1.
    --orders / --moves pick the packing orders (COL_ORDERS) and core-move variants (abut:anchor of COL_MOVES, "none")
    tried; --jobs N runs the types in N processes (the types are independent; the result is the same as with 1)."""
    raw, P = load(a.plan)
    ops, ledger, rc = [], {}, 0
    pins_dirs = list(a.pins_dir or []) + [str(Path(a.plan).resolve().parent)] + \
                [str(p) for p in (HERE.parents[1] / "physical" / "die_plan").glob("*/plan_of_record")]
    orders = tuple(a.orders.split(",")) if getattr(a, "orders", None) else COL_ORDERS
    for o_ in orders:
        if o_ not in COL_ORDERS:
            raise SystemExit(f"colfix: unknown order {o_} (of {COL_ORDERS})")
    moves = COL_MOVES
    if getattr(a, "moves", None):
        names = {f"{'abut' if ab else 'no-abut'}:{rs or 'none'}": (ab, rs) for ab, rs in COL_MOVES}
        names["none"] = (False, None)
        moves = tuple(names[m] for m in a.moves.split(","))
    _CF.update(P=P, a=a, pins_dirs=pins_dirs, orders=orders, moves=moves)
    types = a.types.split(",")
    jobs = max(1, min(int(getattr(a, "jobs", 1) or 1), len(types)))
    if jobs > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(jobs) as pool:
            res = pool.map(_colfix_type, types, chunksize=1)
    else:
        res = [_colfix_type(tn) for tn in types]
    for tn, t, o, led, text, rc_ in res:
        P.types[tn] = t
        ops += o
        ledger[tn] = led
        rc |= rc_
        print("\n".join(text), flush=True)
    for tn in a.types.split(","):
        raw["partition_types"][tn] = P.types[tn]
    Path(a.out_plan).write_text(json.dumps(raw) + "\n")
    Path(a.ops).write_text(json.dumps(dict(schema="plan_ops.v1", tool="tools/die_plan/street_lanes.py colfix", base=a.plan,
                                           base_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(), ops=ops)) + "\n")
    if a.ledger:
        Path(a.ledger).write_text(json.dumps(ledger, indent=1, default=list) + "\n")
    return rc


def cmd_colaudit(a):
    """occupancy audit of PLAN (against --base when given): the violation table per type, read-only"""
    raw, P = load(a.plan)
    Pb = load(a.base)[1] if a.base else None
    me = sys.modules[__name__]
    rep, rc = {}, 0
    for tn in a.types.split(","):
        dirs = dict(pins_dirs=list(a.pins_dir or []) + [str(Path(a.plan).resolve().parent)], rtl_dirs=a.bound_rtl or [])
        base = CO.audit(CO.Ctx(me, Pb if Pb is not None else P, tn, **dirs))
        out = CO.audit(CO.Ctx(me, P, tn, **dirs), base) if Pb is not None else base
        c = CO.compare(base, out)
        rc |= 0 if c["ok"] else 1
        s = c["summary"]
        rep[tn] = dict(summary=s, ok=c["ok"], reject=c["reject"], base_by_rule=CO.by_rule(base), out_by_rule=CO.by_rule(out),
                       moved=c["moved"], kept_violations=[r for r in c["kept"] if r["kind"] != CO.CAPACITY],
                       hops={n: h for n, h in out["hops"].items()})
        over = sorted(((h.get("hop_total") or h.get("hop") or 0.0), n) for n, h in out["hops"].items() if (h.get("hop_total") or h.get("hop") or 0.0) > CO.HOP_LIMIT)
        if over:
            print(f"    hops over {CO.HOP_LIMIT:g} um ({'moved owners reject' if Pb is not None else 'as planned'}):",
                  [(n, round(v, 1), "MOVED" if n in c["moved"] else "kept") for v, n in over])
        print(f"{tn}: {'OK' if c['ok'] else 'REJECT'} FORBID {s['forbid_base']} -> {s['forbid_out']} new/worse/moved {s['new_or_moved']} "
              f"cap over bins {s['cap_over_bins']} new {s['cap_new']} moved {s['moved']} hop rejects {s['hop_rejects']} worst hop {s['worst_hop']}")
        for r in c["reject"][:12]:
            print("    REJECT", r)
    if a.out:
        Path(a.out).write_text(json.dumps(rep, indent=1, default=list) + "\n")
    return rc


COL_GROW_STEPS = (8.64, 21.6, 43.2, 86.4, 129.6)      # um on the 0.432 lattice (multiples of the 4.32 placement site)


def cmd_colgrow(a):
    """DRY RUN, nothing is written to a plan: the E-strip widening at which the items colfix keeps would place legally
    under the same RULES.  The type outline grows east by g (E-face pins follow the edge, every other coordinate stays:
    the new columns are empty street); the placement is redone per g and the kept items / proxy are listed.  The first
    g of --steps with no kept chain (or col_v <= --col-v) is the reported growth; a chain kept at every g is not a
    width problem (its reasons are listed)."""
    raw, P = load(a.plan)
    me = sys.modules[__name__]
    steps = [float(x) for x in a.steps.split(",")] if a.steps else list(COL_GROW_STEPS)
    rep = {}
    for tn in a.types.split(","):
        t = P.types[tn]
        keys = ("internal_stations", "ft_slots", "relay_sites", "clock", "hard_cores", "relay_rank_sites", "outline_um")
        before = copy.deepcopy({k: t.get(k) for k in keys})
        rows = []
        for g in [0.0] + steps:
            for k in keys:
                if before.get(k) is None:
                    t.pop(k, None)
                else:
                    t[k] = copy.deepcopy(before[k])
            t["outline_um"][0] = round(before["outline_um"][0] + g, 3)
            ctx = CO.Ctx(me, P, tn, t, pins_dirs=list(a.pins_dir or []) + [str(Path(a.plan).resolve().parent)], rtl_dirs=a.bound_rtl or [])
            base = CO.audit(ctx)
            lg = []
            col_fix(P, tn, t, lg, faces=("E",), order=a.order, ctx=ctx, base=base, core_moves=False)
            ctx.refresh()
            c = CO.compare(base, CO.audit(ctx, base))
            m = col_metric(t, col_polys(P, tn, t))
            fin = next((r for r in lg if "placed" in r), dict(placed=[], kept=[]))
            why = {}
            for r in lg:
                if r.get("result") == "PINNED":
                    why.update(r["reasons"])
            row = dict(grow_um=g, strip=col_strip(t, "E"), placed=len(fin["placed"]), kept=fin["kept"], audit_ok=c["ok"], col_v=m["col_v"],
                       channel_h=m["channel_h"], reasons={k: why.get(k) for k in fin["kept"]}, worst_hop=c["summary"]["worst_hop"])
            rows.append(row)
            print(f"{tn} grow E {g:g} um: placed {row['placed']} kept {len(row['kept'])} audit {'OK' if c['ok'] else 'REJECT'} col_v {m['col_v']} "
                  f"channel_h {m['channel_h']} kept {[k.split(':')[0] for k in row['kept']]}", flush=True)
            if g and not [k for k in row["kept"] if k.startswith("is")] and c["ok"]:
                break
        for k in keys:
            t[k] = copy.deepcopy(before[k]) if before.get(k) is not None else t.pop(k, None)
        ok = [r for r in rows if r["grow_um"] and r["audit_ok"] and (not [k for k in r["kept"] if k.startswith("is")] or r["col_v"] <= a.col_v)]
        always = sorted(set.intersection(*[set(r["kept"]) for r in rows])) if rows else []
        rep[tn] = dict(rows=rows, min_grow_um=ok[0]["grow_um"] if ok else None, kept_at_every_width=always)
        print(f"{tn}: min E growth {rep[tn]['min_grow_um']} um (of steps {steps}); kept at every width: {always}")
        for k in always:
            print("    ", k, rows[-1]["reasons"].get(k))
    if a.out:
        Path(a.out).write_text(json.dumps(rep, indent=1, default=list) + "\n")
    return 0


def cmd_colslots(a):
    """READ ONLY: relocation slots for the landing ring children (clock landing_contract bands with hard_core) outside
    the E column.  For every child and every free street (the gaps between vertically stacked cores, the S / N edge
    rows, the W street) the child footprint (as is, and rotated to lie along the street) is slid on the 4.32 lattice;
    each position is measured on the occupancy model with the core freed (free_site) and the legs-in-rect query.
    Listed per child: the best positions by blocked legs / owners, and whether a fully clear one exists."""
    raw, P = load(a.plan)
    me = sys.modules[__name__]
    rep = {}
    for tn in a.types.split(","):
        t = P.types[tn]
        ctx = CO.Ctx(me, P, tn, t, pins_dirs=list(a.pins_dir or []) + [str(Path(a.plan).resolve().parent)], rtl_dirs=a.bound_rtl or [])
        occ = ctx.build()
        W, H = t["outline_um"]
        bands = ((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {}
        kids = [(bd["hard_core"], bn) for bn, bd in bands.items() if isinstance(bd, dict) and bd.get("hard_core")]
        cores = core_rects(t)
        big = [c for c in cores if (c[2] - c[0]) >= 0.3 * W]
        strip = col_strip(t, "E")
        streets = []
        ys = sorted(big, key=lambda c: c[1])
        for lo, hi, nm in [(0.0, ys[0][1], "S edge row")] + [(p[3], q[1], f"gap y {p[3]:.0f}-{q[1]:.0f}") for p, q in zip(ys, ys[1:])] + [(ys[-1][3], H, "N edge row")]:
            if hi - lo > 2 * COL_EDGE + 8.0:
                streets.append((nm, (COL_EDGE, lo + COL_EDGE, (strip[0] if strip else W) - COL_EDGE, hi - COL_EDGE)))
        x0w = min(c[0] for c in big)
        if x0w > 2 * COL_EDGE + 8.0:
            streets.append(("W street", (COL_EDGE, COL_EDGE, x0w - COL_EDGE, H - COL_EDGE)))
        out = {}
        for inst, bn in kids:
            h = next(x for x in t["hard_cores"] if x["inst"] == inst)
            w0, h0 = h["outline_um"]
            cand = []
            for nm, (sx0, sy0, sx1, sy1) in streets:
                for (cw_, ch_) in {(w0, h0), (h0, w0)}:
                    if cw_ > sx1 - sx0 or ch_ > sy1 - sy0:
                        continue
                    nx = int((sx1 - sx0 - cw_) / 4.32) + 1
                    ny = int((sy1 - sy0 - ch_) / 4.32) + 1
                    for ix in range(0, nx, max(1, nx // 40)):
                        for iy in range(0, ny, max(1, ny // 6)):
                            x = round(math.ceil((sx0 + ix * 4.32) / LAT_G - 1e-9) * LAT_G, 3)
                            y = round(math.ceil((sy0 + iy * 4.32) / LAT_G - 1e-9) * LAT_G, 3)
                            nb = (x, y, x + cw_, y + ch_)
                            hits = _core_move_hits(occ, ctx, inst, nb)
                            legs = sum(n for o, n in hits.items() if o.startswith(("is", "ft:")))
                            cand.append((len(hits), legs, nm, [round(v, 2) for v in nb], "rotated" if (cw_, ch_) != (w0, h0) else "as is",
                                         [(o, round(n, 1)) for o, n in hits.most_common(5)]))
            cand.sort(key=lambda c: (c[0], c[1]))
            clear = [c for c in cand if c[0] == 0]
            out[inst] = dict(band=bn, size=[w0, h0], streets=[s[0] for s in streets], positions_tried=len(cand), clear=len(clear),
                             best=[dict(owners_hit=c[0], legs_blocked=c[1], street=c[2], rect=c[3], form=c[4], first=c[5]) for c in cand[:6]])
            print(f"{tn} {inst} ({w0:g} x {h0:g}): {len(cand)} positions in {len(streets)} streets, {len(clear)} clear")
            for c in cand[:4]:
                print(f"     owners {c[0]} legs {c[1]} {c[2]} {c[3]} {c[4]} {c[5][:3]}")
        rep[tn] = out
    if a.out:
        Path(a.out).write_text(json.dumps(rep, indent=1, default=list) + "\n")
    return 0


def _core_move_hits(occ, ctx, inst, nb, own_pts=(), skip=()):
    """FORBID owners the new footprint nb of hard core inst would meet, on the occupancy model: the core, its clock tap,
    the chains it starts and the strip items colfix places afterwards (skip: an item that then keeps its base route is
    judged against the moved core by the final audit) are freed (free_site), then every site class a core may not cover and every bit leg in
    the footprint (legs_in_rect) is collected.  The model is left as it was."""
    own = ["core:" + inst, "pt:ctap:" + inst + ".clk"] + list(own_pts) + \
          [ctx.chain_name(i) for i, e in enumerate(ctx.t.get("internal_stations", []) or []) if e.get("start_core") == inst] + list(skip)
    saved = [g for g in (occ.free_site(o) for o in own) if g is not None]
    bad = Counter()
    for cls in ("core", "soft", "ft", "sta", "pt", "vband", "row"):
        r = (nb[0] - 2.16, nb[1] - 2.16, nb[2] + 2.16, nb[3] + 2.16) if cls == "core" else nb
        for k, n in occ._hits(cls, [r]).items():
            bad[occ.names[k]] += n
    for o, n in occ.legs_in_rect(nb).items():
        bad[o] += n
    for g in saved:
        occ.pin(g)
    return bad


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


COL_RESHAPE_W = 25.92     # um: a landing ring child standing in the column is re-shaped to this width (same area), face-anchored
LAT_G = 0.432


def _ceil_lat(v):
    return round(math.ceil(round(v / LAT_G, 6)) * LAT_G, 3)


def col_reshape(t, face, strip, log, width=COL_RESHAPE_W, anchor="face", occ=None, ctx=None, skip=()):
    """C-STREET-COL lever 'move or split the small cores out of the column' for landing ring children (clock
    landing_contract band with hard_core): the child is re-shaped to a tall thin form of the same area (>= its face-pin
    minimum span), anchored on the face edge (COL_EDGE off the outline; anchor="face") or on its own stack-side edge
    (anchor="stack": the face side of the strip opens, legs east of the old core keep their x), its y centre kept (slid
    clear of other cores).  The closed rect is the new footprint + HALO: only legs the new footprint meets are refused
    (the old footprint opens).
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
        nx = round(math.floor((W - COL_EDGE - width) / LAT_G + 1e-9) * LAT_G, 3) if anchor == "face" else round(math.ceil(x0 / LAT_G - 1e-9) * LAT_G, 3)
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
            log.append(dict(rule="COL-RESHAPE", core=h["inst"], result="KEPT", why=f"no free {anchor}-anchored slot"))
            continue
        ny, nb = best
        if occ is not None:          # on the occupancy model: any FORBID owner under the new footprint refuses the reshape
            rk = [f"pt:rank:{k}" for k in (t.get("relay_rank_sites") or {}) if k.startswith((f"u_lpad_{bn[:-2] if bn.endswith('_i') else bn}.", f"u_lpad_{bn}."))]
            hits = _core_move_hits(occ, ctx, h["inst"], nb, rk, skip)
            bad = [(o, n) for o, n in hits.most_common()]
        else:
            bad = [p for p in _plan_points(t, h["inst"]) if nb[0] - 0.5 < p[1] < nb[2] + 0.5 and nb[1] - 0.5 < p[2] < nb[3] + 0.5
                   and not p[0].startswith(("tap:" + h["inst"], "reg:bus:" + bn))]
        if bad:
            log.append(dict(rule="COL-RESHAPE", core=h["inst"], result="KEPT", why=f"{len(bad)} planned points / owners under the new footprint", first=bad[:4]))
            continue
        # the q / clk column is centred on the face span: everything on it moves by (dx, dy of the centres)
        dx, dy = nx - x0, (ny + nh / 2) - cy
        h["origin_um"], h["outline_um"] = [nx, ny], [round(width, 3), nh]
        h["note"] = (h.get("note") or "") + f" | C-STREET-COL col_reshape 11-29: {w0:g}x{h0:g} -> {width:g}x{nh:g} um {anchor}-anchored (same area); new master UNSIGNED until its kit signs off"
        bd["rect_um"] = [nx, ny, round(nx + width, 3), round(ny + nh, 3)]
        bd["shape"] = dict(outline_um=[round(width, 3), nh], anchor=f"{face}:{anchor}", source="street_lanes col_reshape")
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
        log.append(dict(rule="COL-RESHAPE", core=h["inst"], result="MOVED", band=bn, anchor=anchor, old=[x0, y0, w0, h0], new=[nx, ny, width, nh],
                        dx_um=round(dx, 3), dy_um=round(dy, 3), chains=nst, rank_lines=nrk,
                        closed=[round(nx - CO.HALO, 3), round(ny - CO.HALO, 3), round(nx + width + CO.HALO, 3), round(ny + nh + CO.HALO, 3)]))
    return out


def col_abut(t, face, strip, log, legs=(), occ=None, ctx=None, skip=()):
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
        if occ is not None:          # on the occupancy model: the new footprint and the strip the move closes
            bn_ = next((bn for bn, bd in bands.items() if isinstance(bd, dict) and bd.get("hard_core") == h["inst"]), None)
            rk = [f"pt:rank:{k}" for k in (t.get("relay_rank_sites") or {}) if bn_ and k.startswith(f"u_lpad_{bn_[:-2] if bn_.endswith('_i') else bn_}.")]
            hits = _core_move_hits(occ, ctx, h["inst"], (nb[0], nb[1], W, nb[3]), rk, skip)
            bad = [(o, n) for o, n in hits.most_common()]
        else:
            bad = [p for p in _plan_points(t, h["inst"]) if nb[0] - 0.5 < p[1] < nb[2] + 0.5 and nb[1] - 0.5 < p[2] < nb[3] + 0.5]
        if bad:
            log.append(dict(rule="COL-ABUT", core=h["inst"], result="KEPT", why=f"{len(bad)} planned points / owners under the new footprint",
                            first=bad[:4]))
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
            txt = LF._rtl(a.bound_rtl, tn, t)
            if txt is None:
                raise SystemExit(f"street_lanes fix --landface: no bound RTL for {tn} in {a.bound_rtl}")
            lo = LF.fix_type(raw, tn, t, txt, die_dir, repo, log)
            LF.merge_ops(ops, lo)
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
    cf.add_argument("--orders", help=f"comma list of packing orders to try (default {','.join(COL_ORDERS)})")
    cf.add_argument("--moves", help="comma list of core-move variants: none, abut:stack, abut:face, no-abut:stack, no-abut:face, abut:none (default all)")
    cf.add_argument("--jobs", type=int, default=1, help="types run in this many processes")
    ca = sub.add_parser("colaudit"); ca.add_argument("plan"); ca.add_argument("--types", required=True); ca.add_argument("--base"); ca.add_argument("--out")
    cg = sub.add_parser("colgrow"); cg.add_argument("plan"); cg.add_argument("--types", required=True); cg.add_argument("--out")
    cg.add_argument("--steps", help="comma list of E growths in um (default 8.64,21.6,43.2,86.4,129.6)"); cg.add_argument("--order", default="is")
    cg.add_argument("--col-v", type=float, default=1.3)
    cs = sub.add_parser("colslots"); cs.add_argument("plan"); cs.add_argument("--types", required=True); cs.add_argument("--out")
    for c_ in (cf, ca, cg, cs):
        c_.add_argument("--pins-dir", action="append", help="plan_of_record directory the hard_cores pins_file paths resolve in (repeatable)")
        c_.add_argument("--bound-rtl", action="append", help="directory with <type>.sv bound RTL: bit-exact leaf -> core-pin legs (repeatable)")
    a = ap.parse_args(argv)
    return dict(check=cmd_check, fix=cmd_fix, colcheck=cmd_colcheck, colfix=cmd_colfix, colaudit=cmd_colaudit, colgrow=cmd_colgrow, colslots=cmd_colslots)[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
