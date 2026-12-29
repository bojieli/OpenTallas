#!/usr/bin/env python3
"""block_metal.py -- the REAL routing-layer metal of a routed block, for the die abstracts (DIE-INTEG ABSOBS 12-01).

Cause: die kits without --views use plan stand-in abstracts (OBS = M1-M3 plus planned hard cores), so the die router sees
no block metal on M4-M9 although signed views carry signal metal there (M8 under the leftover-M8 grant, M4-M7 own logic).

  openroad -no_splash -exit -python block_metal.py extract --odb 6_final.odb --type T --out T.bm.json.gz [--raw T.raw.gz]
  python3 block_metal.py show MAP...                      per-layer real metal of each map
  python3 block_metal.py cover --lef ABSTRACT.lef MAP     gate: real metal not covered by the abstract's OBS / pins
  python3 block_metal.py apply --abstracts KIT/abstracts --plan PLAN --maps DIR --out DIR2     rewrite a kit COPY
  die_trial.py kit ... --block-metal DIR [--block-metal-gate fail|report] [--block-metal-require]

MAP schema ot_block_metal/1 (type frame, nm): size_nm; layers {L: {rects: flat [x0,y0,x1,y1,...] superset of every real
shape on that layer (signal wires / vias / bterm pins, PG wires / vias, hard-macro LEF OBS / pins), merged along the
preferred direction per track bin, gaps <= gap_nm closed, cross extent never wider than the shapes in the bin}};
stats {L: {signal|pg|macro|pin|route_obs: [shapes, area_um2]}}; route_obs {L: flat rects} = the database's routing
obstructions (NOT metal; kept separately).  A superset by construction: every real shape lies inside the union of rects.
"""
import argparse
import array
import gzip
import hashlib
import json
import os
import re
import sys
import time
from collections import defaultdict

SCHEMA = "ot_block_metal/1"
LAYERS = ("M3", "M4", "M5", "M6", "M7", "M8", "M9")        # layers a die abstract may leave open: M3 (DIE-S81 12-23: the bay halo needs real M3) .. M9; M1-M2 are blanket OBS
ALL_LAYERS = ("M1", "M2") + LAYERS
CHECK_ONLY = ("M3",)                                       # mapped for the bay halo / cover gate, NOT written as OBS: the stand-in blanket M3 already covers the block (a 2.7M-rect M3 map would bloat every abstract)
UPPER = ("M10", "M11", "M12", "M13")                      # stack13 layers above M9: map them with --layers when a block routes there
HORIZ = {"M2", "M4", "M6", "M8", "M10", "M12"}            # preferred directions (M1/M3/M5/M7/M9/M11/M13 vertical)
PITCH = {"M3": 36, "M4": 48, "M5": 48, "M6": 64, "M7": 64, "M8": 80, "M9": 80,
         "M10": 124, "M11": 124, "M12": 720, "M13": 720}  # nm, track pitch = cross bin (M10-M13: stack13.py STACK13 table, M12/M13 thick pitch 720 nm)
GAP_NM = 200
BIG_BINS = 8                                              # a shape wider than this many bins is kept as itself
CLASSES = ("signal", "pg", "macro", "pin")
_RECT = re.compile(r"^\s*RECT\s+(?:MASK\s+\d+\s+)?(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s*;")


def above_mapped(name, layers):
    """True when metal layer `name` (M<n>) lies above the highest layer in `layers`: shapes there would be missing from the map"""
    m = re.match(r"M(\d+)$", name)
    top = max(int(x[1:]) for x in layers)
    return bool(m) and int(m.group(1)) > top


def map_layers(m):
    """the metal layers (M<n>, any n) a map carries rects on, in stack order: what a reader must read"""
    return tuple(sorted((L for L, v in m.get("layers", {}).items() if re.match(r"M\d+$", L) and v), key=lambda x: int(x[1:])))


def read_layers(m, layers, what):
    """the layers a reader of map `m` covers.  layers None: every layer the map has.  Given: they must include every layer the
    map has rects on; metal that would be left unread (M10-M13 of a map read with the M4-M9 default) is an error, never dropped"""
    have = map_layers(m)
    if layers is None:
        return have
    left = [L for L in have if L not in layers]
    if left:
        raise ValueError(f"{what}: map {m.get('type')} has metal on {left} that this reader would silently drop "
                         f"(layers {list(layers)}): read them (--layers) or extract the map without them")
    return tuple(layers)


