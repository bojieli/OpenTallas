#!/usr/bin/env python3
"""Structured die clock (lane CLOCK, owner decision 5 2026-10-24: industry multi-source CTS).

A die plan's partitions each publish clock tap ports (schema.tap_grid R4 grid + early core taps).  This tool builds the
die-level distribution from the die clock root to EVERY tap port, balanced by construction:

    die_clock.py run    PLAN --out DIR [--leaf-um 1000] [--rep-um 450] [--core-early off|pad]   # build+sta+report
    die_clock.py build  PLAN --out DIR [--leaf-um 1000] [--rep-um 450] [--core-early off|pad]
    die_clock.py sta    DIR [--corner TT --corner FF] [--libdir D]     # OpenSTA on ctree.v + ctree.spef (light)
    die_clock.py report DIR --plan PLAN                                 # pair skew, CPPR, spine_<corner>.json, clock pulse (exit 1 = FAIL)
    die_clock.py render DIR --plan PLAN                                 # tree + taps + keep-outs PNG

Structure (all die-level cells are BUFx24, all wires on M8 (horizontal) / M9 (vertical) with a 2W2S NDR + shields):
  * trunk: the plan's spine root (clock entry, clock.spine.root_um) -> the die centre: common to every tap.
  * H-tree: binary bisection of the die outline (axis per level from the regular bisection, longer axis first, so
    every leg of a level runs on the same layer).  On the top AWARE_LEVELS levels a split may move up to +-window of
    the region extent onto a partition edge when that cuts less related-pair weight (seam launch/capture taps by bits,
    neighbouring taps of one partition): seam neighbours stay on one branch (decision 5 (f)).  Each level has one cut
    count n (escalated until every legalised segment <= 1.15 rep_um) and ONE padded segment length (the level's
    longest), so every leg of a level is electrically identical.  Branches without taps are pruned to a DUMMY first
    stage (first segment + a buffer input), so every node buffer drives the identical load.
  * leaves: regions <= leaf_um.  The leaf buffer drives F tap drivers clustered at the leaf (F = the largest tap count
    of any leaf; leaves with fewer taps get dummy drivers), so every leaf buffer sees the identical load.
  * last mile: every tap driver feeds its tap through a chain padded to the SAME length on each layer: x on M8 padded
    to Lx = the die-wide max |dx| (leaf -> tap), y on M9 padded to Ly, cut into equal repeated segments.  Padding is
    wire length (serpentine in the die route), never cell delay, so the balance holds at every corner.
  * legalisation: no die buffer on a hard core / PHY macro (keep-outs): a buffer that lands on one slides along its
    leg (or sideways with a stub) to the nearest free site; every segment of the same (level, index) is then padded to
    the longest one, so the balance survives.
  Every root -> tap path therefore has the identical sequence of cells, wire lengths per layer and loads: nominal
  tap skew is zero by construction at every corner; STA on the exact RC (ctree.spef) measures the residue.
  Core-latency contract (CP2): a core tap (clk_c<k>, early_ps = core insertion - common latency) is delivered early by
  removing padded wire from its last-mile chain (--core-early pad); --core-early off delivers it on time (trial dies
  with budget stand-ins, whose core-tap flops carry no core insertion).

Outputs (DIR): ctree.v (module die_ctree: input root, outputs t_<inst>__<port>), ctree.spef (exact ladder RC of every
net, NDR M8/M9 + via stacks), place.json (every cell xy), tree.json (nodes, taps, cell path per tap), sta_<C>.tcl.
`report`: per corner insertion, tap skew, related pair skew of every seam (launch tap = nearest src-part tap to each
pin, capture tap = nearest dst-part tap: the stand-in / kit nearest-tap rule) and of neighbouring taps inside a
partition, CPPR from the lowest common tree node with a flat OCV derate on the uncommon path (INFO), and die_sta.py
spine files spine_<C>.json (per tap source latency offsets).  Gate (decision 5): related pair skew <= 80 ps at TT and
FF; design target <= 20 ps.
"""
import argparse
import bisect
import json
import math
import os
import re
import subprocess
import sys
import time
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import clock_pulse  # noqa: E402
import schema as S  # noqa: E402

BUF = "BUFx24_ASAP7_75t_R"
# DIECLK 12-06 (QC r002p: the all-BUFx24 tree lost the clock pulse: 57162 of 57162 taps with a nonpositive low width,
# max-slew violations to 4366 ps).  Opt-in electrical form, default off = byte-identical trees:
#   --cell inv       every tree cell is CLK_INV, so the rise/fall delay difference alternates sign stage by stage instead
#                    of accumulating (measured 20-stage chains: BUFx24 fall - rise +2.65 ps TT per cell, CKINVDCx20 pair
#                    0.05 ps).  Polarity by construction: a root inverter is added when the standard root -> tap cell count
#                    is odd, balance delay stages come in pairs, and a tap whose own count is still odd (an extra hop
#                    repeater) gets a non-inverting last driver.
#   --max-fanout N   no net drives more than N cell pins: a leaf with more tap drivers gets a balanced sub-driver tree
#                    (the same depth and fanout at every leaf, dummy pins fill each net), instead of one net with every
#                    tap driver of the leaf on it (QC: 601 pins on one BUFx24).
#   --hop-bays       every hop longer than 1.15 rep_um is cut into equal pieces with repeaters, also on a multi-branch
#                    net and also where no free site exists (a keep-out: the repeater is recorded as a BAY the partition
#                    must provide, tree.json meta.hop_bays), so no wire segment is left to violate max slew.
CLK_INV = "CKINVDCx20_ASAP7_75t_R"
CLK_INV_CIN_FF = 11.95                  # CKINVDCx20 A pin (TT lib)
CELL_MODE = "buf"
BUF_CIN_FF = 2.35                       # BUFx24 A pin (TT lib)
TAP_LOAD_FF = 3.0                       # partition tap port load (the partition's first tap buffer, ASSUMED)
PERIOD_PS = 833.000
GATE_PS = 80.0                          # decision 5: related pair skew <= 80 ps (TT, FF)
TARGET_PS = 20.0                        # design window
OCV = (0.03, 0.05)                      # INFO derates on the uncommon clock path
# ASAP7 setRC.tcl (kohm / fF per um); clock NDR 2W2S: R / 2, C x 1.1 (die_trial.py, hbm_arch clock_htree.py)
LAYER_RC = {"M8": (8.44765e-3, 1.03962e-1), "M9": (8.89556e-3, 9.28446e-2)}
NDR_R, NDR_C = 0.5, 1.1
# --ndr 4w (DIECLK-TOPO 10-25): every die-tree segment on the 4W NDR (R / 4, C x 1.3), not only hops > WIDE_UM.  The
# head-die tree (17.5 mm, root->leaf ~16-24 mm, ~60 BUFx24 stages at 2W) is wire-RC bound: the early/late arrival gap
# per pin is the liberty rise_capacitance_range (2.01..2.61 fF on BUFx24 A) times the upstream R of every stage, so it
# grows with stage R and stage count; 4W halves the per-stage R and cuts the wire delay per um ~28 %.
NDR_MODE = "2w"
# --wide-levels N: the top N H-tree levels (and the trunk) on an 8W NDR (R / 8, C x 1.6, ASSUMED by extrapolating
# 2W2S R/2 C*1.1 and 4W R/4 C*1.3).  The early/late gap a seam pair sees is ~ the input-cap range of every stage
# times the wire R upstream of it, summed over its UNCOMMON path; for pairs that split at the top levels that is
# dominated by the long top legs (head die: L1-L4 ~ 13.6 of ~19 mm), so widening only those few legs (2+4+8+16
# wires) removes most of it for negligible M8/M9 tracks.
WIDE_LEVELS = 0
PAD_CAP_UM = 440.0                      # balance pads fill segments up to this length before any goes wide
SNAKE_UM = 440.0                        # a pad beyond the segment cap becomes delay stages: BUF + SNAKE_UM wire each
WIDE_UM = 520.0                         # longer segments use the 4W NDR
VIA_KOHM = {"M8": 0.0172 * 3 + 0.0118 * 2 + 0.0082 * 2, "M9": 0.0172 * 3 + 0.0118 * 2 + 0.0082 * 2 + 0.0063}
# --thick (S81 12-25): the die tree on M12 / M13, where die_stack13_grt.py routes the die clock.  Length keys stay M8 (x, now
# M12) and M9 (y, now M13).  Balance: a pad is ps, not um: below one delay stage a longer wire, else BUFx24 stages with a
# short 2W M9 detour at the driver ("MS").  A long M12 / M13 detour costs 1 um for 0.08 ps (64 m in one pass on S81).
THICK = False
THICK_PS_UM = 0.067                      # wire delay of M12 / M13 beyond the first stage, mean of TT and FF
SNAKE_TAB = ((2.0, 19.8), (50.0, 23.35), (100.0, 28.3), (200.0, 41.6), (300.0, 58.7), (400.0, 78.95), (450.0, 89.8))
#                                          BUFx24 + um of 2W M9: ps of one stage, OpenSTA chain, mean of TT and FF
TAP_TRACKS = (1.08, 1.80, 2.52)          # M12 tracks from a power stripe centre (y = 2.16 + 4.32 k): 3 of the 4, one left for reset
VIA_KOHM["MS"] = VIA_KOHM["M9"]
LADDER_UM = 50.0                        # pi-section length of the RC ladder
STUB_UM = 4.32                          # leaf buffer -> clustered tap driver stub
STEP_UM = 2.16                          # legalisation search step
SPLIT_WINDOW = 0.25                     # a split may move +-25 % of the region extent to a partition edge
AWARE_LEVELS = 4                        # partition-aware splits on the top levels (largest uncommon latency)
INTRA_W = 256                           # split weight of two neighbouring taps of one partition (seam pairs: bits)
CORRIDOR_WINDOW = 0.25                  # a node may move +-25 % of its region extent along its incoming leg
CORRIDOR_STEP_UM = 17.28
MAX_SEG_X = 1.15                        # a legalised segment may reach 1.15 x rep_um, else the level gets a repeater more
SIDE_MAX_UM = 1500.0


def net_leg_level(T, n):
    """H-tree leg level a net belongs to: a node at level l drives leg l+1, a repeater of leg l drives leg l, the
    root port / trunk repeaters (level None) are the trunk (0).  Leaf/last-mile nets return a large level."""
    drv = n["drv"]
    if drv.startswith("port:"):
        return 0
    c = T.cells.get(drv) or {}
    lv = c.get("level")
    if c.get("kind") == "node":
        return (lv or 0) + 1
    if c.get("kind") == "rep":
        return 0 if lv is None else lv
    return 99


def layer_rc(layer, length_um=0.0, leg_level=99):
    """NDR wire RC per um; a segment longer than WIDE_UM (a legalised hop over a macro, or a balance pad) gets the
    wide NDR (4W: R / 4, C x 1.3) so its slew stays inside the 320-ps limit."""
    if THICK:
        import stack13
        return (LAYER_RC["M9"][0] * NDR_R, LAYER_RC["M9"][1] * NDR_C) if layer == "MS" else tuple(map(float, stack13.THICK_RC))
    r, c = LAYER_RC[layer]
    if WIDE_LEVELS > 0 and leg_level <= WIDE_LEVELS:
        return r * 0.125, c * 1.6
    if NDR_MODE == "4w" or length_um > WIDE_UM:
        return r * 0.25, c * 1.3
    return r * NDR_R, c * NDR_C


def sv(s):
    return re.sub(r"[^A-Za-z0-9_]", "_", s)


# ------------------------------------------------------------------------------------------------------------ inputs
def plan_taps(P):
    """[(part, port, x_die, y_die, early_ps)]: every partition clock tap exactly as the kits / stand-ins see it."""
    import gen_phys
    out = []
    by_type = {}
    for n, p in sorted(P.parts.items()):
        tn = p["type"]
        if tn not in by_type:
            t = P.types[tn]
            if S.bare_hard_single_tap(t):
                # A hard macro terminal is fixed by its physical view, rather
                # than a proposed standard-cell buffer location.
                xy = t.get("clock", {}).get("tap_um")
                if not isinstance(xy, (list, tuple)) or len(xy) != 2:
                    raise ValueError(f"hard type {tn} requires an explicit clock.tap_um")
                x, y = map(float, xy)
                w, h = map(float, t["outline_um"])
                if not (math.isfinite(x) and math.isfinite(y) and 0 <= x <= w and 0 <= y <= h):
                    raise ValueError(f"hard type {tn} has an invalid clock.tap_um: {xy}")
                by_type[tn] = [("clk", x, y, 0.0)]
            else:
                # arm D (plan clock.htree): ONE feed pin per region, no early core taps (the pad chains absorb the offsets)
                early = ({} if gen_phys.htree_feed_pin(P, tn) else
                         {nm: S.core_tap_early_ps(P, tp, 'TT', P.types[tn]) for nm, _, _, tp in S.core_taps(P, tn)})
                by_type[tn] = [(port, x, y, float(early.get(port, 0.0))) for port, x, y in gen_phys.die_clock_pins(P, tn)]
        for port, x, y, early_ps in by_type[tn]:
            X, Y = P.to_die(n, (x, y))
            out.append((n, port, round(X, 3), round(Y, 3), early_ps))
    return out


def plan_tap_early(P):
    """{(part, port): {"TT": ps, "FF": ps}}: how early each core tap must arrive at each sign-off corner (schema
    core_tap_early_ps per corner: core insertion - die common latency at THAT corner; CORELAT 10-25)."""
    import gen_phys
    out = {}
    by_type = {}
    for n, p in sorted(P.parts.items()):
        tn = p["type"]
        if tn not in by_type:
            by_type[tn] = {} if gen_phys.htree_feed_pin(P, tn) else {
                port: {c: S.core_tap_early_ps(P, tp, c, P.types[tn]) for c in ("TT", "FF")}
                for port, _, _, tp in S.core_taps(P, tn)}
        for port, e in by_type[tn].items():
            out[(n, port)] = e
    return out


def tap_early(t, corner):
    """a tree tap's early shift at a corner (trees built before CORELAT carry the TT number only)."""
    return float((t.get("early_corner_ps") or {}).get(corner, t["early_ps"]))


def keepouts(P):
    """die-frame rects no die buffer may sit on: every hard core / ROM macro of every partition + die PHY macros."""
    out = []
    for n, p in P.parts.items():
        t = P.types[p["type"]]
        for i, rect in enumerate(t.get("clock", {}).get("keepouts_um", [])):
            corners = [P.to_die(n, (x, y)) for x in (rect[0], rect[2]) for y in (rect[1], rect[3])]
            out.append((min(x for x, y in corners), min(y for x, y in corners),
                        max(x for x, y in corners), max(y for x, y in corners), f"{n}/clock_keepout_{i}"))
        for hc in t.get("hard_cores", []) or []:
            (x0, y0), (w, h) = hc["origin_um"], hc["outline_um"]
            a, b = P.to_die(n, (x0, y0)), P.to_die(n, (x0 + w, y0 + h))
            out.append((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]), f"{n}/{hc['inst']}"))
    for io in P.die.get("io", []) or []:
        if io.get("rect_um") and io.get("kind", "") in ("phy_macro", "phy", "serdes", "hbm_phy"):
            x0, y0, x1, y1 = io["rect_um"]
            out.append((x0, y0, x1, y1, f"io/{io.get('name')}"))
    out.extend(face_pin_keepouts(P))
    return out


def face_pin_keepouts(P):
    """HEAD-PLAN-R4 11-17 (FABLE-CLOSURE lever 7, hd_mesh 7-net residual): the reserved-site carve as a GENERATOR rule.
    Opt-in die.clock.face_pin_keepout_um = d > 0: every face bus window of every partition (buses[].face + window_um) is a
    keepout strip of depth d inward from that face, so no die clock cell is sited over a partition's signal face pins
    (hd_mesh north coll_oa33..37/321..325 sat inside two die clock-cell reservations).  Default 0 = no rect, trees unchanged."""
    d = float((P.die.get("clock", {}) or {}).get("face_pin_keepout_um", 0) or 0)
    if d <= 0:
        return []
    out = []
    for n, p in P.parts.items():
        t = P.types[p["type"]]
        W, H = t["outline_um"]
        for b in t.get("buses", []) or []:
            f, win = b.get("face"), b.get("window_um")
            if f not in ("N", "S", "E", "W") or not win or len(win) != 2:
                continue
            lo, hi = min(win), max(win)
            r = {"N": (lo, H - d, hi, H), "S": (lo, 0.0, hi, d), "E": (W - d, lo, W, hi), "W": (0.0, lo, d, hi)}[f]
            corners = [P.to_die(n, (x, y)) for x in (r[0], r[2]) for y in (r[1], r[3])]
            out.append((min(x for x, y in corners), min(y for x, y in corners),
                        max(x for x, y in corners), max(y for x, y in corners), f"{n}/face_pins/{b.get('name')}"))
    return out


