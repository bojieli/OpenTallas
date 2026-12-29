#!/usr/bin/env python3
"""clock_bay_openings.py -- die-abstract openings at the die clock bays, and ONLY there (DIE-INTEG CLKBAY).

A plan stand-in abstract covers M1-M3 (and planned regions above) with blanket obstructions.  For every bay the die clock tree
uses in a type, this opens only what the bay map proves free in the block's routed database:
  M1, M2      the 1.62 x 0.27 um cell body (a legal bay has no block signal metal there; the followpin rails feed the cell);
  M3 .. M9    two clear via columns of the bay (clock_free_bays: no block signal, PG stripe or routing obstruction M2-M8).
The real block metal (die_trial --block-metal) is added to the abstract AFTER the cut, so no opening can re-expose it: the
openings only remove stand-in cover that the database shows is not metal.
Merging (bounded rectangle count): two openings of one row are joined only when the whole span between them is proven free
by the same map (one run of legal bodies for M1 / M2, one run of clear columns for the upper layers): never by growing into
unproven area.  Fewer distinct bays (clock_bay_legal reuse) is what bounds the count most.
"""
import bisect
import os
import re
from collections import defaultdict

BODY_LAYERS = ("M1", "M2")
COLUMN_LAYERS = tuple(f"M{i}" for i in range(3, 15))          # R22: up to the M13 / M14 die clock
MERGE_GAP_NM = 20000
# QC-DIE 12-09: the router's via enclosure and pin-access via are wider than the exact cell body / via column; every rect of an
# opening grows by this much in x on each side (stand-in cover only: the real block metal is added after the cut).  0 = exact.
OPEN_MARGIN_NM = int(os.environ.get("OT_BAY_OPEN_MARGIN_NM", "0"))
# DIE-S81 12-22 (a5c tiles t6_5 / t6_6: 271 of 272 die-clock M4-M7 residue rows sit at a die repeater landing, 219 overlap or touch
# block cover beside the 0.162 x 0.180 um column): the router's landing pad needs the layer's SPACING around the column.  OFF by
# default (HALO_NM None: output byte-identical); die_trial --bay-halo sets it (and needs --block-metal).  The halo grows ONLY on layers
# whose real metal the block-metal map covers (block_metal.LAYERS = M3..M9): a halo on M10+ would open area nothing checks and
# nothing puts back.  Extend this table together with block_metal.LAYERS.  Values nm, stack13.lef wide-metal spacing: 72 on M4-M7
# (width >= 25 / 33 nm), 40 on M8 / M9.  M3 (DIE-S81 12-23, a5e tile t5_6: 22 M3 Metal Spacing / EOL markers at die repeaters, the
# column edge touched the blanket M3 OBS; M3 spacing 18 nm, end-of-line 25 within 12.5, end-to-end 31, corner 20): 36 nm, one track.
# A type whose map has no M3 gets the other layers' halo only (die_trial.halo_for_type), M3 stays an exact column.
# M10-M13 and M14 (not defined in stack13.lef): no halo.
SPACING_HALO_NM = {"M3": 36, "M4": 72, "M5": 72, "M6": 72, "M7": 72, "M8": 40, "M9": 40}
HALO_NM = None


def set_halo(on=True, table=None):
    """switch the landing halo on (table {layer: nm}, default SPACING_HALO_NM) or off"""
    global HALO_NM
    HALO_NM = dict(table or SPACING_HALO_NM) if on else None


def grow(r, nm):
    """r grown by nm on all four sides (never below 0)"""
    return (max(0, r[0] - nm), max(0, r[1] - nm), r[2] + nm, r[3] + nm)


def _run_of(runs, starts, x):
    k = bisect.bisect_right(starts, x) - 1
    return k if k >= 0 and x <= runs[k][1] else None


def body_openings(bm, bays, max_gap_nm=MERGE_GAP_NM):
    """[(x0, y0, x1, y1)] type frame nm: the bodies, joined inside one run of legal positions"""
    W, H = bm.body
    by = defaultdict(list)
    for x, y in set(bays):
        by[y].append(x)
    out = []
    for y, xs in sorted(by.items()):
        _, runs, starts = bm.rows[y]
        xs.sort()
        a, b, run = xs[0], xs[0] + W, _run_of(runs, starts, xs[0])
        for x in xs[1:]:
            r = _run_of(runs, starts, x)
            if r is not None and r == run and x - b <= max_gap_nm:
                b = max(b, x + W)
                continue
            out.append((a, y, b, y + H))
            a, b, run = x, x + W, r
        out.append((a, y, b, y + H))
    return out


def _clear_span(bm, y, y0, y1, x0, x1):
    """True when a column is proven clear at every x in [x0, x1 - column] for the whole height [y0, y1]"""
    cw, ch = bm.d["criterion"]["column_nm"]
    got = {y + dy: rs for dy, rs in bm.cols.get(y, [])}
    need, top = y0, y1
    for base in sorted(got):
        if base > need or base + ch <= need:
            continue
        if not any(a <= x0 and x1 - cw <= b for a, b in got[base]):
            continue
        need = base + ch
        if need >= top:
            return True
    return False