def compact(rects, layer, gap=GAP_NM):
    """superset of the union of rects [(x0,y0,x1,y1)] (nm), merged per track bin along the preferred direction"""
    h = layer in HORIZ
    p = PITCH[layer]
    bins = defaultdict(list)
    out = []
    for x0, y0, x1, y1 in rects:
        a0, a1, c0, c1 = (x0, x1, y0, y1) if h else (y0, y1, x0, x1)
        if a1 <= a0 or c1 <= c0:
            continue
        k0, k1 = c0 // p, (c1 - 1) // p
        if k1 - k0 >= BIG_BINS:
            out.append((x0, y0, x1, y1))
            continue
        for k in range(k0, k1 + 1):
            bins[k].append((a0, a1, max(c0, k * p), min(c1, (k + 1) * p)))
    for k, v in bins.items():
        v.sort()
        s, e, lo, hi = v[0]
        for a0, a1, c0, c1 in v[1:]:
            if a0 <= e + gap:
                e = max(e, a1)
                lo, hi = min(lo, c0), max(hi, c1)
            else:
                out.append((s, lo, e, hi) if h else (lo, s, hi, e))
                s, e, lo, hi = a0, a1, c0, c1
        out.append((s, lo, e, hi) if h else (lo, s, hi, e))
    out.sort()
    return out


def _quads(flat):
    it = iter(flat)
    return zip(it, it, it, it)


def load_map(path):
    with gzip.open(path, "rt") as fh:
        d = json.load(fh)
    if d.get("schema") != SCHEMA:
        raise ValueError(f"{path}: not a {SCHEMA} map")
    return d


def find_map(directory, tn):
    p = os.path.join(str(directory), f"{tn}.bm.json.gz")
    return p if os.path.isfile(p) else None


def layer_rects(m, layer, key="layers"):
    v = m.get(key, {}).get(layer)
    if v is None:
        return []
    return list(_quads(v["rects"] if isinstance(v, dict) else v))


class Index:
    """rect lookup by overlap: small rects in a 2-D grid, tall rects in x columns only, wide rects in y rows only"""
    LONG = 8                                     # cells

    def __init__(self, rects, cell=2000):
        self.c = cell
        self.g, self.x, self.y, self.big = defaultdict(list), defaultdict(list), defaultdict(list), []
        c = cell
        for h in rects:
            i0, i1, j0, j1 = h[0] // c, h[2] // c, h[1] // c, h[3] // c
            wide, tall = i1 - i0 >= self.LONG, j1 - j0 >= self.LONG
            if wide and tall:
                self.big.append(h)
            elif tall:
                for i in range(i0, i1 + 1):
                    self.x[i].append(h)
            elif wide:
                for j in range(j0, j1 + 1):
                    self.y[j].append(h)
            else:
                for i in range(i0, i1 + 1):
                    for j in range(j0, j1 + 1):
                        self.g[i, j].append(h)

    def near(self, r):
        """the rects overlapping r (positive area), deduplicated"""
        c = self.c
        i0, i1, j0, j1 = r[0] // c, r[2] // c, r[1] // c, r[3] // c
        seen = list(self.big)
        if self.x:
            for i in (range(i0, i1 + 1) if i1 - i0 < len(self.x) else [k for k in self.x if i0 <= k <= i1]):
                seen += self.x.get(i, ())
        if self.y:
            for j in (range(j0, j1 + 1) if j1 - j0 < len(self.y) else [k for k in self.y if j0 <= k <= j1]):
                seen += self.y.get(j, ())
        if self.g:
            if (i1 - i0 + 1) * (j1 - j0 + 1) <= len(self.g):
                for i in range(i0, i1 + 1):
                    for j in range(j0, j1 + 1):
                        seen += self.g.get((i, j), ())
            else:
                for (i, j), v in self.g.items():
                    if i0 <= i <= i1 and j0 <= j <= j1:
                        seen += v
        a0, b0, a1, b1 = r
        return {h for h in seen if h[0] < a1 and h[2] > a0 and h[1] < b1 and h[3] > b0}


def layer_array(m, layer, key="layers"):
    """layer_rects as an (n, 4) int32 array: 16 bytes a rect instead of ~200"""
    import numpy as np
    v = m.get(key, {}).get(layer)
    flat = [] if v is None else v["rects"] if isinstance(v, dict) else v
    a = np.array(flat, dtype=np.int64)
    if a.size and (a.min() < -2**31 or a.max() >= 2**31):
        raise ValueError(f"{layer}: a coordinate does not fit 32 bits")
    return a[:a.size - a.size % 4].reshape(-1, 4).astype(np.int32)


