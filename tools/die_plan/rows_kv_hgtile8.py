#!/usr/bin/env python3
"""rows_kv_hgtile8.py PLAN_IN PLAN_OUT REPORT [--types REGEX] [--keep-counts] [--ectl-width UM] [--tools DIE_PLAN_TOOLS]
    [--plan-dir PLAN_OF_RECORD] [--root SOURCE_TREE]
    [--core-delta DELTA.json ...]   (KV-AREA-HGTILE 12-08)

Re-tile every KV head-group type from 4 columns x 4 head ranks to 8 columns x 2 rows, inside the x-stretched outline of PLAN_IN
(3818.88 x 1520.64, rows_kv_hgxy.py).  The outline, every port / feed-through face window and every die-level object stay as in
PLAN_IN, so west and east instances stay one type.  Inert until a gate names it.  Run with cwd = the source tree (core LEFs).

Rules (by geometry, no instance names):
  heads = hard cores >= 200 x 200 um (4 columns of 4); ectl = >= 150 x 150; astk = >= 150 wide, >= 100 high; the rest = landing
  macros.  Old column c, rank k (bottom = 0) -> row k//2, column 2 * PAIR_COL[c//2][k] + c%2: the left / right partner of a head
  stays its neighbour.  Head pairs go to the column pair of PAIR_COL; the four ECTL quarters stand side by side in the middle
  band at the block centre (q1 q0 left of the mid street, q2 q3 right); astk c on top of column pair c.  A bottom-row head with its heavy pin face south is mirrored.
  Mid street >= 103.68 um between columns 4 and 5 and four 30.24 um strips for die clock cells: no core, landing or register seat.
  Landing macros stand off die sides and cores, never between head pin faces.  Soft seats move with the core they stand next to.
Default adds feed-through / station registers so no in-type hop exceeds 405 um; --keep-counts keeps every count (netlist kept).
With --tools: added clock taps are re-seated under the kit's own legality test and the tap solve must pass.
With --tools (a full plan): die hops > 405 um get stations (rows_kv_hgstrip.refit_insert) and the latency table is re-derived.
A station / feed-through bank over 500 bits with plan sites is seated as a 100 um band, rows half used, 15 um off every macro.
Kit inputs: REPORT.tcl.d/<type>.tcl = head face bands (never over a plan landing area).  --ectl-width lays the ECTL quarters out at that width (default: the plan's outlines); each keeps >= 34.56 um to its neighbours.
Die clock / reset bays are the die's
block deliverable: generate the kit with OT_GEN_DIE_BAYS=1 (die_bays.py), no bay geometry of this row.
"""
import copy
import heapq
import json
import math
import os
import re
import sys
from pathlib import Path

G = 8.64
HEAD_W = 200.0
M0, MT = 129.6, 43.2          # bottom / top margin (S-edge landings stand under the pinless S faces of row A)
STREET = 103.68               # mid street free of cores, landings and register seats
STREET_EXTRA = 86.4           # mid channel = other channels + this
STRIP = 30.24                 # other die-clock strips
REACH = 405.0
ANCHOR = 150.0                # a seat this close to a hard core rides with it
FACE = 6.0                    # points this close to the outline belong to the face window
LAND_CLEAR = 34.56            # landing to any core: covers the demand rule for the loaded faces (893 pins -> 33.8 um)
SEAT_HEAD_CLEAR = 20.0        # register seats / banks start this far off a head (the cell-free band is 15 um)
FLIP_X = {"R0": "MX", "MX": "R0", "MY": "R180", "R180": "MY"}
MIN_CHANNEL = 150.0
CLEAR = 2.16                  # seats stay this far off a hard core
EDGE_NS = 25.92               # same for a landing at the S / N die side (654 pins -> 24 um target)
EDGE = 32.0                   # PD-LINT: a macro pin face at a die side stands this far inside the core edge (4.32)
CORE_EDGE = 4.32
# die clock / reset repeater bays are NOT this row's geometry: the die's block deliverable tools/die_plan/die_bays.py
BAY_MODEL = "tools/die_plan/die_bays.py: OT_GEN_DIE_BAYS=1 at kit generation (3.24 x 0.81 um bays on a 69.12 um lattice)"


def lat(v, g=G):
    return round(math.floor(v / g + 1e-6) * g, 4)


def lat_up(v, g=G):
    return round(math.ceil(v / g - 1e-6) * g, 4)


def box(c):
    (x, y), (w, h) = c["origin_um"], c["outline_um"]
    return (x, y, x + w, y + h)


def gap(a, b):
    """edge gap of two boxes (<0 = overlap)"""
    dx = max(b[0] - a[2], a[0] - b[2])
    dy = max(b[1] - a[3], a[1] - b[3])
    if dx < 0 and dy < 0:
        return max(dx, dy)
    return math.hypot(max(dx, 0), max(dy, 0))


def pdist(p, b):
    return math.hypot(max(b[0] - p[0], 0, p[0] - b[2]), max(b[1] - p[1], 0, p[1] - b[3]))


def parts_of(t):
    out = []
    for ct in t.get("contents") or []:
        for q in ct.get("physical_parts") or []:
            if q.get("origin_um") and q.get("outline_um"):
                out.append(box(q))
    return out


def classify(cores):
    heads, ectl, astk, land = [], [], [], []
    for i, c in enumerate(cores):
        w, h = c["outline_um"]
        if w >= HEAD_W and h >= HEAD_W:
            heads.append(i)
        elif w >= 150 and h >= 150:
            ectl.append(i)
        elif w >= 150 and h >= 100:
            astk.append(i)
        else:
            land.append(i)
    return heads, ectl, astk, land


def ns_pins(c, root="."):
    """(signal pins on the S face, on the N face) of a hard core as placed; None when its LEF is not readable"""
    try:
        text = (Path(root) / c["lef"]).read_text()
    except (KeyError, OSError):
        return None
    m = re.search(r"SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", text)
    h = float(m.group(2))
    s = n = 0
    for p in re.finditer(r"PIN\s+(\S+)(.*?)END\s+\1\s", text, re.S):
        body = p.group(2)
        if re.search(r"USE\s+(POWER|GROUND)", body):
            continue
        r = re.search(r"RECT\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)", body)
        if not r:
            continue
        y = (float(r.group(2)) + float(r.group(4))) / 2
        s += y < 3
        n += y > h - 3
    return (n, s) if c.get("orient", "R0") in ("MX", "R180") else (s, n)


# head pair (head group g = old column // 2, rank k) -> new column pair; the row is k // 2.  Measured on the HGRR2 netlist
# (static: register stages the logic paths would need): fewest stages with ECTL in the middle band (pairwise-swap search).
PAIR_COL = {0: (1, 0, 1, 0), 1: (3, 2, 2, 3)}
ECTL_GAP = 34.56              # between two ECTL quarters on the same side of the mid street, and from the street