class Columns:
    """the two via columns to open at a bay: the first two non-overlapping clear columns of the map that also stay clear of
    the type's block metal {layer: [rect nm]} (an abstract-truth superset: opening a column it covers would give no access)"""

    def __init__(self, bm, blocked=None, n=2):
        import block_metal as BM
        self.bm, self.cache, self.n = bm, {}, n
        all_ = {L: BM.PackedIndex(rs) for L, rs in (blocked or {}).items() if len(rs) and (L in COLUMN_LAYERS or (HALO_NM and L in HALO_NM))}
        self.idx = [v for L, v in all_.items() if L in COLUMN_LAYERS]
        # halo on: a column is only chosen when the layer-spacing halo around it holds no real block metal either (else the
        # bay's other column, or no column: the opening would sit on real metal)
        self.hidx = {L: v for L, v in all_.items() if HALO_NM and L in HALO_NM}

    def __call__(self, x, y):
        got = self.cache.get((x, y))
        if got is None:
            got = []
            for c in sorted(self.bm.columns(x, y)) if self.idx or self.n != 2 else self.bm.two_columns(x, y):
                if got and c[0] < got[-1][2]:
                    continue
                if any(True for i in self.idx for _ in i.near(c)):
                    continue
                if any(True for L, i in self.hidx.items() for _ in i.near(grow(c, HALO_NM[L]))):
                    continue
                got.append(c)
                if len(got) == self.n:
                    break
            self.cache[x, y] = got
        return got


def column_openings(bm, bays, max_gap_nm=MERGE_GAP_NM, columns=None):
    """[(x0, y0, x1, y1)]: two columns per bay, joined along a row when the span between them is proven clear (and, with a
    Columns filter, free of block metal)"""
    by = defaultdict(list)
    for x, y in sorted(set(bays)):
        two = (columns or bm.two_columns)(x, y)
        if not two:
            raise ValueError(f"{bm.type}: bay {(x, y)} has no clear column in its map")
        for a, b, c, d in two:
            by[y, b, d].append((a, c))
    out = []
    for (y, y0, y1), spans in sorted(by.items()):
        spans.sort()
        a, b = spans[0]
        for c, d in spans[1:]:
            if c <= b or (c - b <= max_gap_nm and _clear_span(bm, y, y0, y1, a, d)
                          and not (columns and any(True for i in columns.idx for _ in i.near((b, y0, c, y1))))):
                b = max(b, d)
                continue
            out.append((a, y0, b, y1))
            a, b = c, d
        out.append((a, y0, b, y1))
    return out


def widen(rects, margin_nm):
    """every rect grown by margin_nm in x on both sides (never below 0)"""
    return [(max(0, a - margin_nm), b, c + margin_nm, d) for a, b, c, d in rects] if margin_nm else list(rects)


def openings(bm, bays, max_gap_nm=MERGE_GAP_NM, columns=None, margin_nm=None):
    """{layer: [rect nm]} for the used bays [(x, y)] of one type"""
    m = OPEN_MARGIN_NM if margin_nm is None else margin_nm
    body, cols = widen(body_openings(bm, bays, max_gap_nm), m), widen(column_openings(bm, bays, max_gap_nm, columns), m)
    if HALO_NM:
        return {**{L: body for L in BODY_LAYERS}, **{L: [grow(r, HALO_NM[L]) for r in cols] if L in HALO_NM else cols
                                                      for L in COLUMN_LAYERS}}
    return {**{L: body for L in BODY_LAYERS}, **{L: cols for L in COLUMN_LAYERS}}


def rect_minus(rect, holes):
    """rect minus the union of holes as horizontal bands, equal free x-intervals of adjacent bands merged (sweep)"""
    x0, y0, x1, y1 = rect
    hs = sorted(((max(a, x0), max(b, y0), min(c, x1), min(d, y1)) for a, b, c, d in holes
                 if a < x1 and c > x0 and b < y1 and d > y0), key=lambda h: h[1])
    ys = sorted({y0, y1} | {v for h in hs for v in (h[1], h[3])})
    out, open_, active, k = [], {}, [], 0
    for ya, yb in zip(ys, ys[1:]):
        while k < len(hs) and hs[k][1] <= ya:
            active.append(hs[k])
            k += 1
        active = [h for h in active if h[3] > ya]
        free, cur = [], x0
        for a, c in sorted((h[0], h[2]) for h in active):
            if a > cur:
                free.append((cur, a))
            cur = max(cur, c)
        if cur < x1:
            free.append((cur, x1))
        nxt = {}
        for f in free:
            nxt[f] = open_.pop(f, ya)
        out += [(a, s, c, ya) for (a, c), s in open_.items()]
        open_ = nxt
    out += [(a, s, c, y1) for (a, c), s in open_.items()]
    return out