class PackedIndex:
    """Index with the same answers from arrays (~40 bytes a rect): for block metal of hundreds of types held at once"""
    LONG = Index.LONG

    def __init__(self, rects, cell=2000):
        import numpy as np
        self.c, self.r = cell, np.asarray(rects, dtype=np.int32).reshape(-1, 4)
        lo, hi = self.r[:, :2] // cell, self.r[:, 2:] // cell
        wide, tall = ((hi - lo)[:, i] >= self.LONG for i in (0, 1))
        self.big = np.flatnonzero(wide & tall).astype(np.int32)
        ax = lambda pick, d: (np.flatnonzero(pick), lo[pick, d], hi[pick, d])
        self.x, self.y = self._pack(*ax(tall & ~wide, 0)), self._pack(*ax(wide & ~tall, 1))
        n = np.flatnonzero(~wide & ~tall)                 # grid cells: first spread over the columns, then over the rows
        own, i = self._spread(lo[n, 0], hi[n, 0])
        n = n[own]
        own, j = self._spread(lo[n, 1], hi[n, 1])
        self.g = self._table(self._key(i[own], j), n[own])

    @staticmethod
    def _key(i, j):
        return (i.astype("int64") << 32) + (j.astype("int64") + 2**31)

    @staticmethod
    def _spread(a, b):
        import numpy as np
        k = (b - a + 1).astype(np.int64)
        own = np.repeat(np.arange(len(a)), k)
        return own, (np.arange(k.sum()) - np.repeat(np.cumsum(k) - k, k) + np.repeat(a, k)).astype(np.int32)

    @staticmethod
    def _table(keys, idx):
        import numpy as np
        o = np.argsort(keys, kind="stable")
        u, at = np.unique(keys[o], return_index=True)
        return u, np.append(at, len(o)).astype(np.int64), idx[o].astype(np.int32)

    def _pack(self, idx, a, b):
        own, k = self._spread(a, b)
        return self._table(k, idx[own])

    @staticmethod
    def _get(t, lo, hi, out):
        import numpy as np
        a, b = np.searchsorted(t[0], [lo, hi + 1])
        if b > a:
            out.append(t[2][t[1][a]:t[1][b]])

    def near(self, r):
        """the rects overlapping r (positive area), deduplicated"""
        import numpy as np
        c, out = self.c, [self.big]
        i0, i1, j0, j1 = int(r[0] // c), int(r[2] // c), int(r[1] // c), int(r[3] // c)
        self._get(self.x, i0, i1, out)
        self._get(self.y, j0, j1, out)
        for i in range(i0, i1 + 1):
            self._get(self.g, (i << 32) + j0 + 2**31, (i << 32) + j1 + 2**31, out)
        q = self.r[np.concatenate(out)]
        a0, b0, a1, b1 = r
        return set(map(tuple, q[(q[:, 0] < a1) & (q[:, 2] > a0) & (q[:, 1] < b1) & (q[:, 3] > b0)].tolist()))


def subtract(rects, holes, cell=2000):
    """rects minus the union of holes (both (x0,y0,x1,y1) nm)"""
    if not holes:
        return list(rects)
    idx = Index(holes, cell)
    out = []
    for r in rects:
        parts = [r]
        for h in sorted(idx.near(r)):
            nxt = []
            for a, b, c, d in parts:
                if h[0] >= c or h[2] <= a or h[1] >= d or h[3] <= b:
                    nxt.append((a, b, c, d))
                    continue
                if h[1] > b:
                    nxt.append((a, b, c, h[1]))
                if h[3] < d:
                    nxt.append((a, h[3], c, d))
                y0, y1 = max(b, h[1]), min(d, h[3])
                if h[0] > a:
                    nxt.append((a, y0, h[0], y1))
                if h[2] < c:
                    nxt.append((h[2], y0, c, y1))
            parts = nxt
            if not parts:
                break
        out += parts
    return out


def area_um2(rects):
    return sum((c - a) * (d - b) for a, b, c, d in rects) * 1e-6


def lef_cover(text_or_lines):
    """{layer: [rect nm]} of every OBS and PIN rect of a LEF macro (what the die router already knows about)"""
    lines = text_or_lines.splitlines() if isinstance(text_or_lines, str) else text_or_lines
    out = defaultdict(list)
    lay = None
    for ln in lines:
        s = ln.lstrip()
        if s.startswith("LAYER "):
            lay = s.split()[1]
            continue
        if s.startswith("RECT"):
            m = _RECT.match(ln)
            if m and lay:
                a, b, c, d = (int(round(float(v) * 1000)) for v in m.groups())
                out[lay].append((min(a, c), min(b, d), max(a, c), max(b, d)))
    return dict(out)


# ---------------------------------------------------------------------------------------------- abstract truth + gate
PIN_CLEAR_NM = {"M3": 18, "M4": 24, "M5": 24, "M6": 32, "M7": 32, "M8": 40, "M9": 40,         # asap7 1x min spacing
                "M10": 62, "M11": 62, "M12": 360, "M13": 360}                        # stack13.lef SPACING (M10/M11 table min, M12/M13 flat)
SIZE_TOL_NM = 1


def lef_parts(text):
    """-> (size_nm (w, h) or None, {layer: pin rects}, {layer: obs rects}) of a one-macro LEF text"""
    size = None
    m = re.search(r"\bSIZE\s+([\d.]+)\s+BY\s+([\d.]+)", text)
    if m:
        size = (int(round(float(m.group(1)) * 1000)), int(round(float(m.group(2)) * 1000)))
    i = re.search(r"(?m)^[ \t]*OBS[ \t]*$", text)
    head, tail = (text[:i.start()], text[i.end():]) if i else (text, "")
    return size, lef_cover(head), lef_cover(tail)


def pin_windows(pins, layer):
    c = PIN_CLEAR_NM[layer]
    return [(a - c, b - c, d + c, e + c) for a, b, d, e in pins.get(layer, [])]


def _contained(rects, within):
    """the rects not inside a single rect of `within` (cheap de-duplication against blanket OBS)"""
    if not within:
        return rects
    idx = Index(within)
    return [r for r in rects if not any(h[0] <= r[0] + 1 and h[1] <= r[1] + 1 and h[2] >= r[2] - 1 and h[3] >= r[3] - 1
                                        for h in idx.near(r))]


def check_size(m, size_nm, what):
    if abs(m["size_nm"][0] - size_nm[0]) > SIZE_TOL_NM or abs(m["size_nm"][1] - size_nm[1]) > SIZE_TOL_NM \
            or any(abs(v) > SIZE_TOL_NM for v in m.get("origin_nm", [0, 0])):
        raise ValueError(f"{what}: block metal map {m['type']} is {m['size_nm']} at {m.get('origin_nm')} nm, "
                         f"abstract is {list(size_nm)} nm (stale view: extract the map from a view of this outline)")


def add_obs(text, m, merge_nm=None, layers=None, residue=False):
    """the abstract LEF `text` with OBS added for the real block metal of map `m` on `layers`: every map rect, minus a
    min-spacing window around the abstract's own pins on that layer (pin access), minus rects an existing OBS rect
    already contains.  merge_nm: close gaps up to this length along the preferred direction (coarser superset).
    residue (DIE-HEAD 12-23, kit 2h: the abstract's M3 OBS is the plan's coarse one, so real M3 sticks out of it by slivers and the gate fails): the
    CHECK_ONLY layers of a default call are written too, but ONLY the part of the real metal that the abstract's OBS and pins (grown 1 nm, as gate() does)
    do not already cover.  Off: nothing changes (no M3 written).
    -> (new text, stats {layer: rects added})"""
    size, pins, obs = lef_parts(text)
    if size is None:
        raise ValueError("add_obs: abstract has no SIZE")
    check_size(m, size, "add_obs")
    layers_default = layers is None
    layers = read_layers(m, layers, "add_obs")
    if layers_default and not residue:
        layers = tuple(L for L in layers if L not in CHECK_ONLY)
    block, st = [], {}
    for L in layers:
        rs = layer_rects(m, L)
        if not rs:
            continue
        if merge_nm and merge_nm > m.get("gap_nm", GAP_NM):
            rs = compact(rs, L, merge_nm)
        W, H = size
        rs = [(max(a, 0), max(b, 0), min(c, W), min(d, H)) for a, b, c, d in rs]
        rs = [r for r in rs if r[2] > r[0] and r[3] > r[1]]
        rs = _contained(rs, obs.get(L, []))
        if residue and layers_default and L in CHECK_ONLY:
            rs = subtract(rs, [(a - 1, b - 1, c + 1, d + 1) for a, b, c, d in obs.get(L, []) + pins.get(L, [])])
        rs = subtract(rs, pin_windows(pins, L))
        if not rs:
            continue
        st[L] = len(rs)
        block.append(f"    LAYER {L} ;\n" + "".join(
            "      RECT %.3f %.3f %.3f %.3f ;\n" % (a / 1000, b / 1000, c / 1000, d / 1000) for a, b, c, d in rs))
    if not block:
        return text, st
    ob = re.search(r"(?m)^[ \t]*OBS[ \t]*$", text)
    if ob:
        end = re.compile(r"(?m)^[ \t]*END[ \t]*$").search(text, ob.end())
        if not end:
            raise ValueError("add_obs: OBS section without END")
        return text[:end.start()] + "".join(block) + text[end.start():], st
    end = re.search(r"(?m)^END[ \t]+(?!LIBRARY)\S+[ \t]*$", text)
    if not end:
        raise ValueError("add_obs: no macro END")
    return text[:end.start()] + "  OBS\n" + "".join(block) + "  END\n" + text[end.start():], st


def gate(text, m, layers=None):
    """coverage verdict of one abstract against one map.  uncovered: real metal in no OBS / pin rect and outside every
    pin window; pin_window: real metal exposed only because it lies within min spacing of an abstract pin (reported:
    it is normally that pin's own wire)."""
    size, pins, obs = lef_parts(text)
    check_size(m, size, "gate")
    layers = read_layers(m, layers, "gate")
    un, near = {}, {}
    for L in layers:
        metal = layer_rects(m, L)
        if not metal:
            continue
        have = [(a - 1, b - 1, c + 1, d + 1) for a, b, c, d in obs.get(L, []) + pins.get(L, [])]
        left = subtract(metal, have)
        if not left:
            continue
        far = subtract(left, pin_windows(pins, L))
        a_far, a_all = area_um2(far), area_um2(left)
        if a_far > 0:
            un[L] = [round(a_far, 4), len(far)]
        if a_all - a_far > 0:
            near[L] = round(a_all - a_far, 4)
    return dict(ok=not un, uncovered=un, pin_window_um2=near)


ORIENT = {"R0": (1, 0, 0, 1), "R90": (0, -1, 1, 0), "R180": (-1, 0, 0, -1), "R270": (0, 1, -1, 0),
          "MY": (-1, 0, 0, 1), "MX": (1, 0, 0, -1), "MXR90": (0, 1, 1, 0), "MYR90": (0, -1, -1, 0)}


def orient_xy(orient, x, y):
    """OpenDB orientation about the master origin (placement then shifts the bounding box to the instance location)"""
    a, b, c, d = ORIENT[str(orient)]
    return a * x + b * y, c * x + d * y


# ------------------------------------------------------------------------------------------------ openroad extraction
def extract(odb_path, tname, out_path, raw_path=None, gap=GAP_NM, mapped=LAYERS, allow_unmapped=False):
    import odb
    t0 = time.time()
    db = odb.dbDatabase.create()
    r = odb.read_db(db, odb_path)
    db = r if r is not None and hasattr(r, "getChip") else db
    block = db.getChip().getBlock()
    dbu = block.getDbUnitsPerMicron()
    if dbu != 1000:
        k = 1000.0 / dbu
    else:
        k = None
    tech = db.getTech()
    die = block.getDieArea()
    lay_t = tuple(mapped)
    want = set(lay_t)
    above = defaultdict(int)     # shapes on layers above the highest mapped one (an error unless allow_unmapped)
    # raw[layer][class] = array of x0,y0,x1,y1,port
    raw = {L: [array.array("i") for _ in CLASSES] for L in ("M1", "M2", "M3") + lay_t}
    stats = {L: defaultdict(lambda: [0, 0.0]) for L in ("M1", "M2", "M3") + lay_t}
    lname = {}

    def ln(layer):
        i = layer.getId()
        if i not in lname:
            lname[i] = layer.getName()
        return lname[i]

    def add(L, cls, x0, y0, x1, y1, port=-1):
        s = stats.get(L)
        if s is None:
            if above_mapped(L, lay_t):
                above[L] += 1
            return
        e = s[CLASSES[cls]]
        e[0] += 1
        e[1] += (x1 - x0) * (y1 - y0)
        if L in want:
            raw[L][cls].extend((x0, y0, x1, y1, port))

    vcache = {}

    def via_boxes(via, tag):
        key = (tag, via.getId())
        v = vcache.get(key)
        if v is None:
            v = []
            for b in via.getBoxes():
                lay = b.getTechLayer()
                if lay is not None and (ln(lay) in raw or above_mapped(ln(lay), lay_t)):
                    v.append((ln(lay), b.xMin(), b.yMin(), b.xMax(), b.yMax()))
            vcache[key] = v
        return v

    D = odb.dbWireDecoder
    END, POINT, POINT_EXT, RECT = D.END_DECODE, D.POINT, D.POINT_EXT, D.RECT
    dec = D()
    pitr, path, pshape = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    ports = []
    nets = patches = 0
    for net in block.getNets():
        pg = net.getSigType() in ("POWER", "GROUND")
        cls = 1 if pg else 0
        bts = net.getBTerms()
        port = -1
        if len(bts):
            port = len(ports)
            ports.append([bt.getName() for bt in bts])
            for bt in bts:
                for bp in bt.getBPins():
                    for b in bp.getBoxes():
                        lay = b.getTechLayer()
                        if lay is not None:
                            add(ln(lay), 3 if not pg else 1, b.xMin(), b.yMin(), b.xMax(), b.yMax(), port)
        for sw in net.getSWires():
            for s in sw.getWires():
                if s.isVia():
                    via = s.getTechVia()
                    tag = "t"
                    if via is None:
                        via = s.getBlockVia()
                        tag = "b"
                    x, y = s.getViaXY()
                    for L, a, b, c, d in via_boxes(via, tag):
                        add(L, cls, x + a, y + b, x + c, y + d, port)
                else:
                    lay = s.getTechLayer()
                    if lay is not None:
                        add(ln(lay), cls, s.xMin(), s.yMin(), s.xMax(), s.yMax(), port)
        w = net.getWire()
        if w is None:
            continue
        nets += 1
        # segments and vias: OpenDB's path iterator (widths, extensions and non-default rules applied by OpenDB)
        pitr.begin(w)
        while pitr.getNextPath(path):
            while pitr.getNextShape(pshape):
                q = pshape.shape
                if q.isVia():
                    via = q.getTechVia()
                    tag = "t"
                    if via is None:
                        via = q.getVia()
                        tag = "b"
                    x, y = q.getViaXY()
                    for L, a, b, c, d in via_boxes(via, tag):
                        add(L, cls, x + a, y + b, x + c, y + d, port)
                else:
                    lay = q.getTechLayer()
                    if lay is not None:
                        add(ln(lay), cls, q.xMin(), q.yMin(), q.xMax(), q.yMax(), port)
        # RECT patches (not returned by the path iterator): opcode data dx1 dy1 dx2 dy2 relative to the last point
        dec.begin(w)
        last = None
        while True:
            op = dec.next()
            if op == POINT:
                last = dec.getPoint()
            elif op == POINT_EXT:
                last = dec.getPoint_ext()[:2]
            elif op == RECT:
                j = dec.getJunctionId()
                a, b, c, d = (w.getData(j + i) for i in range(4))
                x, y = last
                add(ln(dec.getLayer()), cls, x + min(a, c), y + min(b, d), x + max(a, c), y + max(b, d), port)
                patches += 1
            elif op == END:
                break
    t1 = time.time()
    macros = defaultdict(int)
    mcache = {}
    for inst in block.getInsts():
        mst = inst.getMaster()
        if not mst.isBlock():
            continue
        name = mst.getName()
        macros[name] += 1
        g = mcache.get(name)
        if g is None:
            g = []
            for b in mst.getObstructions():
                lay = b.getTechLayer()
                if lay is not None:
                    g.append((ln(lay), b.xMin(), b.yMin(), b.xMax(), b.yMax()))
            for mt in mst.getMTerms():
                for mp in mt.getMPins():
                    for b in mp.getGeometry():
                        lay = b.getTechLayer()
                        if lay is not None:
                            g.append((ln(lay), b.xMin(), b.yMin(), b.xMax(), b.yMax()))
            mcache[name] = g
        orient = inst.getOrient()
        lx, ly = inst.getLocation()
        corners = [orient_xy(orient, x, y) for x in (0, mst.getWidth()) for y in (0, mst.getHeight())]
        dx, dy = lx - min(c[0] for c in corners), ly - min(c[1] for c in corners)
        for L, a, b, c, d in g:
            if L not in raw:
                continue
            (u0, v0), (u1, v1) = orient_xy(orient, a, b), orient_xy(orient, c, d)
            add(L, 2, min(u0, u1) + dx, min(v0, v1) + dy, max(u0, u1) + dx, max(v0, v1) + dy)
    robs = {L: array.array("i") for L in lay_t}
    for o in block.getObstructions():
        b = o.getBBox()
        lay = b.getTechLayer()
        if lay is None:
            continue
        nm = ln(lay)
        if nm not in stats:
            if above_mapped(nm, lay_t):          # a routing obstruction above the mapped top is as unmapped as metal there
                above[nm] += 1
            continue
        e = stats[nm]["route_obs"]
        e[0] += 1
        e[1] += (b.xMax() - b.xMin()) * (b.yMax() - b.yMin())
        if nm in robs:
            robs[nm].extend((b.xMin(), b.yMin(), b.xMax(), b.yMax()))
    if above and not allow_unmapped:
        raise ValueError("%s: block metal / obstructions above the last mapped layer %s: %s -- extract with --layers M4,...,M13 (or --allow-unmapped to drop it knowingly)" % (
            odb_path, max(lay_t, key=lambda x: int(x[1:])), dict(sorted(above.items()))))
    if k is not None:
        raise SystemExit(f"block_metal: unexpected database unit {dbu}")
    layers = {}
    for L in lay_t:
        def gen(L=L):
            for arr in raw[L]:
                for i in range(0, len(arr), 5):
                    yield arr[i], arr[i + 1], arr[i + 2], arr[i + 3]
        rs = compact(gen(), L, gap)
        if rs:
            layers[L] = dict(rects=[v for q in rs for v in q])
    st = {L: {c: [n, round(a * 1e-6, 3)] for c, (n, a) in s.items()} for L, s in stats.items() if s}
    h = hashlib.sha256()
    with open(odb_path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    d = dict(schema=SCHEMA, type=tname, design=block.getName(), odb=os.path.abspath(odb_path), odb_sha256=h.hexdigest(),
             size_nm=[die.xMax() - die.xMin(), die.yMax() - die.yMin()], origin_nm=[die.xMin(), die.yMin()], gap_nm=gap,
             macros=dict(macros), nets_routed=nets, patches=patches, stats=st, layers=layers,
             route_obs={L: list(v) for L, v in robs.items() if len(v)}, secs=round(time.time() - t0, 1),
             wire_secs=round(t1 - t0, 1))
    tmp = f"{out_path}.tmp{os.urandom(4).hex()}"
    with gzip.open(tmp, "wt", compresslevel=4) as fh:
        json.dump(d, fh, separators=(",", ":"))
    os.replace(tmp, out_path)
    if raw_path:
        hdr = dict(ports=ports, classes=list(CLASSES), layers={L: [len(a) for a in raw[L]] for L in lay_t},
                   itemsize=array.array("i").itemsize)
        rtmp = f"{raw_path}.tmp{os.urandom(4).hex()}"
        with gzip.open(rtmp, "wb", compresslevel=1) as fh:
            b = json.dumps(hdr).encode()
            fh.write(len(b).to_bytes(8, "little") + b)
            for L in lay_t:
                for a in raw[L]:
                    fh.write(a.tobytes())
        os.replace(rtmp, raw_path)
    print("OT_BLOCK_METAL", tname, "secs", d["secs"], {L: len(v["rects"]) // 4 for L, v in layers.items()}, flush=True)


def load_raw(path, layers=None):
    """-> (ports, {layer: [array of x0,y0,x1,y1,port per class]}) for every layer of the file (layers: a subset to return; a
    layer the file does not hold is an error, a file layer outside `layers` is skipped knowingly)"""
    with gzip.open(path, "rb") as fh:
        n = int.from_bytes(fh.read(8), "little")
        hdr = json.loads(fh.read(n))
        if layers is not None and [L for L in layers if L not in hdr["layers"]]:
            raise ValueError(f"{path}: raw file holds {list(hdr['layers'])}, not {[L for L in layers if L not in hdr['layers']]}")
        out = {}
        for L, counts in hdr["layers"].items():           # file order = byte order
            v = []
            for cnt in counts:
                a = array.array("i")
                a.frombytes(fh.read(cnt * hdr["itemsize"]))
                v.append(a)
            if layers is None or L in layers:
                out[L] = v
    return hdr["ports"], out


def type_modules(plan_path):
    """{type: physical abstract module name} of a die plan (die_trial.standin_module_names)"""
    with open(plan_path) as fh:
        T = json.load(fh)["partition_types"]
    n = defaultdict(int)
    for t in T.values():
        n[t["module"]] += 1
    return {k: (t["module"] if n[t["module"]] == 1 else f"{t['module']}__{k}") for k, t in T.items()}


def apply_kit(a):
    layers = tuple(a.layers.split(",")) if a.layers else None      # None: every layer of each map
    mods = type_modules(a.plan)
    os.makedirs(a.out, exist_ok=True)
    if os.path.samefile(a.out, a.abstracts):
        raise SystemExit("apply: --out must not be the input abstracts directory")
    rep = {}
    for tn, mod in sorted(mods.items()):
        src = os.path.join(a.abstracts, f"{mod}.lef")
        if not os.path.isfile(src):
            continue
        with open(src) as fh:
            text = fh.read()
        f = find_map(a.maps, tn)
        if f is None:
            rep[tn] = dict(status="UNVERIFIED no block metal map")
        else:
            m = load_map(f)
            before = gate(text, m, layers)
            text, st = add_obs(text, m, a.merge_nm, layers)
            after = gate(text, m, layers)
            rep[tn] = dict(status="PASS" if after["ok"] else "FAIL", odb_sha256=m["odb_sha256"], added=st,
                           uncovered_before=before["uncovered"], uncovered_after=after["uncovered"],
                           pin_window_um2=after["pin_window_um2"])
        with open(os.path.join(a.out, f"{mod}.lef"), "w") as fh:
            fh.write(text)
    with open(os.path.join(a.out, "block_metal.json"), "w") as fh:
        json.dump(rep, fh, indent=1)
    c = defaultdict(int)
    for v in rep.values():
        c[v["status"].split()[0]] += 1
    print("OT_BLOCK_METAL_APPLY", dict(c))
    return 1 if c["FAIL"] else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("extract")
    e.add_argument("--odb", required=True)
    e.add_argument("--type", required=True)
    e.add_argument("--out", required=True)
    e.add_argument("--raw")
    e.add_argument("--gap-nm", type=int, default=GAP_NM)
    e.add_argument("--layers", default=",".join(LAYERS), help="layers to map (default M4-M9); a database with metal above the last one is an error")
    e.add_argument("--allow-unmapped", action="store_true", help="drop metal above the last mapped layer instead of failing")
    s = sub.add_parser("show")
    s.add_argument("maps", nargs="+")
    c = sub.add_parser("cover", help="gate one abstract LEF against one map (exit 1: real metal uncovered)")
    c.add_argument("--lef", required=True)
    c.add_argument("map")
    p = sub.add_parser("apply", help="add the real-metal OBS to every abstract of a die kit COPY (never a live kit)")
    p.add_argument("--abstracts", required=True, help="KIT/abstracts")
    p.add_argument("--maps", required=True, help="directory of <type>.bm.json.gz")
    p.add_argument("--kit-json", help="KIT/kit.json: type -> physical module names (default: LEF file stem = type module)")
    p.add_argument("--plan", help="die plan (type -> module) when the kit.json has none")
    p.add_argument("--out", required=True)
    p.add_argument("--merge-nm", type=int)
    p.add_argument("--layers", help="comma list (default: every layer each map has; a map with metal outside the list is an error)")
    a = ap.parse_args(argv)
    if a.cmd == "extract":
        extract(a.odb, a.type, a.out, a.raw, a.gap_nm, tuple(a.layers.split(",")), a.allow_unmapped)
    elif a.cmd == "show":
        for f in a.maps:
            m = load_map(f)
            print(m["type"], m["design"], [v / 1000 for v in m["size_nm"]], json.dumps(m["stats"]),
                  "rects", json.dumps({L: len(m["layers"][L]["rects"]) // 4 for L in map_layers(m)}))
    elif a.cmd == "apply":
        return apply_kit(a)
    else:
        with open(a.lef) as fh:
            r = gate(fh.read(), load_map(a.map))
        print(json.dumps(r))
        return 0 if r["ok"] else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