def solve(t):
    """-> dict(pos={core index: (x, y)}, street=(x0, x1), strips=[...], ...)"""
    cores = t["hard_cores"]
    W, H = t["outline_um"]
    heads, ectl, astk, land = classify(cores)
    if len(heads) != 16 or len(ectl) != 4 or len(astk) != 4:
        raise ValueError(f"hgtile8: expected 16 heads / 4 ectl / 4 astk, got {len(heads)} / {len(ectl)} / {len(astk)}")
    by_x = sorted(heads, key=lambda i: cores[i]["origin_um"][0])
    col = [sorted(by_x[4 * c:4 * c + 4], key=lambda i: cores[i]["origin_um"][1]) for c in range(4)]
    for c in range(3):
        if min(cores[i]["origin_um"][0] for i in col[c + 1]) - max(cores[i]["origin_um"][0] for i in col[c]) < HEAD_W:
            raise ValueError("hgtile8: heads do not stand in 4 columns of 4 (already re-tiled?)")
    if any(len({cores[i]["origin_um"][1] for i in c}) != 4 for c in col):
        raise ValueError("hgtile8: a head column does not hold 4 ranks")
    hw, hh = cores[heads[0]]["outline_um"]
    astk = sorted(astk, key=lambda i: cores[i]["origin_um"][0])
    ectl = sorted(ectl, key=lambda i: cores[i]["origin_um"][0])
    ah = max(cores[i]["outline_um"][1] for i in astk)
    eh = max(cores[i]["outline_um"][1] for i in ectl)
    # x: W face objects on the left, E face objects (landings, SRAM column) on the right
    west = [max(cores[i]["origin_um"][0], lat_up(CORE_EDGE + EDGE)) + cores[i]["outline_um"][0] for i in land if cores[i]["origin_um"][0] < 60]
    east = [b[0] for b in [box(cores[i]) for i in land] + parts_of(t) if b[0] > W - 120]
    ml = max(129.6, lat_up(max(west, default=0) + LAND_CLEAR + 30))
    xr = lat(min(east, default=W - 40) - 100)
    g = lat((xr - ml - 8 * hw - STREET_EXTRA) / 7)
    if g < MIN_CHANNEL:
        raise ValueError(f"hgtile8: channel {g} um < {MIN_CHANNEL} (outline {W} too narrow)")
    xs = []
    x = ml
    for j in range(8):
        xs.append(round(x, 4))
        x = round(x + hw + g + (STREET_EXTRA if j == 3 else 0), 4)
    # y
    gy = lat((H - M0 - MT - hh - ah - hh - eh) / 3)
    if gy < MIN_CHANNEL:
        raise ValueError(f"hgtile8: row gap {gy} um < {MIN_CHANNEL}")
    ya, ym = M0, round(M0 + hh + gy, 4)
    yb = round(ym + ah + gy, 4)
    yt = round(yb + hh + gy, 4)
    pos, role = {}, {}
    for c, members in enumerate(col):
        for k, i in enumerate(members):
            j = 2 * PAIR_COL[c // 2][k] + (c % 2)
            pos[i] = (xs[j], ya if k // 2 == 0 else yb)
            role[i] = f"head c{c} k{k} -> col{j} row{'AB'[k // 2]}"
    for c, i in enumerate(astk):                       # astk slices on top
        w = cores[i]["outline_um"][0]
        mid = (xs[2 * c] + xs[2 * c + 1] + hw) / 2
        pos[i] = (lat(mid - w / 2), yt)
        role[i] = f"astk {c} -> top, pair {c}"
    # the four ECTL quarters talk to heads of both groups: side by side in the middle of the band between the head rows
    cx = (xs[3] + hw + xs[4]) / 2
    s0 = lat(cx - STREET / 2)
    ye = lat((ya + hh + yb - eh) / 2)
    x = s0 - ECTL_GAP
    for c in (1, 0):
        x = lat(x - cores[ectl[c]]["outline_um"][0])
        pos[ectl[c]] = (x, ye)
        x -= ECTL_GAP
    x = lat_up(s0 + STREET + ECTL_GAP)
    for c in (2, 3):
        pos[ectl[c]] = (x, ye)
        x = lat_up(x + cores[ectl[c]]["outline_um"][0] + ECTL_GAP)
    for c, i in enumerate(ectl):
        role[i] = f"ectl {c} -> middle band, centre"
    # a bottom-row head whose heavy pin face looks at the block edge is mirrored so that it looks into the row channel
    flip, unknown = [], []
    for i in heads:
        if pos[i][1] != ya:
            continue
        sn = ns_pins(cores[i])
        if sn is None:
            unknown.append(cores[i]["inst"])
        elif sn[0] > sn[1] + 100 and cores[i].get("orient", "R0") in FLIP_X:
            flip.append(i)
    mid = (xs[3] + hw + xs[4]) / 2
    street = (lat(mid - STREET / 2), round(lat(mid - STREET / 2) + STREET, 4))
    # die clock strips (free of cores, landings and register seats)
    wfree = max(west, default=ml - LAND_CLEAR - STRIP - 8.64)
    strips = [("W", lat_up(wfree + 8.64), STRIP),
              ("p0|p1", lat(xs[2] - 8.64 - STRIP), STRIP),
              ("mid", street[0], STREET),
              ("p2|p3", lat_up(xs[5] + hw + 8.64), STRIP),
              ("E", lat(xs[7] + hw + 30), STRIP)]
    strip_x = [(x, x + w) for _, x, w in strips]
    # landings keep x (die x map) and move in y only as far as needed to stand LAND_CLEAR off every big core
    big = [(pos[i][0], pos[i][1], pos[i][0] + cores[i]["outline_um"][0], pos[i][1] + cores[i]["outline_um"][1]) for i in pos]
    done = []
    # no landing between facing head pin faces: the row channel (up to the last head column) and the channel inside each pair
    keepout = [(0.0, ya + hh, xs[7] + hw, yb)] + [(xs[2 * k] + hw, ya, xs[2 * k + 1], yb + hh) for k in range(4)]
    for i in sorted(land, key=lambda i: (cores[i]["origin_um"][1], cores[i]["origin_um"][0])):
        (x0, y0), (w, h) = cores[i]["origin_um"], cores[i]["outline_um"]
        inner = ml - 1 < x0 < xs[7] + hw                 # not a W / E face landing
        if x0 < CORE_EDGE + EDGE:
            x0 = lat_up(CORE_EDGE + EDGE)
        if inner and any(gap((x0, y0, x0 + w, y0 + h), k) < 0 for k in keepout) and y0 < H / 2:
            y0 = lat_up(CORE_EDGE + EDGE_NS)              # to the block face its bus enters
        found = None
        # nearest legal site (|dx| + |dy|)
        for dxn, dyn in sorted(((i_ * G, j_ * G) for i_ in range(-70, 71) for j_ in range(-180, 181)), key=lambda d: (abs(d[0]) + abs(d[1]), abs(d[1]))):
            x, y = round(x0 + dxn, 4), round(y0 + dyn, 4)
            b = (x, y, x + w, y + h)
            ns = w > h and inner                        # a pin face looking at a S / N die side
            lo_y = CORE_EDGE + (EDGE_NS if ns else 0.0)
            if x < 4.32 or x + w > W - 4.32 or y < lo_y - 1e-6 or y + h > H - lo_y + 1e-6:
                continue
            if inner and any(gap(b, k) < 0 for k in keepout):
                continue
            if any(min(x + w, s1) > max(x, s0) for s0, s1 in strip_x):
                continue
            if all(gap(b, o) >= LAND_CLEAR - 1e-6 for o in big) and all(gap(b, o) >= 8.64 for o in done) \
                    and all(gap(b, o) >= 8.64 for o in parts_of(t)):
                found = (x, y)
                break
        if not found:
            raise ValueError(f"hgtile8: no legal site for landing {cores[i]['inst']}")
        pos[i] = found
        old = tuple(cores[i]["origin_um"])
        role[i] = "landing" + ("" if found == old else f" moved {round(found[0]-old[0],2)},{round(found[1]-old[1],2)}")
        done.append((found[0], found[1], found[0] + w, found[1] + h))
    return dict(pos=pos, role=role, cols_x=xs, rows_y=[ya, ym, yb, yt], channel_x=g, row_gap=gy, street=street,
                strips=[(n, round(x, 4), round(x + w, 4)) for n, x, w in strips], land=land, margin_l=ml - 1, flip=flip, lef_unknown=unknown, heads=heads, ectl=ectl, astk=astk)


class Mover:
    """old type frame -> new type frame for soft seats"""

    def __init__(self, t, S):
        self.W, self.H = t["outline_um"]
        cores = t["hard_cores"]
        self.old = [box(c) for c in cores]
        self.new = [(S["pos"][i][0], S["pos"][i][1], S["pos"][i][0] + c["outline_um"][0], S["pos"][i][1] + c["outline_um"][1])
                    for i, c in enumerate(cores)]
        self.delta = [(n[0] - o[0], n[1] - o[1]) for o, n in zip(self.old, self.new)]
        self.parts = parts_of(t)
        self.street = S["street"]
        self.strips = [(a, b) for _, a, b in S["strips"]]
        self.flip = set(S["flip"])
        self.blocks = self.new + self.parts
        self.halo = [SEAT_HEAD_CLEAR if i in set(S["heads"]) else 0.0 for i in range(len(cores))] + [0.0] * len(self.parts)

    def on_face(self, p):
        return p[0] < FACE or p[0] > self.W - FACE or p[1] < FACE or p[1] > self.H - FACE

    def anchor(self, p):
        """index of the hard core a seat belongs to, or None"""
        if self.on_face(p):
            return None
        best, d = None, ANCHOR
        for i, b in enumerate(self.old):
            q = pdist(p, b)
            if q < d:
                best, d = i, q
        for b in self.parts:                           # SRAMs do not move
            if pdist(p, b) < d:
                best, d = None, pdist(p, b)
        return best

    def carried(self, p):
        """where p goes with its anchor core (rigid move, mirrored with a flipped core)"""
        i = self.anchor(p)
        if i is None:
            return (p[0], p[1])
        x, y = p[0] + self.delta[i][0], p[1] + self.delta[i][1]
        if i in self.flip:
            y = self.new[i][1] + self.new[i][3] - y
        return (x, y)

    def shift(self, p):
        """displacement of point p with its anchor"""
        q = self.carried(p)
        return (q[0] - p[0], q[1] - p[1])

    def blocked(self, x, y, street=True, clear=CLEAR, w=0.0, h=0.0):
        if street and any(x + w > a + 1e-6 and x < b - 1e-6 for a, b in self.strips):
            return True
        far = clear >= CLEAR - 1e-9                    # register seats keep the head-face clearance
        for b, hl in zip(self.blocks, self.halo):
            c = max(clear, hl) if far else clear
            if x + w > b[0] - c + 1e-6 and x < b[2] + c - 1e-6 and y + h > b[1] - c + 1e-6 and y < b[3] + c - 1e-6:
                return True
        return False

    def legal(self, x, y, street=True, clear=CLEAR):
        """nearest point clear of cores (and the street) inside the outline"""
        x = min(max(x, 0.0), self.W)
        y = min(max(y, 0.0), self.H)
        if self.on_face((x, y)) and not self.blocked(x, y, False, 0.0):
            return (x, y)
        if not self.blocked(x, y, street, clear):
            return (x, y)
        far = clear >= CLEAR - 1e-9
        boxes = []
        for b, hl in zip(self.blocks, self.halo):
            e = (max(clear, hl) if far else clear) + 0.54
            boxes.append((b[0] - e, b[1] - e, b[2] + e, b[3] + e))
        if street:
            boxes += [(a - 0.54, -1e9, b + 0.54, 1e9) for a, b in self.strips]
        xs = [x] + [v for b in boxes if b[1] - 60 < y < b[3] + 60 for v in (b[0], b[2])]
        ys = [y] + [v for b in boxes if b[0] - 60 < x < b[2] + 60 for v in (b[1], b[3]) if abs(v) < 1e8]
        cx = sorted({v for v in xs if 2 <= v <= self.W - 2}, key=lambda v: abs(v - x))
        cy = sorted({v for v in ys if 2 <= v <= self.H - 2}, key=lambda v: abs(v - y))
        if cx and cy:
            seen = {(0, 0)}
            heap = [(abs(cx[0] - x) + abs(cy[0] - y), 0, 0)]
            while heap:
                _, i, j = heapq.heappop(heap)
                if not self.blocked(cx[i], cy[j], street, clear):
                    return (round(cx[i], 4), round(cy[j], 4))
                for m, n in ((i + 1, j), (i, j + 1)):
                    if m < len(cx) and n < len(cy) and (m, n) not in seen:
                        seen.add((m, n))
                        heapq.heappush(heap, (abs(cx[m] - x) + abs(cy[n] - y), m, n))
        return (x, y)

    def pt(self, p, street=True, clear=CLEAR):
        dx, dy = self.shift(p)
        x, y = p[0] + dx, p[1] + dy
        inside = any(pdist(p, b) == 0 for b in self.old)
        if not inside:
            x, y = self.legal(x, y, street, clear)
        return [round(x, 4), round(y, 4)]

    def clear_rect(self, r):
        """nearest position (|dx| + |dy|) of rectangle r that overlaps no hard core / SRAM"""
        w, h = r[2] - r[0], r[3] - r[1]
        x, y = min(max(r[0], 0.0), self.W - w), min(max(r[1], 0.0), self.H - h)
        xs = {x} | {v for b in self.blocks for v in (b[0] - w - 0.54, b[2] + 0.54)}
        ys = {y} | {v for b in self.blocks for v in (b[1] - h - 0.54, b[3] + 0.54)}
        cx = sorted((v for v in xs if 0 <= v <= self.W - w), key=lambda v: abs(v - x))
        cy = sorted((v for v in ys if 0 <= v <= self.H - h), key=lambda v: abs(v - y))
        heap, seen = [(abs(cx[0] - x) + abs(cy[0] - y), 0, 0)], {(0, 0)}
        while heap:
            _, i, j = heapq.heappop(heap)
            a, b = cx[i], cy[j]
            if not any(a + w > q[0] + 1e-6 and a < q[2] - 1e-6 and b + h > q[1] + 1e-6 and b < q[3] - 1e-6 for q in self.blocks):
                return [round(a, 4), round(b, 4), round(a + w, 4), round(b + h, 4)] + list(r[4:])
            for m, n in ((i + 1, j), (i, j + 1)):
                if m < len(cx) and n < len(cy) and (m, n) not in seen:
                    seen.add((m, n))
                    heapq.heappush(heap, (abs(cx[m] - x) + abs(cy[n] - y), m, n))
        return list(r)

    def rect(self, r, street=False):
        c = ((r[0] + r[2]) / 2.0, (r[1] + r[3]) / 2.0)
        q = self.pt(c, street, 0.54)
        dx, dy = q[0] - c[0], q[1] - c[1]
        w, h = r[2] - r[0], r[3] - r[1]
        x0 = min(max(r[0] + dx, 0.0), self.W - w)
        y0 = min(max(r[1] + dy, 0.0), self.H - h)
        return [round(x0, 4), round(y0, 4), round(x0 + w, 4), round(y0 + h, 4)] + list(r[4:])


# keys that hold sizes, lengths or die-face windows: never moved
SIZE_KEYS = {"outline_um", "bit_site_cell_um", "cell_wh_um", "resized_from_um", "resited_from_um", "track_offset_um", "window_um",
             "in_window_um", "out_window_um", "legs_um", "kit_core_margins_um", "halo_um", "site_cell_um", "band_um"}
# collector seam points (parent seam: the reset contract refuses a moved collector root); the die x map owns them
SEAM_KEYS = {"collector_root_xy", "root", "start_in", "outs"}


def coord_key(key):
    return bool(key) and key not in SIZE_KEYS and (key.endswith(("_um", "_xy", "_rect")) or key in ("xy", "root", "outs", "start_in"))


def is_num_list(o):
    return isinstance(o, list) and bool(o) and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in o)


def walk(o, M, key=None):
    if isinstance(o, dict):
        if key == "relay_sites":
            return relay(o, M)
        out = {}
        for k, v in o.items():
            out[k] = v if k in SIZE_KEYS or k in SEAM_KEYS else walk(v, M, k if not (key and coord_key(key) and not coord_key(k)) else key)
        if "stack_um" in o and is_num_list(o.get("rect_um")):          # a reserved site keeps its metal stack over its rect
            r0, r1 = o["rect_um"], out["rect_um"]
            dx, dy = r1[0] - r0[0], r1[1] - r0[1]
            out["stack_um"] = [[round(a + dx, 4), round(b + dy, 4), round(c + dx, 4), round(d + dy, 4)] for a, b, c, d in o["stack_um"]]
        return out
    if isinstance(o, list):
        if key == "consumer_sites_um":
            return [[p[0]] + M.pt(p[1:3]) + list(p[3:]) for p in o]
        if is_num_list(o) and coord_key(key):
            if len(o) == 4 and key not in ("xy", "root", "outs", "start_in") and o[2] >= o[0] and o[3] >= o[1] and key != "xy_um":
                return M.rect(o)
            if len(o) in (2, 3):
                return M.pt(o[:2], clear=0.0 if len(o) == 3 else 0.54) + list(o[2:])
            return o
        return [walk(v, M, key) for v in o]
    return o


def key_audit(t0, t1):
    """{key path: [coordinate records, moved]} of every coordinate-valued key"""
    out = {}

    def go(a, b, path, key):
        if isinstance(a, dict):
            for k in a:
                if k in SIZE_KEYS or not isinstance(b, dict) or k not in b:
                    continue
                kk = "*" if path.endswith(("relay_sites", ".bands", ".branches")) else k
                go(a[k], b[k], path + "." + kk, k if not path.endswith("relay_sites") else "xy")
        elif isinstance(a, list):
            coord = (is_num_list(a) and len(a) in (2, 3, 4) and (coord_key(key) or path.endswith(".*"))) or \
                    (len(a) >= 3 and isinstance(a[0], str) and is_num_list(a[1:3]))
            if coord:
                e = out.setdefault(path, [0, 0])
                e[0] += 1
                e[1] += a != b
            elif isinstance(b, list):
                for x, y in zip(a, b):
                    go(x, y, path + "[]", key)
    go(t0, t1, "T", None)
    return out


def relay(sites, M):
    """a register bank (all bits of one bus) moves as one piece"""
    grp = {}
    for k in sites:
        grp.setdefault(re.sub(r"\[\d+\]$", "", k), []).append(k)
    out = {}
    for ks in grp.values():
        c = (sum(sites[k][0] for k in ks) / len(ks), sum(sites[k][1] for k in ks) / len(ks))
        dx, dy = M.shift(c)
        # the bank's common correction: if its centre lands on a core or the street, all bits move by the same vector
        q = M.legal(c[0] + dx, c[1] + dy)
        ex, ey = q[0] - c[0], q[1] - c[1]
        for k in ks:
            p = sites[k]
            out[k] = M.legal(p[0] + ex, p[1] + ey)
            out[k] = [round(out[k][0], 4), round(out[k][1], 4)] + list(p[2:])
    return {k: out[k] for k in sites}


class Occ:
    """new seat collisions: cells of 1.404 x 0.27 um"""

    def __init__(self):
        self.b = {}

    def free(self, p, w=1.0, h=0.26):
        i, j = int(p[0] // 2), int(p[1] // 2)
        return not any(abs(p[0] - q[0]) < w and abs(p[1] - q[1]) < h for a in (i - 1, i, i + 1) for c in (j - 1, j, j + 1)
                       for q in self.b.get((a, c), ()))

    def add(self, p):
        self.b.setdefault((int(p[0] // 2), int(p[1] // 2)), []).append((p[0], p[1]))

    def place(self, p, M):
        if self.free(p):
            self.add(p)
            return p
        for r in range(1, 400):
            for dx, dy in ((0, r * 0.27), (0, -r * 0.27), (r * 0.54, 0), (-r * 0.54, 0)):
                q = [round(p[0] + dx, 4), round(p[1] + dy, 4)] + list(p[2:])
                if self.free(q) and not M.blocked(q[0], q[1]):
                    self.add(q)
                    return q
        self.add(p)
        return p


def seg_len(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def along(path, d):
    for a, b in zip(path, path[1:]):
        L = seg_len(a, b)
        if d <= L + 1e-9:
            if L == 0:
                return a
            return (a[0] + (b[0] - a[0]) * d / L, a[1] + (b[1] - a[1]) * d / L)
        d -= L
    return path[-1]


def face_xy(W, H, face, p):
    return {"W": (0.0, p[1]), "E": (W, p[1]), "S": (p[0], 0.0), "N": (p[0], H)}[face]


def free_row(M, y, lo=4.32, hi=None, reach=150.0):
    """nearest y, within reach, of a full-width row band free of hard cores (heads, ectl, astk)"""
    hi = M.H - 4.32 if hi is None else hi
    big = [b for b in M.new if b[2] - b[0] >= 150]
    for n in range(0, int(reach / G) + 1):
        for s in ((0,) if n == 0 else (-1, 1)):
            v = y + s * n * G
            if lo <= v <= hi and all(not (b[1] - 20 < v < b[3] + 20) for b in big):
                return v
    return None


def ft_path(f, M):
    """polyline of one feed-through: face pin -> free row (or its own row) -> face pin"""
    W, H = M.W, M.H
    regs = f["regs_um"]
    fi, fo = f.get("in_face", "W"), f.get("out_face", "E")
    s = face_xy(W, H, fi, regs[0])
    last = regs[-1]
    if fi in "NS":                                  # vertical slot: x of the die window
        e = face_xy(W, H, fo, last)
        x = s[0]
        if M.blocked(x, H / 2, True, CLEAR):
            x = M.legal(x, H / 2)[0]
        return [s, (x, s[1]), (x, e[1]), e]
    e = face_xy(W, H, fo, last)
    y_run = s[1]
    fr = free_row(M, y_run)
    if fr is not None:
        y_run = fr
    xa, xb = (W - 45.0, 62.0) if fi == "E" else (62.0, W - 45.0)
    path = [s, (xa, s[1]), (xa, y_run), (xb, y_run), (xb, e[1]), e]
    out = [path[0]]
    for p in path[1:]:
        if seg_len(out[-1], p) > 0.01:
            out.append(p)
    return out


def rebuild_ft(t_old, t_new, M, keep, occ, rep):
    for f0, f in zip(t_old.get("ft_slots") or [], t_new.get("ft_slots") or []):
        regs0 = [list(r) for r in f0["regs_um"]]
        sites0 = f0.get("bit_sites_um") or []
        off = len(regs0) - len(sites0) if sites0 else None
        path = ft_path(f0, M)
        L = sum(seg_len(a, b) for a, b in zip(path, path[1:]))
        n0 = len(regs0)
        need = max(n0, int(math.ceil(L / 340.0)))
        n = n0 if keep else need
        regs = [list(path[0]) + regs0[0][2:]]
        for k in range(1, n):
            p = along(path, L * k / n)
            q = M.legal(p[0], p[1], True, CLEAR + 1.0)
            for a_, b_ in M.strips:                    # a register at a die window inside a clock strip steps to its edge
                if a_ - 1e-6 < q[0] < b_ + 1e-6:
                    q = (a_ - 0.54 if q[0] - a_ < b_ - q[0] else b_ + 0.54, q[1])
            regs.append([round(q[0], 4), round(q[1], 4)] + regs0[min(k, n0 - 1)][2:])
        f["regs_um"] = regs
        if sites0:
            sites = []
            for k in range(off, n):
                j = min(max(k, off), n0 - 1)
                rx, ry = regs0[j][:2]
                pat = [[round(sx - rx + regs[k][0], 4), round(sy - ry + regs[k][1], 4)] for sx, sy in sites0[j - off]]
                dx = dy = 0.0
                bad = [p for p in pat if M.blocked(p[0], p[1], True, 0.54, 1.404, 0.27)]
                if bad:
                    c = (sum(p[0] for p in pat) / len(pat), sum(p[1] for p in pat) / len(pat))
                    q = M.legal(c[0], c[1], True, 8.0)
                    dx, dy = q[0] - c[0], q[1] - c[1]
                sites.append([occ.place(M.legal(p[0] + dx, p[1] + dy, True, 0.54) and list(M.legal(p[0] + dx, p[1] + dy, True, 0.54)), M) for p in pat])
            f["bit_sites_um"] = sites
        if isinstance(f.get("stations"), int):
            f["stations"] = len(regs)
        full = [path[0]] + [r[:2] for r in regs] + [path[-1]]
        hops = [seg_len(a, b) for a, b in zip(full, full[1:])]
        rep.append(dict(name=f.get("name"), width=f.get("width"), faces=f.get("in_face", "") + f.get("out_face", ""), length_um=round(L, 1),
                        stations_base=n0, stations=len(regs), stations_needed=need, max_hop_um=round(max(hops), 1),
                        hops_over=sum(1 for h in hops if h > REACH + 0.01), corridor=[[round(a, 2), round(b, 2)] for a, b in path]))


def rebuild_stations(t_old, t_new, M, keep, occ, rep):
    for k, (s0, s) in enumerate(zip(t_old.get("internal_stations") or [], t_new.get("internal_stations") or [])):
        a = M.pt(s0["from_um"], False, 0.0)
        b = M.pt(s0["to_um"], False, 0.0)
        s["from_um"], s["to_um"] = a, b
        regs0 = s0.get("regs_um") or []
        n0 = len(regs0)
        if not n0:
            continue
        # vertical N<->S relays keep their die-window x; everything else runs x then y between its (moved) ends
        path = [tuple(a), (a[0], b[1]), tuple(b)] if abs(a[1] - b[1]) > abs(a[0] - b[0]) else [tuple(a), (b[0], a[1]), tuple(b)]
        L = seg_len(a, b)
        need = max(n0, int(math.ceil(L / 380.0)) - 1)
        n = n0 if keep else need
        while True:
            regs = []
            for i in range(n):
                p = along(path, L * (i + 1) / (n + 1))
                q = M.legal(p[0], p[1], True, CLEAR + 1.0)
                regs.append([round(q[0], 4), round(q[1], 4)] + list(regs0[min(i, n0 - 1)][2:]))
            ch = [tuple(a)] + [tuple(r[:2]) for r in regs] + [tuple(b)]
            if keep or n >= need + 4 or max(seg_len(u, v) for u, v in zip(ch, ch[1:])) <= REACH:
                break
            n += 1                                     # a seat pushed off a core / strip lengthened a hop
        s["regs_um"] = regs
        groups = s0.get("bit_sites_um")
        if groups:
            new = []
            for i in range(len(groups) if len(groups) != n0 else n):
                j = min(i, len(groups) - 1)
                rr = regs0[min(i, n0 - 1)]
                nr = regs[min(i, n - 1)]
                new.append([occ.place(list(M.legal(q[0] - rr[0] + nr[0], q[1] - rr[1] + nr[1], True, 0.54)), M) for q in groups[j]])
            s["bit_sites_um"] = new
        if s0.get("face_bit_sites_um"):
            s["face_bit_sites_um"] = [M.pt(q, True, 0.54) for q in s0["face_bit_sites_um"]]
        full = [tuple(a)] + [tuple(r[:2]) for r in regs] + [tuple(b)]
        hops = [seg_len(p, q) for p, q in zip(full, full[1:])]
        rep.append(dict(idx=k, launch=s.get("launch"), capture=s.get("capture"), regs_base=n0, regs=n, regs_needed=need,
                        max_hop_um=round(max(hops), 1), hops_over=sum(1 for h in hops if h > REACH + 0.01)))


LAND_SEAT_UM = 4.32           # a landing / reader-start / collector seat of the plan occupies this square around its point


def landing_rects(t_new, margin=0.54):
    """every area of the type the kit's landing placement packs cells into: landing bands, reader / writer start origin and
    stage seats, raw reset branch seats, collector relays.  No placement blockage (density or hard) may overlap one."""
    ck = t_new.get("clock") or {}
    lc = ck.get("landing_contract") or {}
    rects, pts = [], []
    rects += [b["rect_um"] for b in (lc.get("bands") or {}).values() if b.get("rect_um")]
    rects += [c["band"]["rect_um"] for c in lc.get("collector_local_sources") or [] if (c.get("band") or {}).get("rect_um")]
    for key in ("landing_reader_start", "landing_writer_start"):
        d = ck.get(key) or {}
        if d.get("origin_rect_um"):
            rects.append(d["origin_rect_um"])
        pts += [q["xy_um"] for br in (d.get("branches") or {}).values() for q in br.get("stages") or [] if q.get("xy_um")]
    pts += [q["xy_um"] for br in ck.get("landing_raw_branches") or [] for q in br.get("stages") or [] if q.get("xy_um")]
    pts += [q["xy"] for q in (lc.get("collector_tree") or {}).get("relays") or [] if q.get("xy")]
    h = LAND_SEAT_UM / 2
    rects += [[x - h, y - h, x + h, y + h] for x, y in {(round(p[0], 3), round(p[1], 3)) for p in pts}]
    return [(r[0] - margin, r[1] - margin, r[2] + margin, r[3] + margin) for r in rects]


def overlap(a, b):
    return min(a[2], b[2]) - max(a[0], b[0]) > 1e-3 and min(a[3], b[3]) - max(a[1], b[1]) > 1e-3


def carve(r, holes, least=0.3):
    """rectangle r minus every hole -> list of rectangles"""
    pieces = [tuple(r)]
    for a, b, c, d in holes:
        nxt = []
        for p in pieces:
            if not overlap(p, (a, b, c, d)):
                nxt.append(p)
                continue
            x0, y0, x1, y1 = p
            m0, m1 = max(y0, b), min(y1, d)
            nxt += [q for q in ((x0, y0, x1, b), (x0, d, x1, y1), (x0, m0, a, m1), (c, m0, x1, m1))
                    if q[2] - q[0] > least and q[3] - q[1] > least]
        pieces = nxt
    return [[round(v, 3) for v in p] for p in pieces]


def pin_faces(c, root=".", least=40):
    """faces (as placed) of a hard core that carry >= least signal pins; all four when the LEF is not readable"""
    try:
        text = (Path(root) / c["lef"]).read_text()
    except (KeyError, OSError):
        return "WESN"
    W, H = map(float, re.search(r"SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", text).groups())
    n = dict(W=0, E=0, S=0, N=0)
    for p in re.finditer(r"PIN\s+(\S+)(.*?)END\s+\1\s", text, re.S):
        r = re.search(r"RECT\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)", p.group(2))
        if not r or re.search(r"USE\s+(POWER|GROUND)", p.group(2)):
            continue
        x, y = (float(r.group(1)) + float(r.group(3))) / 2, (float(r.group(2)) + float(r.group(4))) / 2
        d = dict(W=x, E=W - x, S=y, N=H - y)
        f = min(d, key=d.get)
        if d[f] < 3:
            n[f] += 1
    o = c.get("orient", "R0")
    if o in ("MY", "R180"):
        n["W"], n["E"] = n["E"], n["W"]
    if o in ("MX", "R180"):
        n["S"], n["N"] = n["N"], n["S"]
    return "".join(f for f in "WESN" if n[f] >= least)


def face_bands(new, S, empty=15.0, deep=25.0, density=50):
    """in front of every head pin face: `empty` um without cells, then `deep` um at <= density % (PD-AUDIT review_KV rules)"""
    out = []
    W, H = new["outline_um"]
    seats = landing_rects(new)

    def band(x0, y0, x1, y1, face, a, b):
        return {"W": (x0 - b, y0, x0 - a, y1), "E": (x1 + a, y0, x1 + b, y1), "S": (x0, y0 - b, x1, y0 - a), "N": (x0, y1 + a, x1, y1 + b)}[face]
    for i in S["heads"]:
        c = new["hard_cores"][i]
        for f in pin_faces(c):
            for a, b, dens in ((0.0, empty, 0), (empty, empty + deep, density)):
                r = band(*box(c), f, a, b)
                r = (max(r[0], 0), max(r[1], 0), min(r[2], W), min(r[3], H))
                for q in carve(r, [h_ for h_ in seats if overlap(r, h_)]):
                    out.append(dict(core=c["inst"], face=f, max_density=dens, rect=q))
    return out


def kit_tcl(rep):
    """kit input of this row: head face bands only (cell-free / partial placement blockages); bays come from BAY_MODEL"""
    t = ["# generated by rows_kv_hgtile8.py: head face bands.  Die bays: " + BAY_MODEL]
    for b in rep["face_bands"]:
        r = "%.3f %.3f %.3f %.3f" % tuple(b["rect"])
        t.append("create_blockage -region {%s}" % r + (" -max_density %d" % b["max_density"] if b["max_density"] else ""))
    return "\n".join(t) + "\n"


def inset_parts(t):
    """-> copy of t with E side SRAMs moved west until their pin face is EDGE inside the core edge"""
    t = copy.deepcopy(t)
    W = t["outline_um"][0]
    for ct in t.get("contents") or []:
        for q in ct.get("physical_parts") or []:
            if q.get("origin_um") and q["origin_um"][0] > W - 120:
                over = q["origin_um"][0] + q["outline_um"][0] - (W - CORE_EDGE - EDGE)
                if over > 1e-6:
                    q["origin_um"] = [round(q["origin_um"][0] - lat_up(over), 4), q["origin_um"][1]]
    return t


WIDE_BITS = 500               # a station bank of more bits than this is seated as a spread band
BAND_UM = 100.0               # its extent across the bus direction
BAND_PIN_UM = 15.0            # clear of every macro (pin faces)
SITE_W, ROW_H, GRID0 = 0.054, 0.27, 4.32


def band_sites(t, centre, bits, horizontal, taken, strips, cell=(1.404, 0.27)):
    """`bits` legal cell sites around `centre`, spread BAND_UM across the bus direction with every row at most half used
    (column pitch = two cells), on the kit site / row grid, BAND_PIN_UM off every macro and out of the die clock strips.
    taken = set of (column, row) cells of the type already used.  Sites are returned ordered across the bus."""
    W, H = t["outline_um"]
    cw, ch = cell
    pitch = round(2 * cw / SITE_W) * SITE_W
    boxes = [box(c) for c in t["hard_cores"]] + parts_of(t)
    cx = GRID0 + round((centre[0] - GRID0) / pitch) * pitch
    cy = GRID0 + round((centre[1] - GRID0) / ROW_H) * ROW_H

    def free(i, j):
        x, y = cx + i * pitch, cy + j * ROW_H
        if x < GRID0 or x + cw > W - GRID0 or y < GRID0 or y + ch > H - GRID0:
            return None
        if any(x + cw > b[0] - BAND_PIN_UM and x < b[2] + BAND_PIN_UM and y + ch > b[1] - BAND_PIN_UM and y < b[3] + BAND_PIN_UM for b in boxes):
            return None
        if any(x + cw > a and x < b for a, b in strips):
            return None
        key = (int(round((x - GRID0) / pitch)), int(round((y - GRID0) / ROW_H)))
        return None if key in taken else (round(x, 4), round(y, 4), key)
    half = int(BAND_UM / 2 / (ROW_H if horizontal else pitch))
    got = []
    for ring in range(0, 4000):                           # lanes of the band, nearest the station first
        for side in ((0,) if ring == 0 else (ring, -ring)):
            for k in range(-half, half + 1):
                q = free(side, k) if horizontal else free(k, side)
                if q:
                    got.append(q)
                    taken.add(q[2])
                    if len(got) == bits:
                        break
            if len(got) == bits:
                break
        if len(got) == bits:
            break
    if len(got) < bits:
        raise ValueError(f"hgtile8: no room for a {bits}-bit band at {centre}")
    got.sort(key=(lambda q: (q[1], q[0])) if horizontal else (lambda q: (q[0], q[1])))
    return [[q[0], q[1]] for q in got]


def spread_banks(t, strips):
    """every station / feed-through bank wider than WIDE_BITS that the plan seats (explicit sites, or a feed-through slot) becomes
    a spread band at each of its stages.  -> report rows.  Banks the kit seats itself are listed with sites = 0."""
    taken, rows = set(), []
    for k, st in enumerate(t.get("internal_stations") or []):
        groups = st.get("bit_sites_um")
        bits = len(groups[0]) if groups else int(st.get("bits") or 0)
        if bits <= WIDE_BITS:
            continue
        if not groups or len(groups) != len(st.get("regs_um") or []):
            rows.append(dict(bank=f"internal_stations[{k}]", bits=bits, stages=len(st.get("regs_um") or []), sites=0, note="kit-seated (no plan sites)"))
            continue
        hor = abs(st["to_um"][0] - st["from_um"][0]) >= abs(st["to_um"][1] - st["from_um"][1])
        cell = tuple(st.get("bit_site_cell_um") or (1.404, 0.27))[:2]
        st["bit_sites_um"] = [band_sites(t, st["regs_um"][j], bits, hor, taken, strips, cell) for j in range(len(groups))]
        rows.append(dict(bank=f"internal_stations[{k}]", bits=bits, stages=len(groups), sites=bits * len(groups), horizontal=hor))
    for f in t.get("ft_slots") or []:
        bits = int(f.get("width") or 0)
        regs = f.get("regs_um") or []
        if bits <= WIDE_BITS or len(regs) < 2:
            continue
        hor = f.get("in_face", "W") in "EW"
        cell = tuple(f.get("bit_site_cell_um") or (1.404, 0.27))[:2]
        seats = bits + 1                                  # schema: width + 1 payload / epoch sites per stage
        f["bit_sites_um"] = [band_sites(t, regs[j], seats, hor, taken, strips, cell) for j in range(1, len(regs))]
        f["bit_site_cell_um"] = list(cell)
        rows.append(dict(bank="ft_slots." + f["name"], bits=bits, stages=len(regs) - 1, sites=seats * (len(regs) - 1), horizontal=hor))
    return rows


def widen_ectl(t, width):
    """-> copy of t with every ECTL quarter `width` um wide (the core grows east from its origin)"""
    t = copy.deepcopy(t)
    for i in classify(t["hard_cores"])[1]:
        c = t["hard_cores"][i]
        c["outline_um"] = [float(width), c["outline_um"][1]]
    return t


def ectl_gaps(t, S):
    """smallest gap of every ECTL quarter to any other core / SRAM, and the quarters that intrude into a die clock strip"""
    boxes = [(c["inst"], box(c)) for c in t["hard_cores"]] + [("sram", b) for b in parts_of(t)]
    out = {}
    for i in S["ectl"]:
        n, b = boxes[i]
        near = min(((gap(b, o), m) for k, (m, o) in enumerate(boxes) if k != i), default=(None, None))
        out[n] = dict(x0=b[0], x1=round(b[2], 3), min_gap_um=round(near[0], 3), nearest=near[1],
                      strips=[s_ for s_, a_, z_ in S["strips"] if min(b[2], z_) - max(b[0], a_) > 1e-6])
    return out


def retile(t0, keep, ectl_width=None):
    """-> (new type, report)"""
    if ectl_width is not None:
        t0 = widen_ectl(t0, ectl_width)
    t = inset_parts(t0)
    S = solve(t)
    M = Mover(t, S)
    new = copy.deepcopy(t)
    M.parts = parts_of(t)
    for k in list(new):
        if k in ("hard_cores", "contents", "buses", "ft_slots", "internal_stations", "outline_um", "face_layers", "track_offset_um"):
            continue
        new[k] = walk(new[k], M, k)
    # a landing band may not touch a core anywhere along its length (G0 landing_band_core)
    lc = (new.get("clock") or {}).get("landing_contract") or {}
    for b in list((lc.get("bands") or {}).values()) + [c.get("band") or {} for c in lc.get("collector_local_sources") or []]:
        if b.get("rect_um"):
            b["rect_um"] = M.clear_rect(b["rect_um"])
    for i, c in enumerate(new["hard_cores"]):
        c["origin_um"] = [round(S["pos"][i][0], 4), round(S["pos"][i][1], 4)]
        if i in S["flip"]:
            c["orient"] = FLIP_X[c.get("orient", "R0")]
    occ = Occ()
    for k, p in list((new.get("relay_sites") or {}).items()):
        new["relay_sites"][k] = occ.place(p, M)
    ftrep, strep = [], []
    rebuild_ft(t, new, M, keep, occ, ftrep)
    rebuild_stations(t, new, M, keep, occ, strep)
    # the die clock taps of the type must stand in free area
    for tp in (new.get("clock") or {}).get("added_taps") or []:
        tp["xy"] = list(M.legal(tp["xy"][0], tp["xy"][1], False, 0.54))
    # no reset consumer site may end under a macro (a wider core can cover one that stood beside it today)
    now = [box(c) for c in new["hard_cores"]] + parts_of(new)
    for p in (new.get("reset") or {}).get("consumer_sites_um") or []:
        if any(b[0] < p[1] < b[2] and b[1] < p[2] < b[3] for b in now):
            p[1:3] = [round(v, 4) for v in M.legal(p[1], p[2], False, 0.54)]
    rep = check(t, new, S, M)
    rep["ectl"] = ectl_gaps(new, S)
    for n, e in rep["ectl"].items():
        if e["min_gap_um"] < ECTL_GAP - 1e-6:
            rep["violations"].append(f"ectl channel {n}: {e['min_gap_um']} um to {e['nearest']} < {ECTL_GAP}")
        if e["strips"]:
            rep["violations"].append(f"ectl {n} in die clock strip {e['strips']}")
    rep["keys"] = key_audit(t0, new)
    rep.update(ft=ftrep, stations=strep, bay_model=BAY_MODEL, face_bands=face_bands(new, S), cols_x=S["cols_x"], rows_y=S["rows_y"], channel_x_um=S["channel_x"],
               row_gap_um=S["row_gap"], street_um=S["street"], strips_um=S["strips"],
               mirrored=[new["hard_cores"][i]["inst"] for i in S["flip"]], lef_unknown=S["lef_unknown"],
               srams_moved=sum(1 for a, b in zip(parts_of(t0), parts_of(new)) if a != b),
               moves=[dict(inst=c["inst"], role=S["role"][i], old=t["hard_cores"][i]["origin_um"], new=c["origin_um"], orient=c.get("orient", "R0"))
                      for i, c in enumerate(new["hard_cores"])])
    rep["counts"]["ft_slots"] = [len(ftrep), sum(1 for f in ftrep if f["hops_over"])]
    rep["counts"]["ft_stations"] = [sum(f["stations"] for f in ftrep), rep["counts"].pop("ft_station_bad")]
    rep["counts"]["ft_registers_added"] = sum(f["stations"] - f["stations_base"] for f in ftrep)
    rep["counts"]["internal_registers_added"] = sum(s["regs"] - s["regs_base"] for s in strep)
    rep["counts"]["internal_station_hops_over"] = sum(s["hops_over"] for s in strep)
    return new, rep


def check(t, new, S, M):
    W, H = new["outline_um"]
    C = new["hard_cores"]
    B = [box(c) for c in C]
    P = parts_of(new)
    big = [i for i in range(len(C)) if i not in S["land"]]
    viol = []
    for i in range(len(B)):
        b = B[i]
        if b[0] < 0 or b[1] < 0 or b[2] > W or b[3] > H:
            viol.append(f"outside {C[i]['inst']}")
        if min(b[2], S["street"][1]) > max(b[0], S["street"][0]):
            viol.append(f"in street {C[i]['inst']}")
        for j in range(i + 1, len(B)):
            if gap(b, B[j]) < 0:
                viol.append(f"overlap {C[i]['inst']} {C[j]['inst']}")
        for p in P:
            if gap(b, p) < 0:
                viol.append(f"overlap {C[i]['inst']} sram")
    head_gap = min(gap(B[i], B[j]) for i in S["heads"] for j in big if i != j)
    land_gap = min([gap(B[i], B[j]) for i in S["land"] for j in big], default=None)
    if head_gap < MIN_CHANNEL:
        viol.append(f"head channel {head_gap}")
    if land_gap is not None and land_gap < LAND_CLEAR - 1e-6:
        viol.append(f"landing clearance {land_gap}")
    xs, rows = S["cols_x"], S["rows_y"]
    hw, hh = new["hard_cores"][S["heads"][0]]["outline_um"]
    keepout = [(0.0, rows[0] + hh, xs[7] + hw, rows[2])] + [(xs[2 * k] + hw, rows[0], xs[2 * k + 1], rows[2] + hh) for k in range(4)]
    for i in S["land"]:
        if S["margin_l"] < B[i][0] < xs[7] + hw and any(gap(B[i], k) < 0 for k in keepout):
            viol.append(f"landing in a head pin channel {C[i]['inst']}")
        if any(min(B[i][2], b) > max(B[i][0], a) for _, a, b in S["strips"]):
            viol.append(f"landing in a clock strip {C[i]['inst']}")
    moved_windows = sum(1 for a, b in zip(t.get("buses") or [], new.get("buses") or []) if a != b)
    cnt = {}
    relay_bad = sum(1 for p in (new.get("relay_sites") or {}).values() if M.blocked(p[0], p[1], True, 0.0))
    cnt["relay_sites"] = [len(new.get("relay_sites") or {}), relay_bad]
    ftp = [p for f in new.get("ft_slots") or [] for st in f.get("bit_sites_um") or [] for p in st]
    ftr = [r for f in new.get("ft_slots") or [] for r in f["regs_um"][1:]]
    cnt["ft_station_bad"] = sum(1 for p in ftr if M.blocked(p[0], p[1], True, 0.0))
    cnt["ft_bit_sites"] = [len(ftp), sum(1 for p in ftp if M.blocked(p[0], p[1], True, 0.0))]
    stp = [p for s in new.get("internal_stations") or [] for st in s.get("bit_sites_um") or [] for p in st]
    cnt["station_bit_sites"] = [len(stp), sum(1 for p in stp if M.blocked(p[0], p[1], True, 0.0))]
    ck = new.get("clock") or {}
    taps = [tp["xy"] for tp in ck.get("added_taps") or []] + [e["tap_um"] for e in ck.get("edge_clocks") or []]
    cnt["clock_taps"] = [len(taps), sum(1 for p in taps if M.blocked(p[0], p[1], False, 0.0))]
    rs = [p[1:3] for p in (new.get("reset") or {}).get("consumer_sites_um") or []]
    cnt["reset_sites"] = [len(rs), sum(1 for p in rs if M.blocked(p[0], p[1], False, 0.0))]
    xs = [(a + b) / 2 for _, a, b in S["strips"]]
    cnt["strip_pitch_max_um"] = round(max(q - p for p, q in zip(xs, xs[1:])), 1)
    return dict(violations=viol, min_head_gap_um=round(head_gap, 2), min_landing_gap_um=None if land_gap is None else round(land_gap, 2),
                moved_port_windows=moved_windows, counts=cnt)


def die_refit(plan, base, types, tools, rep):
    """stock die-level follow-up (rows_kv_hgstrip.refit_insert): a station for every die lane hop > REACH that the move made,
    then the latency table is re-derived (rigid_refloor.relatency)"""
    sys.path.insert(0, str(tools))
    import rigid_refloor as RR
    import schema as SC
    import rows_kv_hgstrip as HS
    changed = {p["name"]: p["type"] for p in plan["partitions"] if p["type"] in types}
    rep["lane_cycles_by_row"] = RR.relatency(plan, SC.Plan(copy.deepcopy(base)))       # the row's own added stages first
    HS.refit_insert(plan, base, changed, rep, RR, SC, rounds=14)                     # then its stations (it re-derives its delta)
    rep["hops_over_final"] = len(RR.new_hop_overs(base, plan, REACH))


def seat_added_taps(table, w, h, clear, boxes, taken, step=1.08, reach=300.0):
    """the kit's added-tap legality (taps.grid_explicit_sites): inside the outline by `clear`, outside every halo-grown placement
    box, >= `clear` (per axis) from every tap before it.  Moves only the illegal taps to the nearest legal site (names and order
    kept) -> list of moves; raises when one has no legal site within `reach`."""
    eps = 1e-8
    taken = list(taken)

    def legal(x, y):
        return (clear - eps <= x <= w - clear + eps and clear - eps <= y <= h - clear + eps
                and not any(abs(x - a) < clear - eps and abs(y - b) < clear - eps for a, b in taken)
                and not any(a + eps < x < c - eps and b + eps < y < d - eps for a, b, c, d in boxes))
    offs = None
    later = [tuple(map(float, p["xy"])) for p in table]
    moves = []
    for k, p in enumerate(table):
        x0, y0 = later[k]
        if not legal(x0, y0):
            if offs is None:
                n = int(reach / step)
                offs = sorted((abs(i) + abs(j), i * step, j * step) for i in range(-n, n + 1) for j in range(-(n - abs(i)), n - abs(i) + 1))
            best = None
            for d, dx, dy in offs:
                x, y = round(x0 + dx, 3), round(y0 + dy, 3)
                if legal(x, y):
                    if not any(abs(x - a) < clear - eps and abs(y - b) < clear - eps for a, b in later[k + 1:]):
                        best = (x, y, d)
                        break
                    best = best or (x, y, d)       # a site that pushes a later tap: only when nothing else is legal
            if best is None:
                raise ValueError(f"hgtile8: added tap {p['name']} at {[x0, y0]} has no legal site within {reach} um")
            p["xy"] = [best[0], best[1]]
            moves.append(dict(name=p["name"], old=[x0, y0], new=p["xy"], um=round(best[2], 3)))
        taken.append(tuple(map(float, p["xy"])))
    return moves


def legalize_taps(plan, types, tools, plan_path, violations):
    """grid+explicit types: re-seat every added clock tap the moved cores made illegal, then prove it with schema.tap_grid"""
    sys.path.insert(0, str(tools))
    import schema as SC
    from placement_obstacles import placement_boxes
    P = SC.Plan(plan, plan_path)
    out = {}
    for tn in sorted(types):
        t = plan["partition_types"][tn]
        ck = t.get("clock") or {}
        if ck.get("tap_mode") != "grid+explicit" or not ck.get("added_taps"):
            continue
        typ = P.types[tn]
        clear = SC.type_tap_clear(typ)
        w, h = typ["outline_um"]
        grid = [(x, y) for _, x, y in SC._grid_taps(P, tn)]
        out[tn] = seat_added_taps(ck["added_taps"], w, h, clear, list(placement_boxes(typ, halo=clear).values()), grid)
        if typ is not t:
            typ["clock"]["added_taps"] = copy.deepcopy(ck["added_taps"])
    P = SC.Plan(plan, plan_path)
    for tn in out:
        try:
            SC.tap_grid(P, tn)
        except Exception as e:  # noqa: BLE001  the row must not hand over a type the tap solve refuses
            violations.append(f"{tn}: tap solve fails: {str(e)[:200]}")
    return out


def reset_sources(t):
    """(name, status pins) of every reset collector source / child of a soft type (the pins stay on their die-face bus)"""
    lc = (t.get("clock") or {}).get("landing_contract") or {}
    if not lc.get("collector_tree") or lc["collector_tree"].get("hard"):
        return []
    return [(s.get("name") or s.get("inst") or s.get("source"), s.get("status_pins_xy_um") or [s.get("xy_um")])
            for s in list(lc.get("collector_local_sources") or []) + list(lc.get("collector_children") or [])]


def far_sources(tree, sources, reach=REACH):
    """sources with no node of the solved reset tree (root or relay, any depth) within `reach` of all their pins"""
    nodes = [tree["root"]] + [r["xy"] for r in tree["relays"]]
    return [(n, pins) for n, pins in sources
            if min(max(abs(p[0] - v[0]) + abs(p[1] - v[1]) for p in pins) for v in nodes) > reach + 1e-6]


def reset_reach(plan, types, tools, plan_path, violations, rounds=3):
    """a re-tile moves the reset consumers, so the solved tree can leave a face-bus source with no relay in reach: give each
    such source a local reset tap on the way from its pins to the nearest tree node, just inside reach (a leaf relay lands
    there with the shortest extension of the tree), and re-solve until none is left"""
    sys.path.insert(0, str(tools))
    import schema as SC
    import reset_tree as RT
    out, pending = {}, [tn for tn in sorted(types) if reset_sources(plan["partition_types"][tn])]
    for rnd in range(rounds + 1):
        P, bad, nodes = SC.Plan(plan, plan_path), {}, {}
        for tn in pending:
            try:
                tree = RT.for_type(P, tn)
                far = far_sources(tree, reset_sources(plan["partition_types"][tn]))
            except Exception as e:  # noqa: BLE001  a type whose reset tree no longer solves must not be handed over
                violations.append(f"{tn}: reset tree solve fails: {str(e)[:200]}")
                continue
            if far:
                bad[tn] = far
                nodes[tn] = [tree["root"]] + [r["xy"] for r in tree["relays"]]
        if not bad:
            return out
        if rnd == rounds:
            break
        for tn, far in bad.items():
            t = plan["partition_types"][tn]
            w, h = t["outline_um"]
            e = RT.CLEAR_UM
            boxes = RT.blockages(t)
            taps = t["reset"].setdefault("local_taps_um", [])
            for name, pins in far:
                px = sum(p[0] for p in pins) / len(pins)
                py = sum(p[1] for p in pins) / len(pins)
                nx, ny = min(nodes[tn], key=lambda v: abs(v[0] - px) + abs(v[1] - py))
                f = min(1.0, (REACH - 4 * G - 25.0 * rnd * 4) / max(abs(nx - px) + abs(ny - py), 1e-6))
                f = max(f, 0.0)
                x = min(max(px + (nx - px) * f, 4 * G), w - 4 * G)
                y = min(max(py + (ny - py) * f, 4 * G), h - 4 * G)
                x, y = RT.push_off((x, y), boxes, (e, e, w - e, h - e))
                xy = [round(x, 3), round(y, 3)]
                if xy not in taps:
                    taps.append(xy)                   # appended last: earlier consumer indices do not move
                    out.setdefault(tn, []).append(dict(source=name, tap_um=xy))
        pending = sorted(bad)
    violations += [f"{tn}: reset source {n} has no relay within {REACH} um" for tn, far in bad.items() for n, _ in far]
    return out


SIDE_EXT = (".json", ".lef")


def side_refs(node, key=""):
    """(key, relative file reference) of every side input a type names (core LEFs, pin tables, sidecars)"""
    if isinstance(node, dict):
        for k, v in node.items():
            yield from side_refs(v, k)
    elif isinstance(node, list):
        for v in node:
            yield from side_refs(v, key)
    elif isinstance(node, str) and node.endswith(SIDE_EXT) and "/" in node and " " not in node and (
            key == "lef" or key.endswith("_file") or key.endswith("sidecar")):
        yield key, node


def missing_inputs(plan, types, plan_dir, root):
    """side inputs that resolve neither from the plan-of-record dir nor from the source tree (a pin table may also sit above
    its core's LEF, as the kit's loader allows): one line each, nothing is guessed"""
    plan_dir, root, out = Path(plan_dir), Path(root), []
    for tn in types:
        t = plan["partition_types"][tn]
        lefs = [root / c["lef"] for c in t.get("hard_cores", []) if c.get("lef")]
        for key, ref in sorted(set(side_refs(t))):
            p = Path(ref)
            if p.is_absolute():
                ok = p.is_file()
            elif key == "lef":
                ok = (root / p).is_file()
            else:
                ok = (plan_dir / p).is_file() or (root / p).is_file() or any((a / p).is_file() for x in lefs for a in x.parents)
            if not ok:
                out.append(f"{tn}: {key} {ref}")
    return out


def apply_core_delta(plan, delta):
    """a plan delta (applies_to a core module; set / was) on every partition type's hard cores of that module -> count.  Refuses a
    core whose current value is neither the delta's `was` nor already its `set`, and a delta that matches nothing"""
    m = re.search(r"hard core with module (\S+)", delta.get("applies_to", ""))
    if not m:
        raise SystemExit("KV_HGTILE8 core delta: cannot read the module from applies_to: %r" % delta.get("applies_to"))
    mod, n = m.group(1), 0
    for tn, t in plan["partition_types"].items():
        for c in t.get("hard_cores") or []:
            if c.get("module") != mod:
                continue
            for k, v in delta["set"].items():
                if c.get(k) not in (v, delta["was"].get(k)):
                    raise SystemExit(f"KV_HGTILE8 core delta {mod}: {tn} {c.get('inst')} {k} = {c.get(k)!r}, "
                                     f"expected {delta['was'].get(k)!r}")
                c[k] = copy.deepcopy(v)
            n += 1
    if not n:
        raise SystemExit(f"KV_HGTILE8 core delta {mod}: no hard core with that module")
    return n


def main(argv):
    pin, pout, report = argv[:3]
    a = argv[3:]
    rx = a[a.index("--types") + 1] if "--types" in a else r"^kv3_hg(_|$)"
    keep = "--keep-counts" in a
    ew = float(a[a.index("--ectl-width") + 1]) if "--ectl-width" in a else None    # else the plan's own core outlines
    # side inputs resolve through --plan-dir (the plan-of-record dir; default: the input's own dir) and --root (the source
    # tree; default: cwd), so the input plan itself may sit anywhere
    root = Path(a[a.index("--root") + 1] if "--root" in a else ".").resolve()
    plan_dir = Path(a[a.index("--plan-dir") + 1] if "--plan-dir" in a else Path(pin).resolve().parent).resolve()
    plan_path = plan_dir / Path(pin).name
    pin, pout, report = (str(Path(x).resolve()) for x in (pin, pout, report))
    plan = json.loads(Path(pin).read_text())
    base_plan = copy.deepcopy(plan)
    tools = a[a.index("--tools") + 1] if "--tools" in a else None
    types = sorted(k for k in plan["partition_types"] if re.search(rx, k))
    out, viol = {}, []
    deltas = {}
    for i, x in enumerate(a):                          # --core-delta FILE (repeatable): new core outlines / pin tables
        if x == "--core-delta":
            deltas[Path(a[i + 1]).name] = apply_core_delta(plan, json.loads((root / a[i + 1]).read_text()))
    if deltas:
        print("KV_HGTILE8 core deltas applied (hard cores)", json.dumps(deltas), flush=True)
    gone = missing_inputs(plan, types, plan_dir, root)
    if gone:
        raise SystemExit(f"KV_HGTILE8 MISSING INPUTS ({len(gone)}; --plan-dir {plan_dir}, --root {root}): " + "; ".join(gone[:40]))
    if tools:
        tools = str(Path(tools).resolve())
    os.chdir(root)                                     # core LEFs are named relative to the source tree
    for tn in types:
        new, rep = retile(plan["partition_types"][tn], keep, ew)
        plan["partition_types"][tn] = new
        out[tn] = rep
        viol += [f"{tn}: {v}" for v in rep["violations"]]
        print("KV_HGTILE8", tn, "cores", len(new["hard_cores"]), "viol", len(rep["violations"]), "head_gap", rep["min_head_gap_um"],
              "windows_moved", rep["moved_port_windows"], json.dumps(rep["counts"]), flush=True)
    if not types:
        raise SystemExit("KV_HGTILE8: no type matches " + rx)
    die = {}
    if tools and not keep:
        die_refit(plan, base_plan, set(types), tools, die)
        print("KV_HGTILE8 die refit", json.dumps({k: die.get(k) for k in ("hops_over_final", "lanes_cycles_added_total", "ft_slots_stations_changed")})[:900],
              "rounds", [(r["lanes_over"], r.get("stations_inserted")) for r in die.get("refit_rounds", [])], flush=True)
    for tn in types:                                  # after the die refit (it drops the sites of a slot it changes)
        out[tn]["wide_banks"] = spread_banks(plan["partition_types"][tn], [(a, b) for _, a, b in out[tn]["strips_um"]])
    print("KV_HGTILE8 wide banks", json.dumps(out[types[0]]["wide_banks"])[:700], flush=True)
    tap_moves = {}
    if tools:
        tap_moves = legalize_taps(plan, types, tools, plan_path, viol)
        print("KV_HGTILE8 added taps re-seated", sum(map(len, tap_moves.values())), "in", len(tap_moves), "types, max um",
              max((m["um"] for v in tap_moves.values() for m in v), default=0), flush=True)
    reset_added = {}
    if tools:
        reset_added = reset_reach(plan, types, tools, plan_path, viol)
        print("KV_HGTILE8 reset taps added for far sources", sum(map(len, reset_added.values())), json.dumps(reset_added)[:600], flush=True)
    Path(pout).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(dict(types=out, keep_counts=keep, violations=viol, die_refit=die, added_tap_moves=tap_moves,
                                            reset_local_taps_added=reset_added,
                                            core_deltas=deltas,
                                            tap_types=types,
                                            intended_drops=["partition_types.%s.clock.added_taps*" % t for t in types]), indent=1) + "\n")
    tcl_dir = Path(report).parent / (Path(report).stem + ".tcl.d")
    tcl_dir.mkdir(exist_ok=True)
    for tn, r in out.items():
        (tcl_dir / (tn + ".tcl")).write_text(kit_tcl(r))
    if viol:
        raise SystemExit("KV_HGTILE8 SELF-GATE FAIL: " + "; ".join(viol[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