def _decompose(rect, holes):
    """the smaller of the horizontal-band and vertical-band decompositions"""
    h = rect_minus(rect, holes)
    t = rect_minus((rect[1], rect[0], rect[3], rect[2]), [(b, a, d, c) for a, b, c, d in holes])
    return h if len(h) <= len(t) else [(a, b, c, d) for b, a, d, c in t]


_RECT = re.compile(r"^(\s*)RECT\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s*;\s*$")
GRID_NM = 16000                  # bucket edge of the hole index (open_lef)


class HoleGrid:
    """the holes of one layer in a uniform grid: near(rect) = every hole whose CLOSED box meets the rect's closed box, plus
    possibly others in the same buckets (rect_minus filters again, so the result of _decompose does not depend on the extras and
    not on the order of the holes).  Empty (zero-width / zero-height) holes are indexed too: rect_minus lets them split a rect.
    A view LEF carries up to millions of OBS rects per layer; testing each against every opening was rects x openings
    (hd_mesh: 20 M rects x 1300 openings, 60 min; hd_tile 104 min)."""

    def __init__(self, holes, grid=GRID_NM):
        self.holes, self.g, self.cells = list(holes), grid, defaultdict(list)
        for i, (a, b, c, d) in enumerate(self.holes):
            for gx in range(min(a, c) // grid, max(a, c) // grid + 1):
                for gy in range(min(b, d) // grid, max(b, d) // grid + 1):
                    self.cells[gx, gy].append(i)

    def near(self, rect):
        x0, y0, x1, y1 = rect
        if x1 <= x0 or y1 <= y0:                       # a degenerate rect: keep the old path (all holes)
            return self.holes
        g, seen = self.g, set()
        for gx in range(x0 // g, x1 // g + 1):
            for gy in range(y0 // g, y1 // g + 1):
                seen.update(self.cells.get((gx, gy), ()))
        return [self.holes[i] for i in sorted(seen)]


def open_lef(text, opens):
    """cut the openings {layer: [rect nm]} out of every OBS RECT of that layer and of the PG pin RECTs on M7 (signal and
    clock pins are never touched) -> (text, {layer: [obs rects in, out]})"""
    out, st = [], defaultdict(lambda: [0, 0])
    grids = {}
    ctx = layer = use = None
    for ln in text.split("\n"):
        s = ln.strip()
        if re.match(r"^OBS\b", s):
            ctx, layer = "obs", None
        elif re.match(r"^PIN\b", s):
            ctx, layer, use = "pin", None, None
        elif ctx == "pin" and s.startswith("USE "):
            use = s.split()[1]
        elif ctx == "pin" and re.match(r"^END\s+\S+", s):
            ctx = None
        elif ctx == "obs" and s == "END":
            ctx = None
        elif s.startswith("LAYER "):
            layer = s.split()[1]
        m = _RECT.match(ln)
        cut = m and layer in opens and (ctx == "obs" or (ctx == "pin" and use in ("POWER", "GROUND") and layer == "M7"))
        if not cut:
            out.append(ln)
            continue
        r = tuple(int(round(float(m.group(i)) * 1000)) for i in range(2, 6))
        if layer not in grids:
            grids[layer] = HoleGrid(opens[layer])
        near = grids[layer].near(r)
        pieces = _decompose(r, near)
        if ctx == "obs":
            st[layer][0] += 1
            st[layer][1] += len(pieces)
        out += [f"{m.group(1)}RECT {a / 1000:.4f} {b / 1000:.4f} {c / 1000:.4f} {d / 1000:.4f} ;" for a, b, c, d in pieces]
    return "\n".join(out), dict(st)


def access(bm, bays, final_obs, n=2):
    """how many used bays still have an access in the FINAL abstract {layer: [rect nm]}: body clear on M1 / M2 and n
    non-overlapping map columns (counted under "two"; "one" = fewer but at least one) clear of every obstruction on
    M3 .. M9"""
    import block_metal as BM
    idx = {L: BM.Index(rs) for L, rs in final_obs.items() if rs}
    W, H = bm.body

    def free(L, r):
        return L not in idx or not any(True for _ in idx[L].near(r))
    res = dict(bays=0, two=0, one=0, none=0, body_blocked=0, blocked_by={})
    why = defaultdict(int)
    for x, y in sorted(set(bays)):
        res["bays"] += 1
        if not all(free(L, (x, y, x + W, y + H)) for L in BODY_LAYERS):
            res["body_blocked"] += 1
        got = []
        for c in sorted(bm.columns(x, y)):
            if got and c[0] < got[-1][2]:
                continue
            hit = next((L for L in COLUMN_LAYERS if not free(L, grow(c, HALO_NM[L]) if HALO_NM and L in HALO_NM else c)), None)
            if hit is None:
                got.append(c)
                if len(got) == n:
                    break
            else:
                why[hit] += 1
        res["two" if len(got) == n else "one" if got else "none"] += 1
    res["blocked_by"] = dict(why)
    return res