class KeepIndex:
    def __init__(self, rects, bucket=500.0, die=None):
        self.b = bucket
        self.die = die
        self.g = defaultdict(list)
        for r in rects:
            for i in range(int(r[0] // bucket), int(r[2] // bucket) + 1):
                for j in range(int(r[1] // bucket), int(r[3] // bucket) + 1):
                    self.g[(i, j)].append(r)

    def hit(self, x, y, m=0.5):
        if self.die and not (1.0 <= x <= self.die[0] - 1.0 and 1.0 <= y <= self.die[1] - 1.0):
            return (0, 0, 0, 0, "outside die")
        for r in self.g.get((int(x // self.b), int(y // self.b)), ()):
            if r[0] - m <= x <= r[2] + m and r[1] - m <= y <= r[3] + m:
                return r
        return None


# ------------------------------------------------------------------------------------------------------------- build
class Tree:
    """cells {name: dict(x, y, kind, level)}; nets [dict(name, drv, branches[(length_um, layer, load, geo_um)])];
    a branch load is a cell name (its A pin) or 'port:<name>'."""

    def __init__(self):
        self.cells, self.nets, self.ports = {}, [], []

    def cell(self, name, x, y, kind, level=None):
        self.cells[name] = dict(x=round(x, 3), y=round(y, 3), kind=kind, level=level)
        return name


def _leg_points(a, b, n):
    """n equal cuts of the straight leg a -> b: the n points after a (the last is b)."""
    return [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(1, n + 1)]


def _slide(pt, a, b, K, fixed=False):
    """legal site for a buffer planned at pt on leg a -> b: pt if free, else the nearest free point along the leg, else
    sideways (stub).  -> (x, y, side_um)."""
    if K is None or not K.hit(*pt):
        return pt[0], pt[1], 0.0
    horiz = abs(b[0] - a[0]) >= abs(b[1] - a[1])
    lo = (min(a[0], b[0]), max(a[0], b[0])) if horiz else (min(a[1], b[1]), max(a[1], b[1]))
    for k in range(1, 100000):
        d = k * STEP_UM
        if d > lo[1] - lo[0] and d > SIDE_MAX_UM:
            break
        for s in (d, -d):
            if not fixed:
                q = (pt[0] + s, pt[1]) if horiz else (pt[0], pt[1] + s)
                if lo[0] <= (q[0] if horiz else q[1]) <= lo[1] and not K.hit(*q):
                    return q[0], q[1], 0.0
            if d <= SIDE_MAX_UM:
                q = (pt[0], pt[1] + s) if horiz else (pt[0] + s, pt[1])
                if not K.hit(*q):
                    return q[0], q[1], d
    # A wide macro may cover the entire incoming leg and SIDE_MAX_UM. Never silently
    # put a buffer back at its blocked starting point. Search obstacle edges for the
    # nearest legal channel; the caller accounts for the detour in the wire RC.
    rects = {tuple(r) for rs in K.g.values() for r in rs}
    xs, ys = {pt[0]}, {pt[1]}
    for r in rects:
        xs.update((r[0] - 1.0, r[2] + 1.0))
        ys.update((r[1] - 1.0, r[3] + 1.0))
    if K.die:
        xs = {min(max(x, 1.0), K.die[0] - 1.0) for x in xs}
        ys = {min(max(y, 1.0), K.die[1] - 1.0) for y in ys}
    # Axial candidates normally suffice; cross products also handle overlapping walls.
    candidates = {(x, pt[1]) for x in xs} | {(pt[0], y) for y in ys}
    legal = [q for q in candidates if not K.hit(*q)]
    if not legal:
        legal = [(x, y) for x in xs for y in ys if not K.hit(x, y)]
    if not legal:
        raise ValueError(f"no legal clock buffer site near {pt}; macro/PHY keepouts cover the die")
    q = min(legal, key=lambda q: (abs(q[0] - pt[0]) + abs(q[1] - pt[1]), q))
    side = abs(q[1] - pt[1]) if horiz else abs(q[0] - pt[0])
    return q[0], q[1], side


def split_pairs(P, taps):
    """[(tap index a, tap index b, weight)]: related tap pairs the H-tree should keep on one branch (decision 5 (f)):
    every seam's launch / capture tap pair weighted by its bits, neighbouring taps of one partition by INTRA_W."""
    tb = defaultdict(list)
    for k, t in enumerate(taps):
        tb[t[0]].append(dict(port=k, xy=[t[2], t[3]]))
    out = [(a, b, w) for (a, b, _), w in seam_pairs(P, tb).items()]
    out += [(a, b, INTRA_W) for a, b, _ in intra_pairs(tb, float(P.budgets.get("tap_pitch_um", 400.0)))]
    return out


def choose_split(lo, hi, ax, coords, pairs, edges, window):
    """split coordinate of region [lo, hi) on axis ax: the candidate (region midpoint or a partition edge within
    +-window x extent of it) cutting the least pair weight; ties -> nearest the midpoint.  -> (s, cut weight)."""
    mid = (lo + hi) / 2
    span = window * (hi - lo)
    cands = sorted({mid} | {e for e in edges if mid - span <= e <= mid + span and lo < e < hi})
    ev = []
    for a, b, w in pairs:
        ca, cb = coords[a], coords[b]
        if ca == cb:
            continue
        ev.append((min(ca, cb), max(ca, cb), w))
    best = None
    for c in cands:                                   # pair cut iff min < c <= max (a tap at c goes right)
        cost = sum(w for u, v, w in ev if u < c <= v)
        key = (cost, abs(c - mid))
        if best is None or key < best[0]:
            best = (key, c)
    return best[1], best[0][0]


def phy_domains(P):
    """Only explicit PHY supply domains block die clock wires, not ordinary hard macros."""
    return [(tuple(d['rect_um']), d['name']) for d in (P.die.get('pg', {}) or {}).get('domains', [])]


def route_domain_tree(T, tree, P, clear_um=8.64, rep_um=450.0):
    """Route physical clock branches around full PHY PG domains; keep fixed tap interfaces.

    Mixed M8/M9 legs are retained in each net's routes for SPEF, rendering and
    subsequent STA balance. New legal repeaters become real netlist cells.
    """
    import clock_corridor as C
    domains = phy_domains(P)
    if not domains:
        tree['meta']['domain_corridors'] = dict(domains=0, changed_edges=0, repeaters=0)
        return
    boxes = [(x0-clear_um,y0-clear_um,x1+clear_um,y1+clear_um) for (x0,y0,x1,y1),_ in domains]
    taps = {'port:'+t['port']:tuple(t['xy']) for t in tree['taps']}
    taps['port:root'] = tuple(tree['meta']['root_um'])
    blocked = [(p,xy) for p,xy in taps.items() if any(C.inside(xy,r) for r in boxes)]
    if blocked:
        raise ValueError(f'fixed clock ports inside PHY PG clearance: {blocked[:12]}')
    keep = keepouts(P)+[(*r,'PG/'+name) for (r,name) in zip(boxes,[n for _,n in domains])]
    K = KeepIndex(keep,die=(P.W,P.H))
    for name,c in T.cells.items():
        if K.hit(c['x'],c['y']):
            x,y,_ = _slide((c['x'],c['y']),(c['x'],c['y']),(c['x'],c['y']),K)
            c.update(x=round(x,3),y=round(y,3))
    def xy(name):
        return taps[name] if name.startswith('port:') else (T.cells[name]['x'],T.cells[name]['y'])
    def length(route):
        return sum(abs(a[0]-b[0])+abs(a[1]-b[1]) for a,b in zip(route,route[1:]))
    changed=0; added=0; extra_um=0.; remap={}; result=[]
    for old in T.nets:
        net=dict(old,branches=[],routes=[])
        additions=[]
        for bi,(L,layer,load,geo) in enumerate(old['branches']):
            a,b=xy(old['drv']),xy(load)
            path=C.route(a,b,boxes,(P.W,P.H))
            plen=length(path)
            extra_um+=max(0.,plen-geo)
            if plen>geo+1e-6: changed+=1
            mids=[]
            for pa,pb in zip(path,path[1:]):
                n=max(1,math.ceil((abs(pa[0]-pb[0])+abs(pa[1]-pb[1]))/rep_um-1e-9))
                for q in _leg_points(pa,pb,n):
                    if abs(q[0]-b[0])+abs(q[1]-b[1])<1e-6: continue
                    x,y,_=_slide(q,pa,pb,K)
                    q=(round(x,3),round(y,3))
                    if abs(q[0]-a[0])+abs(q[1]-a[1])<1 or (mids and q==mids[-1]): continue
                    if q!=b: mids.append(q)
            cells=[]
            for q in mids:
                name=T.cell(f'ncr{added}',*q,'corridor',None);added+=1;cells.append(name)
            chain=cells+[load];prev=old['drv'];targets=[]
            for j,dst in enumerate(chain):
                route=C.route(xy(prev),xy(dst),boxes,(P.W,P.H))
                g=length(route)
                lay='M8' if len(route)<2 or route[-1][1]==route[-2][1] else 'M9'
                branch=(max(1e-3,g)+max(0.,L-geo) if j==0 else max(1e-3,g),lay,dst,g)
                if j==0:
                    net['branches'].append(branch);net['routes'].append(route)
                    targets.append([old['name'],len(net['branches'])-1])
                else:
                    nn=old['name'] if dst.startswith('port:') else f'w_{cells[j-1]}'
                    additions.append(dict(name=nn,drv=prev,branches=[branch],routes=[route]))
                    targets.append([nn,0])
                prev=dst
            if cells and load.startswith('port:'):
                # Port name must remain on its last physical hop.
                net['name']=f"w_pre_{old['name']}"
                targets[0][0]=net['name']
            remap[(old['name'],bi)]=targets
        result.append(net);result.extend(additions)
    T.nets=result
    for t in tree['taps']:
        t['pad_nets']=[r for target in t['pad_nets'] for r in remap.get(tuple(target),[target])]
    for nd in tree['nodes'].values():
        for _,targets in nd.get('kids',[]):
            targets[:]=[r for target in targets for r in remap.get(tuple(target),[target])]
    parent={ld:n['drv'] for n in T.nets for _,_,ld,_ in n['branches']}
    def path_to(load):
        path=[];seen=set();p=load
        while p!='port:root':
            if p in seen or p not in parent: raise ValueError(f'broken clock corridor ancestry at {p}')
            seen.add(p)
            if not p.startswith('port:'):path.append(p)
            p=parent[p]
        return list(reversed(path))
    for t in tree['taps']:t['path']=path_to('port:'+t['port'])
    for name,nd in tree['nodes'].items():
        nd['path']=path_to(name);nd['xy']=list(xy(name))
    bad_cells=[n for n,c in T.cells.items() if any(C.inside((c['x'],c['y']),r) for r in boxes)]
    bad_wires=[n['name'] for n in T.nets for route in n['routes'] for a,b in zip(route,route[1:])
               if any(C.intersects(a,b,r) for r in boxes)]
    if bad_cells or bad_wires:raise ValueError(f'PG corridor invariant failed: cells {bad_cells[:5]} wires {bad_wires[:5]}')
    tree['meta'].update(cells=len(T.cells),wire_um=round(sum(L for n in T.nets for L,*_ in n['branches']),1))
    tree['meta']['domain_corridors']=dict(domains=len(domains),clear_um=clear_um,changed_edges=changed,
        extra_physical_um=round(extra_um,3),repeaters=added,cell_violations=0,wire_violations=0,
        max_physical_hop_um=round(max(g for n in T.nets for *_,g in n['branches']),3))


def block_node_parts(P, taps, prefixes):
    """{partition: its taps} for every partition whose type name starts with one of the prefixes and has >= 2 taps."""
    prefixes = tuple(x for x in prefixes or () if x)
    by = defaultdict(list)
    for t in taps:
        if prefixes and P.parts[t[0]]["type"].startswith(prefixes):
            by[t[0]].append(t)
    return {n: v for n, v in by.items() if len(v) > 1}


def tree_reach_um(T, top):
    """longest wire way from cell `top` down to a tap: the balance brings the other taps to it"""
    out, far, todo = {n["drv"]: n["branches"] for n in T.nets}, 0.0, [(top, 0.0)]
    while todo:
        c, um = todo.pop()
        if c.startswith("port:"):
            far = max(far, um)
        todo += [(ld, um + L) for L, _, ld, _ in out.get(c, [])]
    return far


def free_node(c, pts, K, W, H):
    """c when a cell may stand there, else the free place with the shortest way to its farthest tap (ties: nearest to c)"""
    wall = K.hit(*c)
    if not wall:
        return c
    u, v = [x + y for x, y in pts], [x - y for x, y in pts]
    u0, u1, v0, v1 = min(u), max(u), min(v), max(v)
    n = 200
    xs, ys = {W * i / n for i in range(n + 1)}, {H * i / n for i in range(n + 1)}
    for r in {tuple(r) for rs in K.g.values() for r in rs}:
        xs |= {r[0] - 1.0, r[2] + 1.0}
        ys |= {r[1] - 1.0, r[3] + 1.0}
    best = None
    for x in xs:
        for y in ys:
            key = (max(u1 - x - y, x + y - u0, v1 - x + y, x - y - v0), abs(x - c[0]) + abs(y - c[1]), x, y)
            if (best is None or key < best) and not K.hit(x, y):
                best = key
    if best is None:
        raise ValueError(f"no free place for the clock node: {wall[4] if len(wall) > 4 else wall} covers the area")
    return best[2], best[3]


def check_hops(T, limit_um):
    """--hop-bays promises that no wire is longer than the hop limit, whatever made the wire: stop with its name otherwise"""
    geo, drv, load = max((g, n["drv"], ld) for n in T.nets for _, _, ld, g in n["branches"])
    if geo > limit_um + 1e-6:
        raise ValueError(f"hop of {geo:.1f} um from {drv} to {load} is longer than the limit of {limit_um:.1f} um")


def graft_block(P, T, tree, part, taps, leaf_um, rep_um, keep, K, idx, hop_bays=False):
    """one common node for all taps of `part`: a balanced tree of its own from the middle of its taps (free_node when a macro is there), fed by
    one branch off the die tree.  The branch leaves the DEEPEST die tree node from which feed + block tree is not longer than the way
    to that node's ordinary taps, so the shared part of the clock stays as long as it can; pad_step pads the rest on the feed."""
    import copy
    x0, y0, x1, y1 = P.rect(part)
    Q = copy.copy(P)
    Q.W, Q.H, Q.ports = x1 - x0, y1 - y0, {}
    Q.parts = {part: P.parts[part]}
    Q.rect = lambda n: (0.0, 0.0, x1 - x0, y1 - y0)
    Q.clock = dict(spine=dict(root_um=[(x1 - x0) / 2, (y1 - y0) / 2]))
    near = [(r[0] - x0, r[1] - y0, r[2] - x0, r[3] - y0) + tuple(r[4:]) for r in keep
            if r[0] < x1 and r[2] > x0 and r[1] < y1 and r[3] > y0]
    try:
        B, sub = build(Q, leaf_um, rep_um, "off", taps=[(t[0], t[1], t[2] - x0, t[3] - y0, 0.0) for t in taps], keep=near,
                       hop_bays=hop_bays, frame_y=y0, free_centre=True)
    except ValueError as e:
        raise ValueError(f"block {part} ({P.parts[part]['type']}): {e}") from e
    pre = f"b{idx}_"
    ports = {f"{t['port']}" for t in sub["taps"]}
    nm = lambda c: c if c.startswith("port:") else pre + c
    nn = lambda n: n if n in ports else pre + n
    top = sub["root_node"]                                  # the block's common node
    below = tree_reach_um(B, top)
    cx, cy = B.cells[top]["x"] + x0, B.cells[top]["y"] + y0
    m = tree["meta"]
    down = {m["levels"]: sum(m["last_mile_pad_um"])}
    for lev in range(m["levels"], 0, -1):
        v = m["level_segments"][lev]
        down[lev - 1] = down[lev] + v["std_um"] * v["cuts"]
    best = None
    for name, n in tree["nodes"].items():
        if not n.get("path") or n.get("block"):
            continue
        d = abs(n["xy"][0] - cx) + abs(n["xy"][1] - cy)
        fits = d + below <= down[n["level"]]
        key = (0, -n["level"], d, name) if fits else (1, d + below - down[n["level"]], d, name)
        if best is None or key < best[0]:
            best = (key, name, d)
    _, host, dist = best
    hx, hy = T.cells[host]["x"], T.cells[host]["y"]
    drv = T.cell(f"{pre}fd", hx, hy, "blockfeed", None)
    next(n for n in T.nets if n["drv"] == host)["branches"].append((STUB_UM, "M8", drv, STUB_UM))
    chain, feed, prev, pc = [drv], [], drv, (hx, hy)
    corner = (cx, hy)
    legs = [(a, b) for a, b in (((hx, hy), corner), (corner, (cx, cy))) if abs(a[0] - b[0]) + abs(a[1] - b[1]) > 1e-6]
    pts = [(q, a, b) for a, b in legs for q in _leg_points(a, b, max(1, math.ceil((abs(a[0] - b[0]) + abs(a[1] - b[1])) / rep_um - 1e-9)))]
    bays = [[pre + n, x + x0, y + y0] for n, x, y in sub["meta"]["hop_bays"]["bay_list"]]
    for k, (q, a, b) in enumerate(pts[:-1]):
        x, y, side = (*q, 0.0) if hop_bays else _slide(q, a, b, K)
        c = T.cell(f"{pre}f{k}", x, y, "rep", None)
        if hop_bays and K.hit(x, y):                        # a repeater the partition below must give a bay (as --hop-bays)
            T.cells[c]["bay"] = True
            bays.append([c, round(x, 3), round(y, 3)])
        geo = abs(x - pc[0]) + abs(y - pc[1]) + side
        T.nets.append(dict(name=f"w_{prev}", drv=prev, branches=[(max(geo, 1.0), "M8" if a[1] == b[1] else "M9", c, geo)]))
        feed.append([f"w_{prev}", 0])
        chain.append(c)
        prev, pc = c, (x, y)
    geo = abs(cx - pc[0]) + abs(cy - pc[1])
    T.nets.append(dict(name=f"w_{prev}", drv=prev, branches=[(max(geo, 1.0), "M8" if abs(cx - pc[0]) > abs(cy - pc[1]) else "M9", pre + top, geo)]))
    feed.append([f"w_{prev}", 0])
    for c, v in B.cells.items():
        T.cells[pre + c] = dict(v, x=round(v["x"] + x0, 3), y=round(v["y"] + y0, 3))
    T.ports += [p for p in B.ports if p[0] == "output"]
    for n in B.nets:
        if n["drv"] != "port:root":
            T.nets.append(dict(n, name=nn(n["name"]), drv=nm(n["drv"]), branches=[(L, la, nm(ld), g) for L, la, ld, g in n["branches"]]))
    up = tree["nodes"][host]["path"] + chain
    for name, n in sub["nodes"].items():
        tree["nodes"][pre + name] = dict(n, block=part, level=n["level"], xy=[n["xy"][0] + x0, n["xy"][1] + y0],
                                         path=up + [pre + c for c in n["path"] or []],
                                         kids=[(pre + k, [[nn(w), bi] for w, bi in tg]) for k, tg in n["kids"]])
    tree["nodes"][host]["kids"] = list(tree["nodes"][host]["kids"]) + [(pre + sub["root_node"], feed)]
    lead = {t[1]: t[4] for t in taps}
    for t in sub["taps"]:
        tree["taps"].append(dict(t, early_ps=lead[t["tap"]], xy=[t["xy"][0] + x0, t["xy"][1] + y0], leaf=pre + t["leaf"], path=up + [pre + c for c in t["path"]],
                                 pad_nets=[[nn(w), bi] for w, bi in t["pad_nets"]]))
    hb = tree["meta"]["hop_bays"]
    hb.update(cells=hb["cells"] + sub["meta"]["hop_bays"]["cells"], bays=hb["bays"] + sub["meta"]["hop_bays"]["bays"] + len(bays) - len(sub["meta"]["hop_bays"]["bay_list"]),
              bay_list=(hb["bay_list"] + bays)[:2000])
    return dict(part=part, type=P.parts[part]["type"], node=pre + top, host=host, host_level=tree["nodes"][host]["level"],
                feed_um=round(dist, 1), block_um=round(below, 1), taps=len(taps))


def build(P, leaf_um=1000.0, rep_um=450.0, core_early="off", taps=None, keep=None, window=None, aware_levels=None,
          pad="sta", domain_corridors=False, domain_clear_um=8.64, leaf_pad=None, max_fanout=0, hop_bays=False,
          cell="buf", block_nodes=None, frame_y=0.0, free_centre=False):
    """free_centre (block trees only): the common node leaves a macro (free_node) and the tree starts there, without a trunk.  The die tree
    keeps its node in the middle of the taps: a moved node would make a new trunk from the clock entry (review of #1253)."""
    if block_nodes:
        if pad != "sta" or cell != "buf" or max_fanout or domain_corridors:
            raise ValueError("block_nodes needs pad=sta, cell=buf and no max_fanout / domain_corridors")
        taps = plan_taps(P) if taps is None else taps
        keep = list(keep if keep is not None else keepouts(P))
        blocks = block_node_parts(P, taps, block_nodes)
        bad = [t for v in blocks.values() for t in v if t[4]] if core_early != "off" else []
        if bad:
            raise ValueError(f"block_nodes: {bad[0][0]}/{bad[0][1]} is an early core tap")
        rest = [t for t in taps if t[0] not in blocks]
        if not rest:
            raise ValueError("block_nodes covers every tap: no die tree is left")
        T, tree = build(P, leaf_um, rep_um, core_early, taps=rest, keep=keep, window=window, aware_levels=aware_levels,
                        hop_bays=hop_bays)
        K = KeepIndex(keep, die=(float(P.W), float(P.H)))
        tree["meta"]["block_nodes"] = [graft_block(P, T, tree, n, v, leaf_um, rep_um, keep, K, i, hop_bays)
                                       for i, (n, v) in enumerate(sorted(blocks.items()))]
        if hop_bays:
            check_hops(T, MAX_SEG_X * rep_um)
        tree["meta"].update(taps=len(taps), cells=len(T.cells))
        return T, tree
    W, H = float(P.W), float(P.H)
    leaf_pad = leaf_pad or {}
    window = SPLIT_WINDOW if window is None else window
    aware_levels = AWARE_LEVELS if aware_levels is None else aware_levels
    taps = plan_taps(P) if taps is None else taps
    early_c = plan_tap_early(P) if core_early == "pad" else {}
    base_keep = list(keep if keep is not None else keepouts(P))
    if domain_corridors:
        base_keep += [(r[0]-domain_clear_um,r[1]-domain_clear_um,r[2]+domain_clear_um,r[3]+domain_clear_um,
                       'PG/'+n) for r,n in phy_domains(P)]
    K = KeepIndex(base_keep, die=(W, H))
    T = Tree()
    sp = P.clock.get("spine", {}) or {}
    root = tuple(sp.get("die_root_um") or sp.get("root_um") or (W / 2, H / 2))
    # --- level axes: the regular bisection's (longer axis first) -> every level has one leg layer
    levels = []
    w, h = W, H
    while max(w, h) > leaf_um:
        ax = 0 if w >= h else 1
        levels.append(ax)
        if ax == 0:
            w /= 2
        else:
            h /= 2
    D = len(levels)
    # --- partition-aware bisection: split near the midpoint, on a partition edge when that keeps related taps together
    pairs = split_pairs(P, taps)
    xs = [t[2] for t in taps]
    ys = [t[3] for t in taps]
    edges = ({r[0] for r in map(P.rect, P.parts)} | {r[2] for r in map(P.rect, P.parts)},
             {r[1] for r in map(P.rect, P.parts)} | {r[3] for r in map(P.rect, P.parts)})
    region = {(0, 0): (0.0, 0.0, W, H)}
    members = {(0, 0): list(range(len(taps)))}
    npairs = {(0, 0): pairs}
    cut_w = defaultdict(float)
    for lev in range(D):
        ax = levels[lev]
        co = xs if ax == 0 else ys
        for (l2, idx), reg in sorted(region.items()):
            if l2 != lev:
                continue
            lo, hi = (reg[0], reg[2]) if ax == 0 else (reg[1], reg[3])
            mem = members.get((lev, idx), [])
            pr = npairs.get((lev, idx), [])
            if mem and pr and lev < aware_levels:
                s_, cw = choose_split(lo, hi, ax, co, pr, edges[ax], window)
            elif mem and pr:
                s_, cw = choose_split(lo, hi, ax, co, pr, (), 0.0)
            else:
                s_, cw = (lo + hi) / 2, 0.0
            cut_w[lev] += cw
            a_ = (reg[0], reg[1], s_, reg[3]) if ax == 0 else (reg[0], reg[1], reg[2], s_)
            b_ = (s_, reg[1], reg[2], reg[3]) if ax == 0 else (reg[0], s_, reg[2], reg[3])
            for c, rr in ((0, a_), (1, b_)):
                region[(lev + 1, 2 * idx + c)] = rr
            side = {k: int(co[k] >= s_) for k in mem}
            for c in (0, 1):
                m = [k for k in mem if side[k] == c]
                if m:
                    members[(lev + 1, 2 * idx + c)] = m
            for c in (0, 1):
                pc = [q for q in pr if side.get(q[0]) == c and side.get(q[1]) == c]
                if pc:
                    npairs[(lev + 1, 2 * idx + c)] = pc
    live = set(members)

    def centre(key):
        r = region[key]
        return ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)

    def ncell(key):
        return f"n{key[0]}_{key[1]}"
    # --- corridor-aware node placement: a node moves along its incoming leg (up to +-CORRIDOR_WINDOW of its region
    # extent) to the spot where its two outgoing legs cross the shortest blocked (macro) run, so repeaters find sites
    # (die channels between hard cores) instead of hopping over them.
    keep_rects = keep if keep is not None else keepouts(P)

    def blocked_run(x0, y0, x1, y1, rects):
        """longest continuous run of the axis-parallel line (x0,y0)-(x1,y1) over keep-out rects."""
        horiz = abs(y1 - y0) < 1e-9
        lo, hi = (min(x0, x1), max(x0, x1)) if horiz else (min(y0, y1), max(y0, y1))
        iv = []
        for r in rects:
            if horiz and r[1] <= y0 <= r[3]:
                iv.append((max(lo, r[0]), min(hi, r[2])))
            elif not horiz and r[0] <= x0 <= r[2]:
                iv.append((max(lo, r[1]), min(hi, r[3])))
        iv = sorted(v for v in iv if v[1] > v[0])
        best, cur = 0.0, None
        for a_, b_ in iv:
            if cur and a_ <= cur[1] + STEP_UM:
                cur = (cur[0], max(cur[1], b_))
            else:
                cur = (a_, b_)
            best = max(best, cur[1] - cur[0])
        return best

    def corridor(key, x, y, along):
        """best coordinate on axis `along` for node key's outgoing legs (they run on the other axis)."""
        lev = key[0]
        r = region[key]
        oax = levels[lev]
        ext_out = (r[2] - r[0]) if oax == 0 else (r[3] - r[1])
        span = ext_out / 4.0
        ext_al = (r[2] - r[0]) if along == 0 else (r[3] - r[1])
        w_ = CORRIDOR_WINDOW * ext_al
        c = x if along == 0 else y
        box = (x - w_ - span, y - span, x + w_ + span, y + span) if along == 0 else \
            (x - span, y - w_ - span, x + span, y + w_ + span)
        rects = [q for q in keep_rects if q[0] < box[2] and q[2] > box[0] and q[1] < box[3] and q[3] > box[1]]
        if not rects:
            return c
        best = None
        k = 0
        while True:
            for sgn in ((1,) if k == 0 else (1, -1)):
                v = c + sgn * k * CORRIDOR_STEP_UM
                if along == 0:
                    run = blocked_run(v, y - span, v, y + span, rects)
                else:
                    run = blocked_run(x - span, v, x + span, v, rects)
                if best is None or run < best[0] - 1e-6:
                    best = (run, v)
            k += 1
            if k * CORRIDOR_STEP_UM > w_ or best[0] <= 0:
                break
        return best[1]
    npos = {}
    for lev in range(0, D + 1):
        for key in sorted(k for k in region if k[0] == lev):
            cx, cy = centre(key)
            if lev:
                ax = levels[lev - 1]
                px, py = npos[(lev - 1, key[1] // 2)]
                cx, cy = (cx, py) if ax == 0 else (px, cy)
                if lev < D and levels[lev] != ax and key in live:
                    v = corridor(key, cx, cy, ax)
                    cx, cy = (v, cy) if ax == 0 else (cx, v)
            elif D:
                oax = levels[0]
                v = corridor(key, cx, cy, 1 - oax)
                cx, cy = (cx, v) if oax == 0 else (v, cy)
            npos[key] = (cx, cy)
    # --- segments: plan every leg from the legalised parent, one cut count per level, pad to the level standard

    def plan_leg(a0, a, b, n):
        """cut points of leg a -> b (planned straight line) driven from the legalised parent a0."""
        out, prev = [], a0
        for q in _leg_points(a, b, n):
            x, y, side = _slide(q, a, b, K, fixed=False)
            out.append((x, y, abs(x - prev[0]) + abs(y - prev[1]) + side))
            prev = (x, y)
        return out
    # trunk (root -> the die-region centre): common to every tap
    if free_centre:
        root = npos[(0, 0)] = free_node(npos[(0, 0)], [(t[2], t[3]) for t in taps], K, W, H)
    c0 = npos[(0, 0)]
    tl = abs(c0[0] - root[0]) + abs(c0[1] - root[1])
    trunk = []
    if tl > 1e-6:
        corner = (c0[0], root[1])
        prev = root
        for a, b in ((root, corner), (corner, c0)):
            L = abs(b[0] - a[0]) + abs(b[1] - a[1])
            if L <= 1e-6:
                continue
            n = max(1, math.ceil(L / rep_um - 1e-9))
            for q in _leg_points(a, b, n):
                x, y, side = _slide(q, a, b, K)
                trunk.append((x, y, abs(x - prev[0]) + abs(y - prev[1]) + side, "M8" if a[1] == b[1] else "M9"))
                prev = (x, y)
    legs = {}
    pos = {(0, 0): c0}
    leg_len = {}
    max_seg = MAX_SEG_X * rep_um
    for lev in range(1, D + 1):
        parents = sorted(k for k in live if k[0] == lev - 1)
        kids = [(pk, (lev, 2 * pk[1] + c)) for pk in parents for c in (0, 1)]
        Lmax = max(abs(npos[ck][0] - npos[pk][0]) + abs(npos[ck][1] - npos[pk][1]) for pk, ck in kids)
        n0 = max(1, math.ceil(Lmax / rep_um - 1e-9))
        n = n0
        while True:                                 # one n per level: escalate until every legalised segment fits
            plan = {}
            for pk, ck in kids:
                segs = plan_leg(pos[pk], npos[pk], npos[ck], n)
                plan[ck if ck in live else ("dummy",) + ck] = segs if ck in live else segs[:1]
            worst = max(g for segs in plan.values() for _, _, g in segs)
            if worst <= max(max_seg, Lmax / n + 1e-6) or n >= n0 + 2:
                break
            n += 1
        leg_len[lev] = (Lmax, n)
        legs.update(plan)
        for k, segs in plan.items():
            if k[0] != "dummy":
                pos[k] = (segs[-1][0], segs[-1][1])
    seg_std = {}
    for lev, (L, n) in leg_len.items():
        # every segment of a level is padded to the level's longest legalised segment (balance by construction)
        seg_std[lev] = max([L / n] + [g for k, segs in legs.items() if (k[1] if k[0] == "dummy" else k[0]) == lev
                                      for _, _, g in segs])
    # --- last mile
    leaf_keys = sorted(k for k in live if k[0] == D)
    by_leaf = {k: [taps[i] for i in members[k]] for k in leaf_keys}
    F = max(len(v) for v in by_leaf.values())
    Lx = max(abs(t[2] - pos[k][0]) for k in leaf_keys for t in by_leaf[k])
    Ly = max(abs(t[3] - pos[k][1]) for k in leaf_keys for t in by_leaf[k])
    kx = max(1, math.ceil(Lx / rep_um - 1e-9)) if Lx > 1e-6 else 0
    ky = max(1, math.ceil(Ly / rep_um - 1e-9)) if Ly > 1e-6 else 0
    chain_std = ([Lx / kx] * kx if kx else []) + ([Ly / ky] * ky if ky else []) if (kx or ky) else [0.0]
    chain_layer = ["M8"] * kx + ["M9"] * ky if (kx or ky) else ["M8"]
    # ------------------------------------------------------------------ netlist
    nets = T.nets
    T.ports.append(("input", "root"))
    lay = {0: "M8", 1: "M9"}
    prev_cell = None
    for k, (x, y, geo, layer) in enumerate(trunk):
        nm = T.cell(f"tr{k}", x, y, "trunk", 0)
        nets.append(dict(name=f"ntr{k}" if prev_cell else "root", drv=prev_cell or "port:root",
                         branches=[(geo, layer, nm, geo)]))
        prev_cell = nm
    T.cell(ncell((0, 0)), *c0, "node", 0)
    nets.append(dict(name=f"ntr{len(trunk)}" if prev_cell else "root", drv=prev_cell or "port:root",
                     branches=[(1e-3, "M8", ncell((0, 0)), 0.0)]))
    path_of = {(0, 0): [f"tr{k}" for k in range(len(trunk))] + [ncell((0, 0))]}
    # pad=leg (REACH-FIX-2 11-12, COORD decision B): a level's legs are equal in delay when equal in length with the same
    # cut count, so each live leg is padded to the level's longest legalised leg; the pad goes to its shortest segments
    # first (water-fill), which keeps the quadratic RC term even.  A dummy first stage takes the live first-stage length.
    leg_pad = {}
    if pad == "leg":
        leg_tgt = defaultdict(float)
        for k, segs in legs.items():
            if k[0] != "dummy":
                leg_tgt[k[0]] = max(leg_tgt[k[0]], sum(g for _, _, g in segs))
        for k, segs in legs.items():
            if k[0] == "dummy":
                continue
            gs = [max(g, 1.0) for _, _, g in segs]

            def fill(gs_, tgt):
                lo_, hi_ = 0.0, max(tgt, max(gs_))
                for _ in range(60):
                    h_ = (lo_ + hi_) / 2
                    if sum(max(g, h_) for g in gs_) < tgt:
                        lo_ = h_
                    else:
                        hi_ = h_
                return [max(g, hi_) for g in gs_]
            lp_ = fill(gs, max(leg_tgt[k[0]], sum(gs)))
            # region equalisation by wire: a leaf's last-mile deficit (um, from STA) rides on its own leg, after the
            # first segment (that one loads the parent's net, shared with the sibling leg)
            ex = leaf_pad.get(ncell(k), 0.0) if k[0] == D else 0.0
            if ex > 0:
                tail = lp_[1:] if len(lp_) > 1 else lp_
                tail = fill(tail, sum(tail) + ex)
                lp_ = (lp_[:1] + tail) if len(lp_) > 1 else tail
            leg_pad[k] = lp_
    children = defaultdict(list)                    # node cell -> [(child node cell, pad net, branch index)]
    for key in sorted(k for k in live if k[0] < D):
        lev, idx = key
        layer = lay[levels[lev]]
        S_ = seg_std[lev + 1]

        def el(geo):
            return S_ if pad == "level" else max(geo, 1.0)
        branches = []
        for c in (0, 1):
            ck = (lev + 1, 2 * idx + c)
            if ck in live:
                segs = legs[ck]
                names = [f"r{ck[0]}_{ck[1]}_{k}" for k in range(len(segs) - 1)] + [ncell(ck)]
                for k, (x, y, geo) in enumerate(segs):
                    T.cell(names[k], x, y, "node" if k == len(segs) - 1 else "rep", lev + 1)
                lp = leg_pad.get(ck)
                branches.append((lp[0] if lp else el(segs[0][2]), layer, names[0], segs[0][2]))
                for k in range(1, len(segs)):
                    nets.append(dict(name=f"w_{names[k - 1]}", drv=names[k - 1],
                                     branches=[(lp[k] if lp else el(segs[k][2]), layer, names[k], segs[k][2])]))
                path_of[ck] = path_of[key] + names
                children[ncell(key)].append((ncell(ck), [[f"w_{ncell(key)}", len(branches) - 1]] +
                                             [[f"w_{names[k - 1]}", 0] for k in range(1, len(segs))]))
            else:                                   # pruned branch: dummy first stage (the identical load)
                x, y, geo = legs[("dummy",) + ck][0]
                dn = T.cell(f"d{ck[0]}_{ck[1]}", x, y, "dummy", lev + 1)
                sib = leg_pad.get((lev + 1, 2 * idx + 1 - c))
                branches.append((sib[0] if (pad == "leg" and sib) else el(geo), layer, dn, geo))
        nets.append(dict(name=f"w_{ncell(key)}", drv=ncell(key), branches=branches))
    tap_rows = []
    fan_depth, fan_out = 1, F
    if max_fanout and F > max_fanout:
        fan_depth = max(2, math.ceil(math.log(F) / math.log(max_fanout) - 1e-9))
        fan_out = max(2, math.ceil(F ** (1.0 / fan_depth) - 1e-9))
        while fan_out ** fan_depth < F:
            fan_out += 1
    row_y = {}                                      # --thick: (leaf, tap driver) -> its own row
    for key in leaf_keys:
        lx, ly = pos[key]
        tl_ = sorted(by_leaf[key], key=lambda t: (t[0], t[1]))
        branches = []
        sub_path = {}
        if fan_depth > 1:
            # balanced sub-driver tree (--max-fanout): fan_depth nets between the leaf buffer and the tap drivers, every
            # net with exactly fan_out pins (dummy pins fill it), only the sub-drivers that reach a real tap are built
            grp = [[f"td{key[1]}_{f}"] for f in range(len(tl_))]
            for dn in (g[0] for g in grp):
                T.cell(dn, lx, ly, "tapdrv", D + 1)
            members_ = [(g[0], [g[0]]) for g in grp]          # (cell, tap drivers below it)
            for lv in range(fan_depth - 1, 0, -1):
                up = []
                for gi in range(0, len(members_), fan_out):
                    chunk = members_[gi:gi + fan_out]
                    sn = f"lf{key[1]}_{lv}_{gi // fan_out}"
                    T.cell(sn, lx, ly, "leafdrv", D + 1)
                    br = [(STUB_UM, "M8", c, STUB_UM) for c, _ in chunk]
                    for j in range(fan_out - len(chunk)):
                        dm = T.cell(f"{sn}_d{j}", lx, ly, "dummy", D + 1)
                        br.append((STUB_UM, "M8", dm, STUB_UM))
                    nets.append(dict(name=f"w_{sn}", drv=sn, branches=br))
                    below = [t_ for _, ts in chunk for t_ in ts]
                    for t_ in below:
                        sub_path.setdefault(t_, []).insert(0, sn)
                    up.append((sn, below))
                members_ = up
            for c, _ in members_:
                branches.append((STUB_UM, "M8", c, STUB_UM))
            for j in range(fan_out - len(members_)):
                dm = T.cell(f"td{key[1]}_d{j}", lx, ly, "dummy", D + 1)
                branches.append((STUB_UM, "M8", dm, STUB_UM))
        else:
            row = tap_rows_y(lx, ly, len(tl_), K, frame_y) if THICK else []
            for q, f in zip(row, sorted(range(len(tl_)), key=lambda f: tl_[f][3])):      # drivers in the order of their taps
                row_y[key[1], f] = q
            far = max(range(len(row)), key=lambda f: abs(row_y[key[1], f] - ly)) if row else None
            for f in range(F):
                dn = f"td{key[1]}_{f}"
                T.cell(dn, lx, row_y.get((key[1], f), ly), "tapdrv" if f < len(tl_) else "dummy", D + 1)
                spine = max(row[-1], ly) - min(row[0], ly) if f == far else 0.0         # one shared M13 wire: its length counts once
                branches.append((STUB_UM + spine, "M8", dn, STUB_UM + spine))
        nets.append(dict(name=f"w_{ncell(key)}", drv=ncell(key), branches=branches))
        for f, (part, port, X, Y, early) in enumerate(tl_):
            dn = f"td{key[1]}_{f}"
            out = f"t_{sv(part)}__{port}"
            T.ports.append(("output", out))
            # chain geometry: x run then y run along the real L, cells at proportional cuts, padded electrically.
            # pad=leg: the L orientation (x-first or y-first) with the shorter legalised chain is taken (a tap on a
            # PHY macro: the x-first corner cell slid ~1 mm off the macro and the chain zig-zagged, KV vN 11-12)
            def chain_geo(yfirst, ly=row_y.get((key[1], f), ly)):
                if yfirst:
                    cn_ = (lx, Y)
                    cu = [(lx, ly + (Y - ly) * (k + 1) / ky, "M9") for k in range(ky)]
                    cu += [(lx + (X - lx) * (k + 1) / kx, Y, "M8") for k in range(kx)]
                else:
                    cn_ = (X, ly)
                    cu = [(lx + (X - lx) * (k + 1) / kx, ly, "M8") for k in range(kx)]
                    cu += [(X, ly + (Y - ly) * (k + 1) / ky, "M9") for k in range(ky)]
                g_, pp = [], (lx, ly)
                for k, (x, y, layer) in enumerate(cu):
                    if k == len(cu) - 1:
                        g_.append((X, Y, layer, abs(X - pp[0]) + abs(Y - pp[1])))
                    else:
                        first = (layer == "M9") if yfirst else (layer == "M8")
                        a, b = ((lx, ly), cn_) if first else (cn_, (X, Y))
                        xx, yy, side = _slide((x, y), a, b, K)
                        g_.append((xx, yy, layer, abs(xx - pp[0]) + abs(yy - pp[1]) + side))
                        pp = (xx, yy)
                return g_
            geo_x = chain_geo(False)
            yf = False
            if pad == "leg" and kx and ky:
                geo_y = chain_geo(True)
                yf = sum(g[3] for g in geo_y) < sum(g[3] for g in geo_x) - 1e-6
            chain = geo_y if yf else geo_x
            cuts = chain
            std = ([Ly / ky] * ky + [Lx / kx] * kx) if yf else list(chain_std)
            if core_early == "pad" and early > 0:
                std = early_chain(std, chain_layer, early)
            prev = dn
            cells = []
            for k, (xx, yy, layer, geo) in enumerate(chain):
                cstd = std[k] if not yf else std[k]
                cut = (chain_std[k] - std[k]) if not yf else 0.0
                if k == len(chain) - 1:
                    nets.append(dict(name=out, drv=prev, branches=[(max(cstd, geo), layer, "port:" + out, geo)],
                                     ck=k, cut=cut, lf=key[1], tp=out))
                else:
                    cn = T.cell(f"c_{sv(part)}__{port}_{k}", xx, yy, "chain", D + 2 + k)
                    nets.append(dict(name=f"w_{cn}", drv=prev, branches=[(max(cstd, geo), layer, cn, geo)],
                                     ck=k, cut=cut, lf=key[1], tp=out))
                    cells.append(cn)
                    prev = cn
            if not cuts:
                nets.append(dict(name=out, drv=prev, branches=[(STUB_UM, "M8", "port:" + out, 0.0)]))
            tap_rows.append(dict(part=part, tap=port, port=out, xy=[X, Y], early_ps=early,
                                 early_corner_ps=early_c.get((part, port)) if early > 0 else None, leaf=ncell(key),
                                 path=path_of[key] + sub_path.get(dn, []) + [dn] + cells,
                                 pad_nets=[[f"w_{c}", 0] for c in cells] + [[out, 0]]))
    # chain standard per segment index = the longest legalised chain segment of that index (balance by construction);
    # a core-early chain keeps its cut below the standard
    cmax = defaultdict(float)
    rmax = defaultdict(float)                       # pad=leg: per region (leaf) and chain index
    for n in nets:
        if "ck" in n:
            cmax[n["ck"]] = max(cmax[n["ck"]], n["branches"][0][3])
            rmax[(n["lf"], n["ck"])] = max(rmax[(n["lf"], n["ck"])], n["branches"][0][3])
    # pad=leg: every tap chain of a region is padded to the region's longest legalised chain (total), water-filled
    # over its own segments (orientation-independent; replaces the per-index standard)
    leg_chain = {}
    if pad == "leg":
        by_tp = defaultdict(list)
        for n in nets:
            if "ck" in n:
                by_tp[n["tp"]].append(n)
        rtot = defaultdict(float)
        for tp, ns in by_tp.items():
            rtot[ns[0]["lf"]] = max(rtot[ns[0]["lf"]], sum(max(x["branches"][0][3], 1.0) for x in ns))
        for tp, ns in by_tp.items():
            gs = [max(x["branches"][0][3], 1.0) for x in ns]
            tgt = rtot[ns[0]["lf"]]
            lo_, hi_ = 0.0, max(tgt, max(gs))
            for _ in range(60):
                h_ = (lo_ + hi_) / 2
                if sum(max(g, h_) for g in gs) < tgt:
                    lo_ = h_
                else:
                    hi_ = h_
            for x, g in zip(ns, gs):
                leg_chain[id(x)] = max(g, hi_)
    for n in nets:
        if "ck" in n:
            L, layer, load, geo = n["branches"][0]
            std_k = (max(chain_std[n["ck"]], cmax[n["ck"]]) if pad == "level" else
                     leg_chain[id(n)] if pad == "leg" else max(geo, 1.0))
            n["branches"][0] = (max(1.0, std_k - (0.0 if pad == "leg" else n["cut"])), layer, load, geo)
            for k_ in ("ck", "cut", "lf", "tp"):
                n.pop(k_, None)
    # a legalised hop still longer than 1.15 rep_um (a cut that had to slide far off a macro) gets a local repeater at
    # its free midpoint; the STA balance pads every other path up by that one stage (pad=sta only)
    split = 0
    if pad in ("sta", "leg"):              # pad=leg: the extra stage is a regional residual, regeq closes it
        tap_xy = {"port:" + t["port"]: tuple(t["xy"]) for t in tap_rows}
        extra = defaultdict(list)
        for _ in range(3):
            todo = [n for n in nets if len(n["branches"]) == 1 and n["branches"][0][3] > max_seg
                    and n["drv"] in T.cells]
            if not todo:
                break
            for n in todo:
                L, layer, load, geo = n["branches"][0]
                a_ = (T.cells[n["drv"]]["x"], T.cells[n["drv"]]["y"])
                b_ = tap_xy.get(load) or (T.cells[load]["x"], T.cells[load]["y"])
                m_ = ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2)
                x, y, side = _slide(m_, a_, b_, K)
                g1 = abs(x - a_[0]) + abs(y - a_[1]) + side
                g2 = max(abs(b_[0] - x) + abs(b_[1] - y) + side, geo - g1)
                # A macro may force the midpoint back beside an endpoint. Such a
                # repeater adds a detour and delay without shortening the long hop.
                if max(g1, g2) >= geo - 1e-3:
                    continue
                hn = T.cell(f"h{split}_{n['drv']}", x, y, "rep", None)
                hp = max(0.0, L - geo) / 2 if pad == "leg" else 0.0     # pad=leg: the leg pad stays on the hop
                n["branches"][0] = (max(g1, 1.0) + hp, layer, hn, g1)
                if load.startswith("port:"):            # the port net keeps its name on the last hop
                    nets.append(dict(name=n["name"], drv=hn, branches=[(max(g2, 1.0) + hp, layer, load, g2)]))
                    n["name"] = f"w_{hn}"
                    extra[nets[-1]["name"]].append(n["name"])
                else:
                    nets.append(dict(name=f"w_{hn}", drv=hn, branches=[(max(g2, 1.0) + hp, layer, load, g2)]))
                    extra[n["name"]].append(f"w_{hn}")
                split += 1
        for t in tap_rows:
            t["pad_nets"] += [[e, 0] for nn, _ in list(t["pad_nets"]) for e in extra.get(nn, [])]
        for kl in children.values():
            for _, targets in kl:
                targets += [[e, 0] for nn, _ in list(targets) for e in extra.get(nn, [])]
    bays = []
    hop_cells = 0
    hop_path = {}                                    # load (cell / port:<name>) -> repeaters inserted in front of it
    if hop_bays and pad == "sta":
        tap_xy = {"port:" + t["port"]: tuple(t["xy"]) for t in tap_rows}
        extra_b = defaultdict(list)
        for n in list(nets):                          # the trunk from the clock entry is cut like every other wire
            a_ = root if n["drv"] == "port:root" else (T.cells[n["drv"]]["x"], T.cells[n["drv"]]["y"])
            for bi, (L, layer, load, geo) in enumerate(n["branches"]):
                if geo <= max_seg:
                    continue
                b_ = tap_xy.get(load) or (T.cells[load]["x"], T.cells[load]["y"])
                k_ = math.ceil(geo / max_seg - 1e-9)
                g_ = geo / k_
                names = []
                for j in range(1, k_):
                    x = a_[0] + (b_[0] - a_[0]) * j / k_
                    y = a_[1] + (b_[1] - a_[1]) * j / k_
                    hn = T.cell(f"hb{hop_cells}", x, y, "rep", None)
                    hop_cells += 1
                    if K.hit(x, y):
                        T.cells[hn]["bay"] = True
                        bays.append([hn, round(x, 3), round(y, 3)])
                    names.append(hn)
                hop_path[load] = names
                port_net = load.startswith("port:")
                first = f"w_{names[0]}_in" if (port_net and len(n["branches"]) == 1) else n["name"]
                if first != n["name"]:                  # the port net keeps its name on the last hop
                    for t in tap_rows:
                        for pn in t["pad_nets"]:
                            if pn[0] == n["name"]:
                                pn[0] = first
                    n["name"] = first
                n["branches"][bi] = (max(g_, 1.0), layer, names[0], g_)
                for j, hn in enumerate(names):
                    last = j == len(names) - 1
                    nn = load[5:] if (last and port_net) else f"w_{hn}"
                    nets.append(dict(name=nn, drv=hn,
                                     branches=[(max(g_, 1.0), layer, load if last else names[j + 1], g_)]))
                    extra_b[(n["name"], bi)].append(nn)
        for t in tap_rows:
            t["pad_nets"] += [[e, 0] for nn, bi in list(t["pad_nets"]) for e in extra_b.get((nn, bi), [])]
            new = []
            for c in t["path"]:
                new += hop_path.get(c, []) + [c]
            t["path"] = new + hop_path.get("port:" + t["port"], [])
        for kl in children.values():
            for _, targets in kl:
                targets += [[e, 0] for nn, bi in list(targets) for e in extra_b.get((nn, bi), [])]
        for k_, pth in path_of.items():
            new = []
            for c in pth:
                new += hop_path.get(c, []) + [c]
            path_of[k_] = new
        check_hops(T, max_seg)
    root_inv = False

    def tap_depth():
        """{tap port: cells between the root and the port} on the real netlist (hop repeaters included)"""
        up = {}
        for n in nets:
            for _, _, ld, _ in n["branches"]:
                up[ld] = n["drv"]
        dep = {"port:root": 0}
        out_ = {}
        for t in tap_rows:
            chain, c = [], up["port:" + t["port"]]
            while c not in dep:
                chain.append(c)
                c = up[c]
            d_ = dep[c]
            for x in reversed(chain):
                d_ += 1
                dep[x] = d_
            out_[t["port"]] = d_
        return out_
    if cell == "inv":
        # polarity by construction: the standard root -> tap cell count must be even
        cnt = defaultdict(int)
        for v_ in tap_depth().values():
            cnt[v_ % 2] += 1
        if cnt[1] > cnt[0]:
            root_inv = True
            first = next(n for n in nets if n["drv"] == "port:root")
            pv = T.cell("pinv", root[0], root[1], "trunk", 0)
            first["drv"] = pv
            first["name"] = "w_pinv" if first["name"] == "root" else first["name"]
            nets.insert(0, dict(name="root", drv="port:root", branches=[(1e-3, "M8", pv, 0.0)]))
            for t in tap_rows:
                t["path"] = [pv] + t["path"]
            for k_ in path_of:
                path_of[k_] = [pv] + path_of[k_]
    over = max(geo - L for n in nets for L, _, _, geo in n["branches"])
    tot_w = sum(w for _, _, w in pairs)
    meta = dict(leaf_um=leaf_um, rep_um=rep_um, pad=pad, levels=D, split_axes="".join("xy"[a] for a in levels),
                split_window=window, aware_levels=aware_levels, root_um=list(root), centre_um=list(c0), trunk_um=round(tl, 1), taps=len(taps),
                leaves_live=len(leaf_keys), tap_drivers_per_leaf=F,
                last_mile_pad_um=[round(Lx, 2), round(Ly, 2)], last_mile_stages=[kx, ky],
                core_early=core_early, core_taps=sum(1 for t in taps if t[4] > 0),
                long_hop_repeaters=split, cells=len(T.cells), dummies=sum(1 for c in T.cells.values() if c["kind"] == "dummy"),
                buffer=CLK_INV if cell == "inv" else BUF, cell_mode=cell, max_fanout=max_fanout,
                leaf_fanout=dict(depth=fan_depth, fanout=fan_out), hop_bays=dict(enabled=bool(hop_bays), cells=hop_cells,
                                                                               bays=len(bays), bay_list=bays[:2000]),
                root_inverter=root_inv, odd_parity_taps=sum(v_ % 2 for v_ in tap_depth().values()) if cell == "inv" else 0,
                thick=THICK, ndr="M12 / M13 0.36 um, no NDR" if THICK else ("4W R/4 C*1.3" if NDR_MODE == "4w" else "2W2S R/2 C*1.1 (4W > %g um)" % WIDE_UM) + (f"; 8W R/8 C*1.6 on trunk + levels 1-{WIDE_LEVELS}" if WIDE_LEVELS else ""), geometry_over_standard_um=round(over, 3),
                level_segments={lev: dict(leg_max_um=round(L, 1), cuts=n, std_um=round(seg_std[lev], 1))
                                for lev, (L, n) in leg_len.items()},
                pair_weight=tot_w, cut_weight_per_level={lev: round(v) for lev, v in sorted(cut_w.items())},
                wire_um=round(sum(L for n in nets for L, *_ in n["branches"]), 1),
                padding_um=round(sum(L - g for n in nets for L, _, _, g in n["branches"]), 1))
    tok = [f"{t[0]}/{t[1]}" for t in taps if K.hit(t[2], t[3])]
    meta["taps_on_keepout"] = len(tok)
    meta["taps_on_keepout_list"] = tok[:50]
    meta["cells_on_keepout"] = sum(1 for c in T.cells.values() if c["kind"] != "dummy" and K.hit(c["x"], c["y"]))
    nodes = {ncell(k): dict(level=k[0], xy=list(pos.get(k, npos[k])), region=[round(v, 3) for v in region[k]],
                            path=path_of.get(k), kids=children.get(ncell(k), [])) for k in live}
    tree = dict(meta=meta, taps=tap_rows, nodes=nodes, root_node=ncell((0, 0)))
    if domain_corridors:
        route_domain_tree(T, tree, P, domain_clear_um, rep_um)
    return T, tree


def early_chain(std, layers, early_ps, ps_per_um=None):
    """core-latency contract: shorten the padded chain so the tap arrives early_ps sooner (wire removed from the last
    segments; ps_per_um = the NDR stage delay per um, estimated from the Elmore delay of a full segment)."""
    out = list(std)
    rem = early_ps
    for k in range(len(out) - 1, -1, -1):
        r, c = layer_rc(layers[k])
        L = out[k]
        # delay of a segment ~ driver (0.15 kohm) * C + 0.5 R C  (ps: kohm * fF)
        d = 0.15 * c * L + 0.5 * r * c * L * L
        if d <= 1e-9:
            continue
        if rem >= d:
            out[k] = 1.0
            rem -= d
        else:
            # solve 0.15 c x + 0.5 r c x^2 = d - rem
            a, b, cc = 0.5 * r * c, 0.15 * c, -(d - rem)
            out[k] = (-b + math.sqrt(b * b - 4 * a * cc)) / (2 * a)
            rem = 0
            break
    return out


# ------------------------------------------------------------------------------------------------------------ writers
def tap_rows_y(lx, ly, n, K, y0=0.0):
    """--thick: y of the n tap drivers of one leaf, one free M12 track each, next to the leaf (all at one y needed up to 142 of
    40 tracks on S81).  y0: the die height of this frame's origin"""
    out, k0 = [], round((ly + y0 - 2.16) / 4.32)
    for d in range(400):
        for k in sorted({k0 + d, k0 - d}):
            for t in TAP_TRACKS:
                y = 2.16 + 4.32 * k + t - y0
                if K.hit(lx, y) is None:
                    out.append(y)
        if len(out) >= n:
            break
    if len(out) < n:
        raise ValueError(f"only {len(out)} free tap driver rows for {n} taps at {lx:.0f} {ly:.0f}")
    return sorted(sorted(out, key=lambda y: abs(y - ly))[:n])


def detour_um(ps):
    for (u0, d0), (u1, d1) in zip(SNAKE_TAB, SNAKE_TAB[1:]):
        if ps <= d1:
            return max(u0, u0 + (u1 - u0) * (ps - d0) / (d1 - d0))
    return SNAKE_TAB[-1][0]


def expand_delay(T, pads):
    """--thick: pads {(net, branch): ps} -> (Tree with the delay stages, number of stages)"""
    E = Tree()
    E.ports, E.cells, E.nets, k = list(T.ports), dict(T.cells), [], 0
    for n in T.nets:
        br = []
        for bi, (L, layer, load, geo) in enumerate(n["branches"]):
            d = pads.get((n["name"], bi), 0.0)
            if d < SNAKE_TAB[0][1]:
                br.append((L + d / THICK_PS_UM, layer, load, geo))
                continue
            m = math.ceil(d / SNAKE_TAB[-1][1] - 1e-9)
            w = detour_um(d / m)
            at = T.cells.get(n["drv"]) or dict(x=0.0, y=0.0)
            names = [f"s{k + j}_{n['name']}" for j in range(m)]
            k += m
            for q in names:
                E.cells[q] = dict(x=at["x"], y=at["y"], kind="snake", level=None)
            br.append((w, "MS", names[0], 0.0))
            for j, q in enumerate(names):
                last = j == m - 1
                E.nets.append(dict(name=n["name"] if last and load.startswith("port:") else f"w_{q}", drv=q,
                                   branches=[(L, layer, load, geo) if last else (w, "MS", names[j + 1], 0.0)]))
        E.nets.append(dict(n, branches=br))
    seen = defaultdict(int)
    for x in E.nets:
        seen[x["name"]] += 1
    for x in E.nets:                                 # a port net whose last stage took its name
        if seen[x["name"]] > 1 and not x["drv"].startswith("s"):
            seen[x["name"]] -= 1
            x["name"] = f"w_pre_{x['name']}"
    return E, k


def pad_delay(tree, arrs, pads, damp=0.9):
    """--thick balance pass: every child leg and tap up to the latest of its node, the whole delay of a leg on one branch"""
    leaf_taps, tap_pad = defaultdict(list), {}
    for t in tree["taps"]:
        leaf_taps[t["leaf"]].append(t["port"])
        tap_pad[t["port"]] = t["pad_nets"]
    arr = {p: sum(a[p] for a, _ in arrs) / len(arrs) for p in tap_pad if all(p in a for a, _ in arrs)}
    nodes, order = tree["nodes"], [tree["root_node"]]
    for n in order:
        order += [k for k, _ in nodes[n]["kids"]]
    late, worst = {}, 0.0
    for n in reversed(order):
        rows = [(late[k], q) for k, q in nodes[n]["kids"] if k in late] + [(arr[p], tap_pad[p]) for p in leaf_taps.get(n, ()) if p in arr]
        if not rows:
            continue
        late[n] = max(a for a, _ in rows)
        for a, legs in rows:
            gap = late[n] - a
            worst = max(worst, gap)
            if gap > 1.0:
                q = max(map(tuple, legs), key=lambda z: pads.get(z, 0.0))
                pads[q] = pads.get(q, 0.0) + damp * gap
    return worst


def expand_pads(T, pads, snake_um=SNAKE_UM):
    """the electrical tree: every balance pad folded into its branch length; the part of a branch beyond
    PAD_CAP_UM + its routed hop that is pad becomes delay stages (BUF + snake_um of 2W2S wire each, placed at the
    driver), so a large balance delay never stretches one RC segment (slew) -- the industry delay-buffer pad.
    -> (Tree, stages).  The netlist/SPEF writers take this tree; tree.json paths are unchanged (stages sit below
    their driver, inside the uncommon path)."""
    if THICK:
        return expand_delay(T, pads)
    E = Tree()
    E.ports = list(T.ports)
    E.cells = dict(T.cells)
    E.nets = []
    stages = 0
    for n in T.nets:
        branches = []
        routes = list(n.get("routes") or [])
        for bi, (L, layer, load, geo) in enumerate(n["branches"]):
            p = pads.get((n["name"], bi), 0.0)
            tot = L + p
            m = int(max(0.0, min(p, tot - max(geo, PAD_CAP_UM))) // snake_um) if snake_um > 0 else 0
            sw, last_um = snake_um, tot - m * snake_um
            if CELL_MODE == "inv" and snake_um > 0:
                # delay stages in PAIRS (a balance pad never flips the polarity), and the whole pad beyond the segment
                # cap goes onto the stages in equal parts (<= snake_um each), so no segment is left longer than the
                # cap: with the BUF rule an odd stage count dropped to 0 stages left 1290 um on one inverter (S81
                # smoke 12-06: 582 of 588 max-slew violators were such pads)
                exc = max(0.0, min(p, tot - max(geo, PAD_CAP_UM)))
                m = 2 * math.ceil(exc / (2 * snake_um) - 1e-9) if exc > 1e-6 else 0
                if m:
                    sw, last_um = exc / m, tot - exc
            if m <= 0:
                branches.append((tot, layer, load, geo))
                continue
            dx, dy = (T.cells[n["drv"]]["x"], T.cells[n["drv"]]["y"]) if n["drv"] in T.cells else (0.0, 0.0)
            names = [f"s{stages + j}_{n['name']}" for j in range(m)]
            for j, sn in enumerate(names):
                E.cells[sn] = dict(x=dx, y=dy, kind="snake", level=None)
            branches.append((sw, layer, names[0], 0.0 if routes else min(geo, sw)))
            original_route=routes[bi] if routes else None
            if routes:routes[bi]=[[dx,dy],[dx,dy]]
            for j in range(m):
                last = j == m - 1
                item=dict(name=n["name"] if (last and load.startswith("port:")) else f"w_{names[j]}",
                          drv=names[j],branches=[(last_um,layer,load,geo) if last
                                                else (sw,layer,names[j+1],0.0 if routes else min(geo,sw))])
                if routes:item["routes"]=[original_route if last else [[dx,dy],[dx,dy]]]
                E.nets.append(item)
            stages += m
        item=dict(n,branches=branches)
        if routes:item["routes"]=routes
        E.nets.append(item)
    # a port net whose last stage took its name: the driver-side net is renamed
    names = defaultdict(int)
    for x in E.nets:
        names[x["name"]] += 1
    for x in E.nets:
        if names[x["name"]] > 1 and not x["drv"].startswith("s"):
            names[x["name"]] -= 1
            x["name"] = f"w_pre_{x['name']}"
    return E, stages


def write_verilog(T, path):
    outs = [p for d, p in T.ports if d == "output"]
    L = ["// GENERATED by tools/die_plan/die_clock.py: structured die clock tree", "module die_ctree (root, " +
         ", ".join(outs) + ");", "  input root;"]
    L += [f"  output {p};" for p in outs]
    drv_net = {}
    for n in T.nets:
        drv_net[n["drv"]] = n["name"]
    wires = sorted({n["name"] for n in T.nets} - set(outs) - {"root"})
    L += [f"  wire {w};" for w in wires]
    in_net = {}
    for n in T.nets:
        for _, _, load, _ in n["branches"]:
            if not load.startswith("port:"):
                in_net[load] = n["name"]
    lib_of, inverted = cell_libs(T, in_net, drv_net, set(outs)) if CELL_MODE == "inv" else ({}, set())
    for c in sorted(T.cells):
        a = in_net.get(c)
        y = drv_net.get(c)
        pins = [f".A({a})"] if a else []
        if y:
            pins.append(f".Y({y})")
        L.append(f"  {T.cells[c].get('lib') or lib_of.get(c) or BUF} {c} ({', '.join(pins)});")   # lib: a placed delay cell
    L.append("endmodule")
    Path(path).write_text("\n".join(L) + "\n")
    pol = Path(str(path) + ".pol.json")
    if CELL_MODE == "inv":
        pol.write_text(json.dumps(dict(cell=CLK_INV, inverted_nodes=sorted(c for c in inverted if re.fullmatch(r"n\d+_\d+", c)),
                                       buf_tap_drivers=sum(1 for v in lib_of.values() if v == BUF))) + "\n")
    elif pol.is_file():
        pol.unlink()


def cell_libs(T, in_net, drv_net, outs):
    """--cell inv: -> ({cell: lib}, {cells whose OUTPUT is inverted against the root}).  Every cell is CLK_INV; the
    driver of a tap port whose input is already at true polarity (an odd cell count on that path) is the non-inverting
    BUF, so every tap port has the root polarity."""
    net_drv = {n["name"]: n["drv"] for n in T.nets}
    lib, out_par = {}, {}
    order = []                                       # root-first order by walking the nets breadth-first
    loads = defaultdict(list)
    for n in T.nets:
        for _, _, ld, _ in n["branches"]:
            if not ld.startswith("port:"):
                loads[n["drv"]].append(ld)
    todo = list(loads.get("port:root", []))
    while todo:
        nxt = []
        for c in todo:
            order.append(c)
            nxt += loads.get(c, [])
        todo = nxt
    for c in order:
        d = net_drv.get(in_net.get(c), "port:root")
        p = 0 if d.startswith("port:") else out_par[d]
        if T.cells[c].get("lib"):
            lib[c] = T.cells[c]["lib"]
            out_par[c] = p
        elif drv_net.get(c) in outs and p == 0:
            lib[c] = BUF
            out_par[c] = p
        else:
            lib[c] = CLK_INV
            out_par[c] = p ^ 1
    for c in T.cells:
        lib.setdefault(c, CLK_INV)                   # unreachable (none expected)
    return lib, {c for c, v in out_par.items() if v}


def write_spef(T, path, design="die_ctree", pads=None):
    """exact ladder RC per net: every branch from the driver pin node, LADDER_UM pi sections, via stack R at both
    pin ends, the padded (electrical) length (+ the balance pads {(net, branch): um})."""
    pads = pads or {}
    f = open(path, "w")
    f.write('*SPEF "IEEE 1481-1998"\n*DESIGN "%s"\n*DATE "%s"\n*VENDOR "OpenTallas"\n*PROGRAM "die_clock.py"\n'
            '*VERSION "1"\n*DESIGN_FLOW "NAME_SCOPE LOCAL"\n*DIVIDER /\n*DELIMITER :\n*BUS_DELIMITER [ ]\n'
            '*T_UNIT 1 PS\n*C_UNIT 1 FF\n*R_UNIT 1 KOHM\n*L_UNIT 1 HENRY\n\n' % (design, time.ctime()))
    for n in T.nets:
        name = n["name"]
        drv = n["drv"]
        dpin = drv[5:] if drv.startswith("port:") else f"{drv}:Y"
        caps, ress = [], []
        conn = [f"*P {dpin} I" if drv.startswith("port:") else f"*I {dpin} O"]
        k = [0]

        def node():
            k[0] += 1
            return f"{name}:{k[0]}"
        for bi, (L, layer, load, geo) in enumerate(n["branches"]):
            L = L + pads.get((name, bi), 0.0)
            lpin = load[5:] if load.startswith("port:") else f"{load}:A"
            conn.append(f"*P {lpin} O" if load.startswith("port:") else f"*I {lpin} I")
            routes = n.get("routes")
            if routes:
                points = routes[bi]
                pieces = [(abs(a[0]-b[0])+abs(a[1]-b[1]), "M8" if a[1]==b[1] else "M9")
                          for a,b in zip(points,points[1:]) if a!=b]
                physical = sum(x[0] for x in pieces)
                pad_length = max(0.0,L-physical)
                if pad_length or not pieces:pieces.append((max(1e-3,pad_length),layer))
            else:pieces=[(L,layer)]
            prev = node()
            ress.append((dpin,prev,VIA_KOHM[pieces[0][1]]))
            last_layer=pieces[0][1]
            for wire,lay in pieces:
                if lay!=last_layer:
                    via=node();ress.append((prev,via,abs(VIA_KOHM[lay]-VIA_KOHM[last_layer])))
                    prev=via
                r,c=layer_rc(lay,wire if routes else geo,net_leg_level(T,n))
                m=max(1,math.ceil(wire/LADDER_UM));seg=wire/m
                for _ in range(m):
                    nxt=node();ress.append((prev,nxt,r*seg))
                    caps.append((prev,c*seg/2));caps.append((nxt,c*seg/2));prev=nxt
                last_layer=lay
            ress.append((prev,lpin,VIA_KOHM[last_layer]))
        cap = defaultdict(float)
        for nd, v in caps:
            cap[nd] += v
        tot = sum(cap.values())
        f.write(f"*D_NET {name} {tot:.5f}\n*CONN\n" + "\n".join(conn) + "\n*CAP\n")
        for i, (nd, v) in enumerate(sorted(cap.items()), 1):
            f.write(f"{i} {nd} {v:.5f}\n")
        f.write("*RES\n")
        for i, (a, b, v) in enumerate(ress, 1):
            f.write(f"{i} {a} {b} {v:.6f}\n")
        f.write("*END\n\n")
    f.close()


EDGES_HDR = "# OT_EDGES v1"   # = die_trial.EDGES_HDR / trial_tap_arrivals.EDGES_HDR (both-edge arrival readout)


def node_rows(d):
    """N (source rise) / M (source fall) rows of the tree node outputs; a node whose output is inverted against the
    root (--cell inv, ctree.v.pol.json) reports its output FALL as the source rise."""
    pol = Path(d) / "ctree.v.pol.json"
    inv = json.loads(pol.read_text())["inverted_nodes"] if pol.is_file() else []
    rows = []
    if inv:
        rows.append("set ot_inv [dict create]; foreach i {" + " ".join(inv) + "} { dict set ot_inv $i 1 }")
        rows.append("foreach i [get_cells n*] { set nm [get_full_name $i]; set q [get_pins $nm/Y]; "
                    "if {[dict exists $ot_inv $nm]} { set r fall; set f rise } else { set r rise; set f fall }; "
                    "puts $fh \"N $nm [get_property $q arrival_max_$r] [get_property $q arrival_min_$r]\"; "
                    "puts $fh \"M $nm [get_property $q arrival_max_$f] [get_property $q arrival_min_$f]\" }")
    else:
        rows.append("foreach i [get_cells n*] { set q [get_pins [get_full_name $i]/Y]; puts $fh \"N [get_full_name $i] "
                    "[get_property $q arrival_max_rise] [get_property $q arrival_min_rise]\"; puts $fh \"M [get_full_name $i] "
                    "[get_property $q arrival_max_fall] [get_property $q arrival_min_fall]\" }")
    return rows


def sta_tcl(d, corner, libdir):
    lib = f"{libdir}/asap7sc7p5t_INVBUF_RVT_{corner}_nldm_220122.lib.gz"
    return "\n".join([
        f"read_liberty {lib}", f"read_verilog {d}/ctree.v", "link_design die_ctree", f"read_spef {d}/ctree.spef",
        f"create_clock -name vclk -period {PERIOD_PS}",
        "set_input_delay 0 -clock vclk [get_ports root]", "set_input_transition 20 [get_ports root]",
        f"set_load {TAP_LOAD_FF} [all_outputs]", "set_output_delay 0 -clock vclk [all_outputs]",
        "set ot_w [sta::worst_slack_cmd max]",
        f"set fh [open {d}/arr_{corner}.txt w]",
        # HOLD-TAP-1 11-13 (R-CLOCK-6 g): BOTH source edges.  The tree is BUFx24 only (non-inverting), so a cell output
        # rise / fall IS the source rise / fall and the T / N rows are unchanged; F (tap) and M (cell) rows add the
        # falling edge (FLOW-ONEMODEL-2 format, header EDGES_HDR), so a fall-edge sample and the duty are measured
        # instead of assumed rise + T/2 (HEAD rp21w routed: fall - rise = 110 ps TT / 129 ps FF at every tap).
        f"puts $fh \"{EDGES_HDR} T/N=source rise F/M=source fall (late early)\"",
        "foreach p [get_ports t_*] { puts $fh \"T [get_full_name $p] [expr {"
        f"{PERIOD_PS} - [get_property $p slack_max_rise]" "}] [get_property $p slack_min_rise] "
        "[get_property $p slew_max_rise]\" }",
        "foreach p [get_ports t_*] { puts $fh \"F [get_full_name $p] [expr {"
        f"{PERIOD_PS} - [get_property $p slack_max_fall]" "}] [get_property $p slack_min_fall] "
        "[get_property $p slew_max_fall]\" }",
        *node_rows(d),
        "close $fh",
        "report_check_types -max_slew -max_capacitance -violators",
        "puts OT_DONE"]) + "\n"


def cmd_build(a):
    global NDR_MODE, WIDE_LEVELS, CELL_MODE, THICK
    THICK = bool(getattr(a, "thick", False))
    if THICK and ((getattr(a, "cell", None) or "buf") != "buf" or a.pad != "sta" or a.core_early != "off" or getattr(a, "max_fanout", 0)
                  or getattr(a, "domain_corridors", False)):
        raise SystemExit("--thick: only --cell buf, --pad sta, --core-early off, without --max-fanout and --domain-corridors")
    CELL_MODE = getattr(a, "cell", None) or "buf"
    NDR_MODE = getattr(a, "ndr", NDR_MODE)
    WIDE_LEVELS = getattr(a, "wide_levels", WIDE_LEVELS)
    raw = S.load(a.plan)
    # DIE-KV-93 11-08: the plan path resolves plan-relative hard-core pin tables (reset_tree.core_reset_targets);
    # without it a grid+explicit type with hard cores (KV hub_Eo astk) fell back to a repo-wide glob and refused
    P = S.Plan(raw, Path(a.plan).resolve())
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    T, tree = build(P, a.leaf_um, a.rep_um, a.core_early, window=a.window, aware_levels=a.aware_levels, pad=a.pad,
                    domain_corridors=getattr(a,"domain_corridors",False),
                    domain_clear_um=getattr(a,"domain_clear_um",8.64),
                    max_fanout=getattr(a, "max_fanout", 0) or 0, hop_bays=bool(getattr(a, "hop_bays", False)),
                    cell=CELL_MODE, block_nodes=[x for x in (getattr(a, "block_nodes", None) or "").split(",") if x],
                    leaf_pad=json.loads(Path(a.leaf_pad).read_text()) if getattr(a, "leaf_pad", None) else None)
    write_verilog(T, out / "ctree.v")
    write_spef(T, out / "ctree.spef")
    import hashlib
    tree["meta"]["plan"] = str(a.plan)
    tree["meta"]["plan_sha256"] = hashlib.sha256(Path(a.plan).read_bytes()).hexdigest()
    tree["meta"]["build_s"] = round(time.time() - t0, 1)
    (out / "tree.json").write_text(json.dumps(tree) + "\n")
    (out / "place.json").write_text(json.dumps(T.cells) + "\n")
    (out / "nets.json").write_text(json.dumps(dict(ports=T.ports, nets=T.nets)) + "\n")
    print(json.dumps(tree["meta"], indent=1))
    return 0


def find_libdir(arg=None):
    for d in [arg, os.environ.get("OT_ASAP7_NLDM"), "/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM",
              "~/.cache/opentallas/asap7_nldm", "~/.local/opentallas-pdk-asap7-platform/asap7/lib/NLDM"]:
        if d and Path(os.path.expanduser(d), "asap7sc7p5t_INVBUF_RVT_TT_nldm_220122.lib.gz").is_file():
            return os.path.expanduser(d)
    raise SystemExit("die_clock: no ASAP7 NLDM lib dir (--libdir)")


def cmd_sta(a):
    d = Path(a.dir).resolve()
    libdir = find_libdir(a.libdir)
    sta = os.path.expanduser("~/.local/opentallas-tools/bin/sta")
    sta = sta if Path(sta).is_file() else "sta"
    for c in a.corner:
        tcl = d / f"sta_{c}.tcl"
        tcl.write_text(sta_tcl(d, c, libdir))
        t0 = time.time()
        with open(d / f"sta_{c}.log", "w") as lf:
            rc = subprocess.call([sta, "-no_splash", "-exit", str(tcl)], stdout=lf, stderr=subprocess.STDOUT)
        print(f"{c}: exit {rc} {time.time() - t0:.1f}s")
        if rc:
            return rc
    return 0


# ----------------------------------------------------------------------------------------------------------- balance
R_DRV_KOHM = 0.12                       # BUFx24 effective drive (ASSUMED; only scales the pad step, STA closes it)
STAGE_PS = 15.0                         # BUFx24 intrinsic (ASSUMED; only scales the pad step, STA closes it)
INV_STAGE_PS = 9.0                      # CKINVDCx20 per stage at its own pin load (20-stage chain 9.8 TT / 8.0 FF)


def load_tree(d):
    T = Tree()
    nj = json.loads((Path(d) / "nets.json").read_text())
    T.ports = [tuple(p) for p in nj["ports"]]
    T.nets = nj["nets"]
    T.cells = json.loads((Path(d) / "place.json").read_text())
    return T


def pad_step(T, tree, arrs, pads, damp=0.9, max_step_um=600.0, take_back=False, corners=None):
    """one balance pass: every tap up to the latest tap of its leaf, every child subtree up to its latest sibling,
    by wire pads on the child's last leg segment (a tap's last chain segment).  arrs: [(tap arr, node arr)] per
    corner; the delta is the corner mean.  Returns the largest residual delta (ps) before this pass."""
    if THICK:
        return pad_delay(tree, arrs, pads, damp)
    nets = {n["name"]: n for n in T.nets}
    leaf_taps = defaultdict(list)
    tap_pad = {t["port"]: t["pad_nets"] for t in tree["taps"]}
    for t in tree["taps"]:
        leaf_taps[t["leaf"]].append(t["port"])

    early = {}
    if corners and tree["meta"].get("core_early") == "pad":
        early = {t["port"]: [tap_early(t, c) for c in corners] for t in tree["taps"] if t["early_ps"] > 0}

    def tap_a(p):
        e = early.get(p)
        return sum(ta[p] + (e[i] if e else 0.0) for i, (ta, _) in enumerate(arrs)) / len(arrs)
    memo = {}

    def smax(node):
        if node not in memo:
            v = [tap_a(p) for p in leaf_taps.get(node, ()) if all(p in ta for ta, _ in arrs)]
            v += [smax(k) for k, _ in tree["nodes"][node]["kids"]]
            memo[node] = max(v) if v else None
        return memo[node]
    sys.setrecursionlimit(100000)
    smax(tree["root_node"])
    worst = 0.0

    def sens(net, bi):
        L, layer, load, geo = nets[net]["branches"][bi]
        L += pads.get((net, bi), 0.0)
        r, c = layer_rc(layer, geo, net_leg_level(T, nets[net]))
        cl = TAP_LOAD_FF if load.startswith("port:") else (CLK_INV_CIN_FF if CELL_MODE == "inv" else BUF_CIN_FF)
        if L > max(geo, PAD_CAP_UM) + SNAKE_UM:      # the pad is now delay stages: one stage per SNAKE_UM
            r2, c2 = layer_rc(layer, min(geo, SNAKE_UM))
            S_ = SNAKE_UM
            return (STAGE_PS + R_DRV_KOHM * c2 * S_ + r2 * c2 * S_ * S_ / 2 + r2 * S_ * BUF_CIN_FF) / S_
        return R_DRV_KOHM * c + r * c * L + r * cl

    def elen(net, bi):
        return nets[net]["branches"][bi][0] + pads.get((net, bi), 0.0)

    inv = CELL_MODE == "inv"

    def dly(net, bi):
        """--cell inv: modelled delay of one padded branch as expand_pads builds it (the segment up to the cap, then
        PAIRS of delay stages sharing the rest).  The first um beyond the cap already costs one inverter pair, a step
        the per-um slope does not see (S81 smoke 12-06: a pass at slope only overshot, 4917 -> 1497 ps)."""
        L, layer, load, geo = nets[net]["branches"][bi]
        p = pads.get((net, bi), 0.0)
        tot = L + p
        r, c = layer_rc(layer, geo, net_leg_level(T, nets[net]))
        cl = TAP_LOAD_FF if load.startswith("port:") else CLK_INV_CIN_FF
        exc = max(0.0, min(p, tot - max(geo, PAD_CAP_UM)))
        b_ = tot - exc
        d_ = R_DRV_KOHM * c * b_ + r * c * b_ * b_ / 2 + r * b_ * cl
        if exc > 1e-6:
            m = 2 * math.ceil(exc / (2 * SNAKE_UM) - 1e-9)
            w = exc / m
            r2, c2 = layer_rc(layer, min(geo, SNAKE_UM))
            d_ += m * (INV_STAGE_PS + R_DRV_KOHM * c2 * w + r2 * c2 * w * w / 2 + r2 * w * CLK_INV_CIN_FF)
        return d_

    def add(targets, dps):
        """spread the pad over the leg / chain: always lengthen the currently shortest segment (keeps every segment
        short: slew), in steps of <= 50 um, until the delay deficit is covered."""
        targets = [tuple(t) for t in targets]
        need = damp * dps
        moved = 0.0
        while need > 1e-3 and moved < max_step_um * len(targets):
            net, bi = min(targets, key=lambda t: elen(*t))
            room = PAD_CAP_UM - elen(net, bi)
            if room > 1.0:                          # fill up to the cap first (normal NDR, slew)
                um = min(50.0, room, need / sens(net, bi))
            else:                                   # every segment full: grow the shortest
                um = min(50.0, need / sens(net, bi))
            if inv:
                d0 = dly(net, bi)
                pads[(net, bi)] = pads.get((net, bi), 0.0) + um
                need -= max(dly(net, bi) - d0, 1e-6)
            else:
                pads[(net, bi)] = pads.get((net, bi), 0.0) + um
                need -= um * sens(net, bi)
            moved += um
    def removable(targets):
        if inv:
            out_ = 0.0
            for t in map(tuple, targets):
                have = pads.get(t, 0.0)
                if have > 1e-6:
                    d1 = dly(*t)
                    pads[t] = 0.0
                    out_ += d1 - dly(*t)
                    pads[t] = have
            return out_
        return sum(pads.get(tuple(t), 0.0) * sens(*t) for t in targets)

    def rem(targets, dps):
        """take pad back (longest pad first) until the delay surplus is removed: pads are never a ratchet."""
        targets = [tuple(t) for t in targets]
        need = damp * dps
        while need > 1e-3:
            t = max(targets, key=lambda t: pads.get(t, 0.0))
            have = pads.get(t, 0.0)
            if have <= 1e-6:
                break
            um = min(50.0, have, need / sens(*t))
            d0 = dly(*t) if inv else 0.0
            pads[t] = have - um
            if pads[t] <= 1e-6:
                del pads[t]
            need -= max(d0 - dly(*t), 1e-6) if inv else um * sens(*t)
    # bottom-up: the level each node's members can all reach (the lowest common level once surplus pad is taken
    # back), then every member moves to it: kids by their leg pads, taps by their chain pads
    level = {}

    def members(node):
        out = [(level[k], targets) for k, targets in tree["nodes"][node]["kids"] if level.get(k) is not None]
        out += [(tap_a(p), tap_pad[p]) for p in leaf_taps.get(node, ()) if all(p in ta for ta, _ in arrs)]
        return out

    order = []

    def walk(node):
        for k, _ in tree["nodes"][node]["kids"]:
            walk(k)
        mm = members(node)
        level[node] = max((v - (removable(t) if take_back else 0.0) for v, t in mm), default=None) if mm else None
        if mm:
            level[node] = max(level[node], min(v for v, _ in mm))
            order.append(node)
    walk(tree["root_node"])
    for node in order:
        mm = members(node)
        vals = [v for v, _ in mm]
        worst = max(worst, max(vals) - min(vals))
        L = level[node]
        for v, t in mm:
            if L - v > 0.05:
                add(t, L - v)
            elif v - L > 0.05:
                rem(t, v - L)
    return worst


def eff_skew(tree, corner, tarr):
    """tap skew of the effective flop clock: arrival + the core tap's early shift at that corner (core_early pad)."""
    pad_ = tree["meta"].get("core_early") == "pad"
    v = [tarr[t["port"]] + (tap_early(t, corner) if pad_ else 0.0) for t in tree["taps"] if t["port"] in tarr]
    return round(max(v) - min(v), 2) if v else 0.0


def cmd_run(a):
    """build + STA-driven wire-pad balance (iterations) + final STA + report: the full die clock step."""
    cmd_build(a)
    return balance(a, Path(a.out)) or tapwin_gate(a, Path(a.out))


def cmd_balance(a):
    """the balance + report of `run` on an already built DIR (tree.json / place.json / nets.json): a second attempt
    with other balance settings never repeats the build (QC r002p: build 1 h).  --resume starts from DIR/pads.json."""
    global CELL_MODE, NDR_MODE, WIDE_LEVELS, THICK
    out = Path(a.dir)
    meta = json.loads((out / "tree.json").read_text())["meta"]
    THICK = bool(meta.get("thick"))
    CELL_MODE = meta.get("cell_mode", "buf")
    NDR_MODE = "4w" if str(meta.get("ndr", "")).startswith("4W") else "2w"
    WIDE_LEVELS = int(a.wide_levels if getattr(a, "wide_levels", None) is not None else 0)
    a.out = a.dir
    pads = {}
    if getattr(a, "resume", False):
        pads = {(n, int(bi)): float(v) for n, bi, v in json.loads((out / "pads.json").read_text())}
    return balance(a, out, pads) or tapwin_gate(a, out)


def measured_windows(out, corners):
    """{partition: {kit port: ps}}: the window every tap needs, as die_sta_related --kit-window-out measures it"""
    import dieclock_arrivals as DA
    import die_sta_related as R
    old, R.CPPR_LCA = R.CPPR_LCA, True
    try:
        need = {}
        for c in corners:
            res, miss = DA.export(out, c)
            if miss:
                raise ValueError(f"{miss} taps without an arrival at {c}")
            by = defaultdict(dict)
            for t in res["taps"]:
                by[t["part"]][t["port"]] = t
            for tp in by.values():
                pairs = [(p, q, "intra") for p in tp for q in tp if p != q]
                for (part, port), v in R.kit_port_needs([pairs], tp, res["cppr_node_range_ps"]).items():
                    d = need.setdefault(part, {})
                    d[port] = max(d.get(port, 0.0), float(math.ceil(max(0.0, v) - 1e-9)))
        return need
    finally:
        R.CPPR_LCA = old


def tapwin_gate(a, out):
    """--tapwin: DIR/kit_windows.json + tapwin_check.py against the plan's windows; 1 = a type is outside its window or unmeasured"""
    if not getattr(a, "tapwin", False):
        return 0
    import tapwin_check
    ptype = {p["name"]: p["type"] for p in S.load(a.plan)["partitions"]}
    per = {}
    for part, ports in measured_windows(out, a.corner).items():
        d = per.setdefault(ptype[part], {})
        for p, v in ports.items():
            d[p] = max(d.get(p, 0.0), v)
    f = out / "kit_windows.json"
    f.write_text(json.dumps(dict(source="die_clock.py --tapwin (die tree on exact RC, OpenSTA)", corners=a.corner, per_port_ps=per)) + "\n")
    return tapwin_check.main(["--plan", str(a.plan), "--measured", str(f), "--out", str(out / "tapwin_check.json")])


def balance(a, out, pads=None):
    T = load_tree(out)
    tree = json.loads((out / "tree.json").read_text())
    pads = dict(pads or {})
    hist = []
    best = None
    def emit(pads):
        E, st = expand_pads(T, pads)
        write_verilog(E, out / "ctree.v")
        write_spef(E, out / "ctree.spef")
        return st
    for it in range(a.iters + 1):
        st = emit(pads)
        rc = cmd_sta(argparse.Namespace(dir=str(out), corner=a.corner, libdir=a.libdir))
        if rc:
            return rc
        arrs = [read_arr(out / f"arr_{c}.txt") for c in a.corner]
        sk = {c: eff_skew(tree, c, x[0]) for c, x in zip(a.corner, arrs)}
        hist.append(dict(iter=it, tap_skew_ps=sk, pads=len(pads), pad_um=round(sum(pads.values()), 1), stages=st))
        print(json.dumps(hist[-1]))
        if best is None or max(sk.values()) < best[0]:
            best = (max(sk.values()), it, dict(pads))
        if it == a.iters or max(sk.values()) <= a.stop_ps:
            break
        pad_step(T, tree, [(x[0], x[3]) for x in arrs], pads, take_back=getattr(a, "take_back", False),
                 corners=a.corner, max_step_um=float(getattr(a, "max_step_um", None) or 600.0),
                 damp=float(getattr(a, "damp", None) or 0.9))
        (out / "pads.json").write_text(json.dumps([[k[0], k[1], round(v, 3)] for k, v in sorted(pads.items())]) + "\n")
    if best[1] != hist[-1]["iter"]:                 # keep the best iteration (the loop may oscillate)
        pads = best[2]
        st = emit(pads)
        cmd_sta(argparse.Namespace(dir=str(out), corner=a.corner, libdir=a.libdir))
        hist.append(dict(iter=f"best={best[1]}", tap_skew_ps=best[0]))
    tree["meta"]["balance"] = hist
    tree["meta"]["pads"] = len(pads)
    tree["meta"]["pad_um"] = round(sum(pads.values()), 1)
    tree["meta"]["delay_stages"] = st
    (out / "tree.json").write_text(json.dumps(tree) + "\n")
    (out / "pads.json").write_text(json.dumps([[k[0], k[1], round(v, 3)] for k, v in sorted(pads.items())]) + "\n")
    return cmd_report(argparse.Namespace(**{**vars(a), "dir": str(out)}))


# ------------------------------------------------------------------------------------------------------------ report
def read_arr(f):
    tarr, tmin, slew, narr = {}, {}, {}, {}
    for ln in Path(f).read_text().splitlines():
        x = ln.split()
        if len(x) < 4:
            continue
        try:
            v = [float(z) for z in x[2:]]
        except ValueError:
            continue
        if x[0] == "T":
            tarr[x[1]], tmin[x[1]] = v[0], v[1]
            if len(v) > 2:
                slew[x[1]] = v[2]
        elif x[0] == "N":
            narr[x[1]] = v[0]
    return tarr, tmin, slew, narr


def read_edges(f):
    """{tap port: dict(rise=(late, early, slew), fall=(late, early, slew))} from the T / F rows (both source edges)."""
    out = {}
    for ln in Path(f).read_text().splitlines():
        x = ln.split()
        if len(x) < 4 or x[0] not in ("T", "F"):
            continue
        try:
            v = [float(z) for z in x[2:]]
        except ValueError:
            continue
        out.setdefault(x[1], {})["rise" if x[0] == "T" else "fall"] = (v[0], v[1], v[2] if len(v) > 2 else None)
    return out


def pulse_widths(edges, period_ps=None):
    """worst clock pulse at the taps: high = T/2 + fall_early - rise_late, low = T/2 + rise_early - fall_late (the
    edge delays are measured from their own source edge).  -> dict (None when the file has no F rows)."""
    period_ps = PERIOD_PS if period_ps is None else period_ps
    hi, lo = [], []
    for p, e in edges.items():
        if "rise" not in e or "fall" not in e:
            continue
        hi.append((period_ps / 2 + e["fall"][1] - e["rise"][0], p))
        lo.append((period_ps / 2 + e["rise"][1] - e["fall"][0], p))
    if not hi:
        return None
    return dict(taps=len(hi), high_min_ps=round(min(hi)[0], 3), high_min_tap=min(hi)[1], low_min_ps=round(min(lo)[0], 3),
                low_min_tap=min(lo)[1], nonpositive=sum(1 for (h, _), (l, _) in zip(hi, lo) if h <= 0 or l <= 0),
                fall_minus_rise_ps=[round(min(e["fall"][0] - e["rise"][0] for e in edges.values() if len(e) == 2), 3),
                                    round(max(e["fall"][0] - e["rise"][0] for e in edges.values() if len(e) == 2), 3)])


def read_violations(log):
    """max slew / max capacitance violators of an sta_<C>.log (report_check_types -violators).  -> dict or None"""
    if not Path(log).is_file():
        return None
    out = {"max slew": [0, 0.0], "max capacitance": [0, 0.0]}
    kind = None
    for ln in Path(log).read_text().splitlines():
        s_ = ln.strip()
        if s_ in out:
            kind = s_
        elif kind and "(VIOLATED)" in ln:
            x = ln.split()
            out[kind][0] += 1
            try:
                out[kind][1] = max(out[kind][1], float(x[2]))
            except (ValueError, IndexError):
                pass
    return dict(max_slew_violations=out["max slew"][0], max_slew_worst_ps=round(out["max slew"][1], 2),
                max_cap_violations=out["max capacitance"][0], max_cap_worst_ff=round(out["max capacitance"][1], 2))


def read_node_ranges(path):
    """Read both extrema of each shared tree node. Legacy read_arr callers
    retain their four-result API; report credit must not discard N's min."""
    out = {}
    for line in Path(path).read_text().splitlines():
        fields = line.split()
        if len(fields) >= 4 and fields[0] == 'N':
            try:
                late, early = map(float, fields[2:4])
            except ValueError:
                continue
            if math.isfinite(late) and math.isfinite(early):
                out[fields[1]] = (late, early)
    return out


def pair_clock_damage(launch_late, launch_early, capture_late, capture_early, shared_range=0.0):
    """Early/late pair damage with only the physically shared prefix credited.
    Equal late arrivals alone do not close skew. No OCV percentage is added:
    these extrema already come from the native corner's timing analysis."""
    values = (launch_late, launch_early, capture_late, capture_early, shared_range)
    if not all(math.isfinite(v) for v in values):
        raise ValueError('nonfinite physical clock arrival')
    if launch_late + 1e-3 < launch_early or capture_late + 1e-3 < capture_early:
        raise ValueError('clock early arrival exceeds late arrival')
    credit = min(max(0.0, shared_range), max(0.0, launch_late-launch_early),
                 max(0.0, capture_late-capture_early))
    setup = launch_late-capture_early-credit
    hold = capture_late-launch_early-credit
    return dict(setup_damage_ps=setup, hold_damage_ps=hold,
                cppr_credit_ps=credit, max_damage_ps=max(0.0, setup, hold))


def seam_pairs(P, taps_by_part):
    """{(launch port, capture port): bits} from every abutted port bit: nearest src-part tap / dst-part tap to the pin
    (the stand-in and kit nearest-tap rule)."""
    pairs = defaultdict(int)
    for pid, pr in P.ports.items():
        a, b = pr["src"]["part"], pr["dst"]["part"]
        if S.DIE_PART in (a, b) or a not in taps_by_part or b not in taps_by_part:
            continue
        ra = P.rect(a)
        f = pr["face"]
        memo = {}
        for _, _, c in P.port_pins(pid):
            q = round(c / 4.32)
            if q in memo:
                pairs[memo[q]] += 1
                continue
            pt = ((ra[2] if f == "E" else ra[0]), c) if f in "EW" else (c, (ra[3] if f == "N" else ra[1]))
            ta = min(taps_by_part[a], key=lambda t: abs(t["xy"][0] - pt[0]) + abs(t["xy"][1] - pt[1]))
            tb = min(taps_by_part[b], key=lambda t: abs(t["xy"][0] - pt[0]) + abs(t["xy"][1] - pt[1]))
            memo[q] = (ta["port"], tb["port"], pid)
            pairs[memo[q]] += 1
    return pairs


def intra_pairs(taps_by_part, pitch=400.0):
    """neighbouring taps of one partition (flops near a tap-cell border talk across taps): Manhattan <= 1.5 pitch."""
    out = []
    for part, tl in taps_by_part.items():
        for i in range(len(tl)):
            for j in range(i + 1, len(tl)):
                a, b = tl[i], tl[j]
                if abs(a["xy"][0] - b["xy"][0]) + abs(a["xy"][1] - b["xy"][1]) <= 1.5 * pitch:
                    out.append((a["port"], b["port"], part))
    return out


def pctl(v, q):
    if not v:
        return None
    v = sorted(v)
    return v[min(len(v) - 1, int(math.ceil(q * len(v))) - 1)]


def pulse_check(a, d):
    """PULSE-CHECK 12-25 (COORD, hard on all four dies): clock_pulse.check on the arrivals of DIR"""
    try:
        libdir = find_libdir(getattr(a, "libdir", None))
    except SystemExit:
        libdir = None                                   # no libraries on this host: the check says so and fails
    return clock_pulse.check(d, libdir, sram=getattr(a, "sram", None), plan=a.plan, block_ps=getattr(a, "block_ps", None),
                             noise_ps=getattr(a, "noise_ps", None), margin_ps=getattr(a, "margin_ps", clock_pulse.MARGIN_PS), period_ps=PERIOD_PS)


def cmd_report(a):
    d = Path(a.dir)
    P = S.Plan(S.load(a.plan), Path(a.plan).resolve())
    tree = json.loads((d / "tree.json").read_text())
    taps = tree["taps"]
    by_port = {t["port"]: t for t in taps}
    taps_by_part = defaultdict(list)
    for t in taps:
        taps_by_part[t["part"]].append(t)
    paths = {t["port"]: t["path"] for t in taps}
    sp = seam_pairs(P, taps_by_part)
    ip = intra_pairs(taps_by_part, float(P.budgets.get("tap_pitch_um", 400.0)))
    res = dict(meta=tree["meta"], gate_ps=GATE_PS, target_ps=TARGET_PS, corners={})
    for corner in ("SS", "TT", "FF"):
        f = d / f"arr_{corner}.txt"
        if not f.is_file():
            continue
        tarr, tmin, slew, narr = read_arr(f)
        node_ranges = read_node_ranges(f)
        cellarr = {}
        for k, v in narr.items():
            cellarr[k] = v
        ins = sorted(tarr.values())
        cr = dict(taps=len(ins), insertion_max_ps=round(ins[-1], 2), insertion_min_ps=round(ins[0], 2),
                  tap_skew_ps=round(ins[-1] - ins[0], 2), tap_slew_max_ps=round(max(slew.values()), 2) if slew else None)
        cr["pulse"] = pulse_widths(read_edges(f))
        cr["electrical"] = read_violations(d / f"sta_{corner}.log")
        early = [t for t in taps if t["early_ps"] > 0]
        if early:
            std = [tarr[t["port"]] for t in taps if t["early_ps"] == 0 and t["port"] in tarr]
            ref = max(std) if std else ins[-1]
            err = [abs((ref - tarr[t["port"]]) - tap_early(t, corner)) for t in early if t["port"] in tarr]
            cr["core_early_err_max_ps"] = round(max(err), 2) if err else None
            # per declared core value (CORELAT): delivered early shift vs contract at this corner
            grp = defaultdict(list)
            for t in early:
                if t["port"] in tarr:
                    grp[round(tap_early(t, corner), 2)].append(ref - tarr[t["port"]])
            cr["core_early_by_contract"] = {f"{k:g}": dict(taps=len(v), delivered_min_ps=round(min(v), 2),
                                                          delivered_max_ps=round(max(v), 2)) for k, v in sorted(grp.items())}
            cr["eff_tap_skew_ps"] = eff_skew(tree, corner, tarr)

        def lca_arr(pa, pb):
            A, B = paths[pa], paths[pb]
            k = 0
            while k < min(len(A), len(B)) and A[k] == B[k]:
                k += 1
            # deepest common NODE buffer with a measured arrival
            for c in reversed(A[:k]):
                if c in cellarr:
                    return c, cellarr[c]
            return None, 0.0

        def eff(port, early=False):
            # effective flop clock: a core tap's early shift is paid back by the core insertion (contract)
            return (tmin if early else tarr)[port] + (tap_early(by_port[port], corner) if tree["meta"].get("core_early") == "pad" else 0.0)

        def rows_of(pairs, weight=None):
            rows = []
            for key in pairs:
                pa, pb = key[0], key[1]
                if pa not in tarr or pb not in tarr:
                    continue
                nom = eff(pb) - eff(pa)
                lc, la = lca_arr(pa, pb)
                ua, ub = tarr[pa] - la, tarr[pb] - la
                r = dict(launch=pa, capture=pb, where=key[2], nominal_ps=round(nom, 2), lca=lc,
                         uncommon_ps=round(max(ua, ub), 1), bits=(weight or {}).get(key, 1))
                shared = node_ranges.get(lc)
                credit = max(0.0, shared[0]-shared[1]) if shared else 0.0
                r.update(pair_clock_damage(eff(pa), eff(pa, True), eff(pb), eff(pb, True), credit))
                r['common_range_available'] = shared is not None
                for k in OCV:
                    r[f"ocv{int(k * 100)}_ps"] = round(max(abs(ub * (1 - k) - ua * (1 + k)), abs(ub * (1 + k) - ua * (1 - k))), 1)
                rows.append(r)
            return rows
        for nm, rows in (("seam", rows_of(list(sp), sp)), ("intra", rows_of(ip))):
            av = [r["max_damage_ps"] for r in rows]
            nominal = [abs(r["nominal_ps"]) for r in rows]
            bits = [r["bits"] for r in rows]
            s = dict(pairs=len(rows), bits=sum(bits), metric="early_late_shared_prefix_credit",
                     nominal_max_abs_ps=round(max(nominal), 2) if nominal else None,
                     gate_max_ps=max(av) if av else None,
                     max_abs_ps=round(max(av), 2) if av else None,
                     max_pos_ps=round(max(r["hold_damage_ps"] for r in rows), 2) if rows else None,
                     min_neg_ps=round(-max(r["setup_damage_ps"] for r in rows), 2) if rows else None,
                     p99_abs_ps=round(pctl(av, 0.99), 2) if av else None,
                     over_gate=sum(1 for x in av if x > GATE_PS), over_target=sum(1 for x in av if x > TARGET_PS))
            for k in OCV:
                key = f"ocv{int(k * 100)}_ps"
                v = [r[key] for r in rows]
                s[f"{key}_max_info"] = max(v) if v else None
                s[f"{key}_p99_info"] = pctl(v, 0.99)
            s["worst"] = sorted(rows, key=lambda r: -r["max_damage_ps"])[:10]
            s["worst_ocv_info"] = sorted(rows, key=lambda r: -r[f"ocv{int(OCV[-1] * 100)}_ps"])[:5]
            cr[nm] = s
        res["corners"][corner] = cr
        mn = ins[0]
        br = dict(model="die_clock", corner=corner, core_early=tree["meta"].get("core_early"), parts={})
        for t in taps:
            if t["port"] in tarr:
                br["parts"].setdefault(t["part"], dict(taps={}))["taps"][t["tap"]] = dict(
                    offset_ps=round(eff(t["port"]) - mn, 3), arrival_ps=round(tarr[t["port"]], 3))
        (d / f"spine_{corner}.json").write_text(json.dumps(br) + "\n")
    v = {}
    for c in ("TT", "FF"):
        cr = res["corners"].get(c)
        if not cr:
            v[c] = "NOT RUN"
            continue
        m = max(cr["seam"]["gate_max_ps"] or 0, cr["intra"]["gate_max_ps"] or 0)
        # OWNER 12.25: related-pair skew is a TARGET, never a FAIL; the die clock gate is die_sta_related pair slack
        v[c] = dict(pair_skew_max_ps=m, gate="PASS" if m <= GATE_PS else "WARN", gate_role="skew TARGET (WARN only, "
                    "OWNER 12.25; die clock gate = die_sta_related summary.die_clock_gate)",
                    target="MET" if m <= TARGET_PS else "MISSED")
    res["verdict"] = v
    res["pulse_check"] = pulse_check(a, d)
    (d / "clock_report.json").write_text(json.dumps(res, indent=1) + "\n")
    short = {c: {k: (x if not isinstance(x, dict) else {kk: vv for kk, vv in x.items() if kk not in ("worst", "worst_ocv_info")})
                 for k, x in cr.items()} for c, cr in res["corners"].items()}
    print(json.dumps(dict(verdict=v, corners=short), indent=1))
    print("\n".join(clock_pulse.lines(res["pulse_check"])), flush=True)
    return int(res["pulse_check"]["verdict"] == "FAIL")           # everything above is written either way


# ------------------------------------------------------------------------------------------------------------ render
def cmd_render(a):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    d = Path(a.dir)
    P = S.Plan(S.load(a.plan), Path(a.plan).resolve())
    cells = json.loads((d / "place.json").read_text())
    tree = json.loads((d / "tree.json").read_text())
    rep = json.loads((d / "clock_report.json").read_text()) if (d / "clock_report.json").is_file() else None
    fig, ax = plt.subplots(figsize=(14, 14 * P.H / P.W))
    for n in P.parts:
        x0, y0, x1, y1 = P.rect(n)
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, lw=0.3, ec="0.6"))
    for r in keepouts(P):
        ax.add_patch(Rectangle((r[0], r[1]), r[2] - r[0], r[3] - r[1], fc="tan", ec="none", alpha=0.5))
    nj=json.loads((d / "nets.json").read_text())
    routed=any(n.get("routes") for n in nj["nets"])
    if routed:
        for rect,name in phy_domains(P):
            ax.add_patch(Rectangle((rect[0],rect[1]),rect[2]-rect[0],rect[3]-rect[1],
                                   fc="magenta",ec="purple",alpha=0.25))
        for net in nj["nets"]:
            for points in net.get("routes",[]):
                if len(points)>1:ax.plot([q[0] for q in points],[q[1] for q in points],lw=0.35,c="tab:blue")
    for k, nd in ([] if routed else tree["nodes"].items()):
        for kid, _ in nd.get("kids", []):
            pth = tree["nodes"][kid]["path"]
            leg = [c for c in pth[len(nd["path"]) - 1:] if c in cells]
            for u, w in zip(leg, leg[1:]):
                L = abs(cells[u]["x"] - cells[w]["x"]) + abs(cells[u]["y"] - cells[w]["y"])
                ax.plot([cells[u]["x"], cells[w]["x"]], [cells[u]["y"], cells[w]["y"]], "-",
                        lw=1.2 if L > WIDE_UM else 0.5, c="tab:red" if L > WIDE_UM else "tab:blue")
    arr = {}
    if (d / "arr_TT.txt").is_file():
        arr = read_arr(d / "arr_TT.txt")[0]
    xs = [t["xy"][0] for t in tree["taps"]]
    ys = [t["xy"][1] for t in tree["taps"]]
    cs = [arr.get(t["port"], 0) for t in tree["taps"]]
    sc = ax.scatter(xs, ys, c=cs, s=3, cmap="viridis")
    if arr:
        fig.colorbar(sc, ax=ax, shrink=0.6, label="tap arrival TT (ps)")
    dm = [c for c in cells.values() if c["kind"] == "dummy"]
    ax.scatter([c["x"] for c in dm], [c["y"] for c in dm], s=2, c="r", marker="x")
    ax.set_xlim(0, P.W)
    ax.set_ylim(0, P.H)
    ax.set_aspect("equal")
    m = tree["meta"]
    t = (f"{Path(a.plan).parent.name}: die clock H-tree {m['levels']} levels (leaf {m['leaf_um']:g} um), "
         f"{m['taps']} taps, {m['cells']} cells, wire {m['wire_um'] / 1e6:.2f} m + pads {m.get('pad_um', 0) / 1e6:.2f} m; "
         f"red = hop > {WIDE_UM:g} um (4W NDR), x = dummy load")
    if rep and "TT" in rep["corners"]:
        cr = rep["corners"]["TT"]
        t += (f"\nTT insertion {cr['insertion_max_ps']} ps, tap skew {cr['tap_skew_ps']} ps, pair skew max seam "
              f"{cr['seam']['max_abs_ps']} / intra {cr['intra']['max_abs_ps']} ps, tap slew max {cr['tap_slew_max_ps']} ps")
    ax.set_title(t, fontsize=9)
    out = Path(a.out) if a.out else d / "die_clock.png"
    fig.savefig(out, dpi=a.dpi, bbox_inches="tight")
    print(out)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("plan")
    b.add_argument("--out", required=True)
    b.add_argument("--leaf-um", type=float, default=1000.0)
    b.add_argument("--rep-um", type=float, default=450.0)
    b.add_argument("--core-early", choices=("off", "pad"), default="off")
    b.add_argument("--window", type=float, default=SPLIT_WINDOW)
    b.add_argument("--leaf-pad", help="pad=leg: JSON {leaf node cell: extra um on its own leg} (region equalisation)")
    b.add_argument("--pad", choices=("sta", "level", "leg"), default="sta",
                   help="leg = wire balance by construction: every H-tree leg padded to its level's longest leg (water-fill over its segments), last mile padded to the longest chain of its OWN region (local balance)")
    b.add_argument("--domain-corridors", action="store_true", help="route outside full PHY PG domains; real mixed-layer RC")
    b.add_argument("--domain-clear-um", type=float, default=8.64)
    b.add_argument("--aware-levels", type=int, default=AWARE_LEVELS)
    b.add_argument("--wide-levels", type=int, default=0, help="trunk + top N H-tree levels on the 8W NDR")
    b.add_argument("--ndr", choices=("2w", "4w"), default="2w", help="die-tree wire NDR: 2w (default; 4W only > WIDE_UM) or 4w everywhere")
    b.add_argument("--cell", choices=("buf", "inv"), default="buf", help="tree cell: buf (BUFx24, default) or inv (CKINVDCx20, polarity by construction)")
    b.add_argument("--max-fanout", type=int, default=0, help="largest pin count of one net (0 = off): balanced leaf sub-driver tree")
    b.add_argument("--thick", action="store_true", help="the die tree on M12 / M13 (stack13), balance by delay stages; use --rep-um 1600")
    b.add_argument("--hop-bays", action="store_true", help="cut every hop > 1.15 rep_um with repeaters, also on keep-outs (recorded as bays)")
    b.add_argument("--block-nodes", metavar="PREFIX[,PREFIX]", help="types with one common clock node per block, branched late (e.g. street,phy_bridge)")
    u = sub.add_parser("run")
    u.add_argument("plan")
    u.add_argument("--out", required=True)
    u.add_argument("--leaf-um", type=float, default=1000.0)
    u.add_argument("--rep-um", type=float, default=450.0)
    u.add_argument("--core-early", choices=("off", "pad"), default="off")
    u.add_argument("--window", type=float, default=SPLIT_WINDOW)
    u.add_argument("--pad", choices=("sta", "level", "leg"), default="sta")
    u.add_argument("--domain-corridors", action="store_true", help="route outside full PHY PG domains; real mixed-layer RC")
    u.add_argument("--domain-clear-um", type=float, default=8.64)
    u.add_argument("--aware-levels", type=int, default=AWARE_LEVELS)
    u.add_argument("--wide-levels", type=int, default=0, help="trunk + top N H-tree levels on the 8W NDR")
    u.add_argument("--ndr", choices=("2w", "4w"), default="2w", help="die-tree wire NDR: 2w (default; 4W only > WIDE_UM) or 4w everywhere")
    u.add_argument("--cell", choices=("buf", "inv"), default="buf", help="tree cell: buf (BUFx24, default) or inv (CKINVDCx20, polarity by construction)")
    u.add_argument("--max-fanout", type=int, default=0, help="largest pin count of one net (0 = off): balanced leaf sub-driver tree")
    u.add_argument("--thick", action="store_true", help="the die tree on M12 / M13 (stack13), balance by delay stages; use --rep-um 1600")
    u.add_argument("--hop-bays", action="store_true", help="cut every hop > 1.15 rep_um with repeaters, also on keep-outs (recorded as bays)")
    u.add_argument("--block-nodes", metavar="PREFIX[,PREFIX]", help="types with one common clock node per block, branched late (e.g. street,phy_bridge)")
    u.add_argument("--corner", action="append")
    u.add_argument("--tapwin", action="store_true", help="hard stop: every type inside the tap window of the plan, every type measured (tapwin_check.py)")
    u.add_argument("--libdir")
    u.add_argument("--iters", type=int, default=10)
    u.add_argument("--take-back", action="store_true",
                   help="balance may take surplus pad back (lower insertion; oscillates on very unbalanced trees)")
    u.add_argument("--stop-ps", type=float, default=2.0)
    u.add_argument("--max-step-um", type=float, default=600.0, help="largest pad added to one segment per balance pass")
    u.add_argument("--damp", type=float, default=0.9, help="share of the measured deficit a balance pass pads")
    k = sub.add_parser("balance", help="balance + report on a built DIR (no rebuild)")
    k.add_argument("dir")
    k.add_argument("--plan", required=True)
    k.add_argument("--corner", action="append")
    k.add_argument("--tapwin", action="store_true", help="hard stop: every type inside the tap window of the plan, every type measured (tapwin_check.py)")
    k.add_argument("--libdir")
    k.add_argument("--iters", type=int, default=10)
    k.add_argument("--take-back", action="store_true")
    k.add_argument("--stop-ps", type=float, default=2.0)
    k.add_argument("--max-step-um", type=float, default=600.0)
    k.add_argument("--damp", type=float, default=0.9)
    k.add_argument("--wide-levels", type=int, default=None)
    k.add_argument("--resume", action="store_true", help="start from DIR/pads.json")
    s = sub.add_parser("sta")
    s.add_argument("dir")
    s.add_argument("--corner", action="append")
    s.add_argument("--libdir")
    r = sub.add_parser("report")
    r.add_argument("dir")
    r.add_argument("--plan", required=True)
    r.add_argument("--libdir")
    for x in (u, k, r):
        clock_pulse.add_args(x)
    g = sub.add_parser("render")
    g.add_argument("dir")
    g.add_argument("--plan", required=True)
    g.add_argument("--out")
    g.add_argument("--dpi", type=int, default=110)
    a = ap.parse_args(argv)
    if a.cmd in ("sta", "run", "balance") and not a.corner:
        a.corner = ["TT", "FF"]
    return dict(build=cmd_build, run=cmd_run, sta=cmd_sta, report=cmd_report, render=cmd_render,
                balance=cmd_balance)[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
