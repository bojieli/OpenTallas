#!/usr/bin/env python3
"""core_view_db.py: does a core view (LEF) tell the parent router the truth about the counted core database?  (COORD 12-25, S81-COL / KV-HUB-HGI)

  openroad -python -exit core_view_db.py            CVD_ODB=6_final.odb CVD_OUT=x.json.gz: pins, cuts V1-V7 and metal M1-M9 of the database; M1-M3, V1, V2
                                                    also inside its standard cells and macros (VIEW-LOW 12-26)
  core_view_db.py compare VIEW.lef TRUTH.json.gz    one line per finding; exit 0 faithful, 1 not, 2 cannot compare
  core_view_db.py form VIEW.lef TRUTH.json.gz OUT   VIEW + the missing cut blockages (nothing else changes); the result is compared again
  core_view_db.py stage KIT                         what gen_phys does with every new kit: macros/<name>.lef -> the proven view of the same core build
                                                    (only before the floorplan: a placed database keeps the view it was made with)

lef_overrides/core_cuts.tsv lists the proven views: name, sha256 of the present view, sha256 of the proven one, sha256 of the counted database.  The files
lie in the store of the corrected views (lef_view_store/<sha256>/<name>, a declared input of the generation sandbox).  A row is made with "form" and
added only after the router's pin access check of the new view passed.
"""
import gzip
import json
import os
import re
import sys
from pathlib import Path

NEAR = 50
CUTS = {"V3": ("M3", "M4"), "V4": ("M4", "M5"), "V5": ("M5", "M6"), "V6": ("M6", "M7"), "V7": ("M7", "M8")}
METALS = ("M4", "M5", "M6", "M7", "M8", "M9")
# VIEW-LOW 12-26 (KV-HG, KV-PV): the blanket blockage of M1-M3 of qkd_ectlk_q3 89f5f528f043 ends 1.153 um below the outline; the core's M2 / M3 above it was in no
# view, the parent kv3_hg_v3 routed over it (21 shorts), and this comparison started at M4
LOW = ("M1", "M2", "M3")
LOW_CUTS = {"V1": ("M1", "M2"), "V2": ("M2", "M3")}
SCHEMA = "opentallas.core_view_db.v2"     # v1: extracts without M1-M3; they cannot prove a view and are refused
PG = ("POWER", "GROUND")
_NUM = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


class Index:
    """rectangles in a grid; hits(r) = those that overlap r (touching edges do not count)"""

    def __init__(self, rects, cell=2000):
        self.c, self.r, self.g = cell, list(rects), {}
        self.big = []
        for i, (a, b, c, d) in enumerate(self.r):
            if (c // cell - a // cell + 1) * (d // cell - b // cell + 1) > 400:
                self.big.append(i)                      # blanket OBS: tested for every query, not spread over the grid
                continue
            for x in range(a // cell, c // cell + 1):
                for y in range(b // cell, d // cell + 1):
                    self.g.setdefault((x, y), []).append(i)

    def hits(self, q):
        a, b, c, d = q
        s = set(self.big)
        for x in range(a // self.c, c // self.c + 1):
            for y in range(b // self.c, d // self.c + 1):
                s.update(self.g.get((x, y), ()))
        return [self.r[i] for i in s if self.r[i][0] < c and self.r[i][2] > a and self.r[i][1] < d and self.r[i][3] > b]

    def covers(self, q):
        """is q inside the UNION of the rectangles?"""
        rest = [q]
        for h in self.hits(q):
            nxt = []
            for a, b, c, d in rest:
                x0, y0, x1, y1 = max(a, h[0]), max(b, h[1]), min(c, h[2]), min(d, h[3])
                if x0 >= x1 or y0 >= y1:
                    nxt.append((a, b, c, d))
                    continue
                nxt += [r for r in ((a, b, c, y0), (a, y1, c, d), (a, y0, x0, y1), (x1, y0, c, y1)) if r[0] < r[2] and r[1] < r[3]]
            rest = nxt
            if not rest:
                return True
        return not rest


def _nm(s):
    return int(round(float(s) * 1000))


def read_lef(path):
    return parse_lef(Path(path).read_text(), path)


def parse_lef(text, path="LEF text"):
    """first macro of the LEF -> dict(macro, size, pins {name: {use, shapes [(layer, rect)]}}, obs {layer: [rect]}); polygons stop the comparison"""
    out = dict(macro=None, size=None, pins={}, obs={})
    pin = lay = None
    obs = False
    for ln in text.splitlines():
        t = ln.split()
        if not t:
            continue
        k = t[0]
        if k == "MACRO":
            if out["macro"]:
                break
            out["macro"] = t[1]
        elif k == "SIZE" and out["macro"] and pin is None:
            v = _NUM.findall(ln)
            out["size"] = (_nm(v[0]), _nm(v[1]))
        elif k == "PIN":
            pin, lay = t[1], None
            out["pins"].setdefault(pin, dict(use="SIGNAL", shapes=[]))
        elif k == "OBS":
            obs, lay = True, None
        elif k == "END":
            if pin and len(t) > 1 and t[1] == pin:
                pin = None
            elif len(t) == 1 and pin is None:
                obs = False
        elif k == "USE" and pin:
            out["pins"][pin]["use"] = t[1]
        elif k == "LAYER" and (pin or obs):
            lay = t[1]
        elif k == "POLYGON" and (pin or obs):
            raise ValueError(f"{path}: POLYGON shapes are not read")
        elif k == "RECT" and (pin or obs):
            r = tuple(_nm(x) for x in _NUM.findall(ln[ln.index("RECT") + 4:].split("MASK")[-1])[-4:])
            if pin:
                out["pins"][pin]["shapes"].append((lay, r))
            else:
                out["obs"].setdefault(lay, []).append(r)
    if not out["macro"] or not out["size"]:
        raise ValueError(f"{path}: no MACRO / SIZE")
    return out


def read_truth(path):
    op = gzip.open if str(path).endswith(".gz") else open
    with op(path, "rt") as f:
        d = json.load(f)
    if d.get("schema") == "opentallas.core_view_db.v1":
        raise ValueError(f"{path}: extract without M1 to M3 (made before 12-26): read the database again")
    if d.get("schema") != SCHEMA:
        raise ValueError(f"{path}: not a core_view_db extract")
    return d


def _foreign_shapes(shapes, bad, metal, cuts):
    """a corrected view extends a pin over its own wire and via pads (abstract_exact PIN-EOL, pin stack).  Such a shape is right when it is real metal that
    is connected to a shape of the database pin: it touches one on its layer, or a real cut joins the two.  -> the shapes for which this does not hold"""
    good = [x for x in shapes if x not in bad]
    rest = [x for x in bad if x[0] in metal and metal[x[0]].covers(x[1])]
    grew = True
    while grew:
        grew = False
        for x in list(rest):
            L, r = x
            for M, g in good:
                q = (max(r[0], g[0]), max(r[1], g[1]), min(r[2], g[2]), min(r[3], g[3]))
                if q[0] > q[2] or q[1] > q[3]:
                    continue
                cl = next((c for c, pair in {**CUTS, **LOW_CUTS}.items() if {L, M} == set(pair)), None)
                if L == M or (cl and any(c[0] >= q[0] and c[1] >= q[1] and c[2] <= q[2] and c[3] <= q[3] for c in cuts[cl].hits(q))):
                    good.append(x)
                    rest.remove(x)
                    grew = True
                    break
    return [x for x in bad if x not in good]


def _split_at_pin(bad, idx):
    """a view may draw the database pin and the wire behind it as one rectangle: what counts is the covered area, not the list of rectangles (cfg7_seq_bfp 117d2223,
    12-25: 525 false pin differences).  -> {shape: (its pieces on the database pin, the rest of it)}"""
    out = {}
    for L, r in bad:
        on, rest = [], [r]
        for h in idx[L].hits(r) if L in idx else ():
            on.append((L, (max(r[0], h[0]), max(r[1], h[1]), min(r[2], h[2]), min(r[3], h[3]))))
            rest = [x for y in rest for x in _minus(y, h)]
        out[(L, r)] = (on, [(L, x) for x in rest])
    return out


def compare(view, truth):
    """-> dict(macro, size, pins, cuts {layer: [rect]}, open_cuts {layer: n}, metal {layer: n}, counts)"""
    v = read_lef(view) if not isinstance(view, dict) else view
    out = dict(macro=v["macro"], size=[], pins=[], cuts={}, open_cuts={}, metal={}, need={}, low={}, where={})
    if v["macro"] != truth["block"]:
        raise ValueError(f"view {v['macro']} against database of {truth['block']}")
    W, H = v["size"]
    if [W, H] != list(truth["size"]):
        out["size"].append(f"view {W}x{H} database {truth['size'][0]}x{truth['size'][1]} nm")
    tp = truth["pins"]
    for n in sorted(tp):
        if n not in v["pins"] or not v["pins"][n]["shapes"]:
            out["pins"].append(f"{n} missing in the view")
    metal = {L: Index([tuple(r) for r in truth["metal"].get(L, ())]) for L in LOW + METALS}
    cutidx = {L: Index([tuple(r) for r in truth["cuts"].get(L, ())]) for L in (*CUTS, *LOW_CUTS)}
    for n, p in sorted(v["pins"].items()):
        if n not in tp:
            out["pins"].append(f"{n} not in the database")
            continue
        idx = {}
        for L, *r in tp[n]["shapes"]:
            idx.setdefault(L, []).append(tuple(r))
        idx = {L: Index(rs) for L, rs in idx.items()}
        bad = [(L, r) for L, r in p["shapes"] if L not in idx or not idx[L].covers(r)]
        parts = _split_at_pin(bad, idx)
        # power may be offered on another layer than the database pin's, joined to it by real cuts (qkd_ahub: M6 straps below its M7 pins)
        seed = [(L, tuple(r)) for L, *r in tp[n]["shapes"]] if p["use"] in PG else []
        if len(bad) < len(p["shapes"]) or seed or any(on for on, _off in parts.values()):
            good = [x for x in p["shapes"] if x not in bad] + [q for on, _off in parts.values() for q in on]
            off = [q for _on, rest in parts.values() for q in rest]
            wrong = set(_foreign_shapes(good + seed + off, off, metal, cutidx))
            bad = [x for x in bad if wrong & set(parts[x][1])]
        if bad:
            out["pins"].append(f"{n}: {len(bad)} of {len(p['shapes'])} shapes not on the database pin, e.g. {bad[0][0]} {bad[0][1]}")
    obs = {L: Index(rs) for L, rs in v["obs"].items()}
    sig, allp = {}, {}
    for p in v["pins"].values():
        for L, r in p["shapes"]:
            allp.setdefault(L, []).append(r)
            if p["use"] not in PG:
                sig.setdefault(L, []).append(r)
    none = Index([])
    for cl, metals in CUTS.items():
        near = Index([(a - NEAR, b - NEAR, c + NEAR, d + NEAR) for m in metals for a, b, c, d in sig.get(m, ())])
        have = obs.get(cl, none)
        need = miss = opened = 0
        for r in truth["cuts"].get(cl, ()):
            r = tuple(r)
            g = (r[0] - NEAR, r[1] - NEAR, r[2] + NEAR, r[3] + NEAR)
            edge = g[0] < 0 or g[1] < 0 or g[2] > W or g[3] > H
            pin = bool(near.hits(r))
            free = False
            if not (edge or pin):                       # a via needs both metals: one blocked metal over the whole neighbourhood is enough
                free = not any(obs.get(m, none).covers(g) for m in metals)
            if not (edge or pin or free):
                continue
            need += 1
            if not have.covers(r):
                miss += 1
                opened += free
                out["cuts"].setdefault(cl, []).append(r)
        if need:
            out["need"][cl] = need
        if opened:
            out["open_cuts"][cl] = opened
    for L in METALS:
        idx = Index(v["obs"].get(L, []) + allp.get(L, []))
        n = 0
        for r in truth["metal"].get(L, ()):
            r = tuple(r)
            if not idx.covers(r):
                own = own_window(v, L, r)
                n += not own or not Index(idx.hits(r) + own).covers(r)
        if n:
            out["metal"][L] = n
    for L in LOW:
        rs = hidden_low(v, truth, L)
        if rs:
            out["metal"][L] = len(rs)
            out["low"][L] = [sum(1 for _r, cell in rs if not cell), sum(1 for _r, cell in rs if cell)]
            out["where"][L] = sides([r for r, _cell in rs], W, H)
    for cl, metals in LOW_CUTS.items():
        v.setdefault("low_obs", {}).update((m, Index(v["obs"].get(m, ()))) for m in metals if m not in v.get("low_obs", {}))
        rs = [r for r, _cell in real_shapes(v, truth, cl) if via_open(v, r, metals)]
        if rs:
            out["cuts"][cl], out["open_cuts"][cl], out["need"][cl] = rs, len(rs), len(rs)
    out["ok"] = not (out["size"] or out["pins"] or out["cuts"] or out["metal"])
    return out


def _place(r, orient, w, h):
    """rectangle of a master (w x h) -> the same in an instance with that orientation, from the lower left of the instance"""
    a, b, c, d = r
    return {"R0": (a, b, c, d), "MX": (a, h - d, c, h - b), "MY": (w - c, b, w - a, d), "R180": (w - c, h - d, w - a, h - b), "R90": (h - d, a, h - b, c),
            "R270": (b, w - c, d, w - a), "MXR90": (b, a, d, c), "MYR90": (h - d, w - c, h - b, w - a)}[orient]


def _view_index(v, layer):
    """(blockages and pins of the view on the layer, the large ones among them)"""
    k = v.setdefault("low_index", {})
    if layer not in k:
        rs = [tuple(r) for r in v["obs"].get(layer, ())] + [r for p in v["pins"].values() for L, r in p["shapes"] if L == layer]
        k[layer] = (Index(rs), sorted(rs, key=lambda r: (r[0] - r[2]) * (r[3] - r[1]))[:4])
    return k[layer]


def real_shapes(v, truth, layer):
    """[(rect, in a cell?)] of the database on M1-M3 / V1 / V2, from the nets and from inside the placed cells, that neither a blockage nor a pin of the view covers"""
    idx, big = _view_index(v, layer)

    def inside(q):
        return any(b[0] <= q[0] and b[1] <= q[1] and q[2] <= b[2] and q[3] <= b[3] for b in big)
    out = {}
    for r in list(truth["metal"].get(layer, ())) + list(truth["cuts"].get(layer, ())):
        r = tuple(r)
        if not inside(r) and not idx.covers(r):
            out[r] = False
    cells = truth.get("cells") or dict(masters=[], insts=[])
    shapes = {}
    for m, orient, x, y in cells["insts"]:
        k = (m, orient)
        if k not in shapes:
            M = cells["masters"][m]
            rs = [_place(s[1:], orient, *M["size"]) for s in M["shapes"] if s[0] == layer]
            shapes[k] = (rs, (min(r[0] for r in rs), min(r[1] for r in rs), max(r[2] for r in rs), max(r[3] for r in rs)) if rs else None)
        rs, box = shapes[k]
        if not rs or inside((x + box[0], y + box[1], x + box[2], y + box[3])):
            continue
        for a, b, c, d in rs:
            r = (x + a, y + b, x + c, y + d)
            if r not in out and not idx.covers(r):
                out[r] = True
    return sorted(out.items())


def hidden_low(v, truth, layer):
    """real_shapes without the metal that continues a signal pin and stays within its surroundings (own_window), as for M4 and above"""
    idx = _view_index(v, layer)[0]
    out = []
    for r, cell in real_shapes(v, truth, layer):
        own = own_window(v, layer, r)
        if not own or not Index(idx.hits(r) + own).covers(r):
            out.append((r, cell))
    return out


def via_open(v, r, metals):
    """is a V1 / V2 of the core unprotected?  Its spacing (18 nm) is that of M1-M3: where a blockage covers the cut on one of its two metals, the metal spacing keeps
    every parent via away, and the cut needs no blockage of its own"""
    return not any(v["low_obs"][m].covers(r) for m in metals)


def sides(rs, W, H, band=2000):
    """where the shapes lie: number within `band` nm of each edge of the outline (a corner counts at both edges) and in the inside"""
    o = dict(west=0, east=0, south=0, north=0, inside=0)
    for a, b, c, d in rs:
        at = [k for k, t in (("west", a < band), ("east", c > W - band), ("south", b < band), ("north", d > H - band)) if t]
        for k in at or ["inside"]:
            o[k] += 1
    return {k: n for k, n in o.items() if n}


# asap7_tech_1x_201209.lef: default via of each cut layer (cut half width, half length; pad on the metal above, half), every cut spacing 34 nm
VIA = {"V3": ((9, 12), (20, 12)), "V4": ((12, 12), (12, 23)), "V5": ((12, 16), (23, 16)), "V6": ((16, 16), (16, 27)), "V7": ((16, 16), (27, 16))}
CUT_SPACE, METAL_SPACE, END_SPACE = 34, 24, 40        # END_SPACE: end of line to end of line, along the long side of the via pad
UP = {"M3": "V3", "M4": "V4", "M5": "V5", "M6": "V6", "M7": "V7"}
RUN = 48                                  # a free run this long contains a track of the layer above whatever its offset (M4 / M5 pitch 48)


def access(view, cuts, metal_space=None):
    """which signal pins can a parent reach with the default via from the layer above?  cuts {layer: [rect]} = the blockages or real cuts to keep clear of.
    -> {pin: dict(free, cut, metal, edge)} of the pins without a free run of RUN nm on any shape: longest run in nm with both limits, with the cuts
    alone, with the metal OBS alone; edge = a shape touches the outline (the router can also enter in the plane)"""
    v = read_lef(view) if not isinstance(view, dict) else view
    W, H = v["size"]
    ci = {L: Index([(a - CUT_SPACE, b - CUT_SPACE, c + CUT_SPACE, d + CUT_SPACE) for a, b, c, d in rs]) for L, rs in cuts.items()}
    mi = {}
    for cl, (_c, (px, py)) in VIA.items():
        L = CUTS[cl][1]
        gx, gy = (METAL_SPACE, END_SPACE) if py > px else (END_SPACE, METAL_SPACE)
        if metal_space:
            gx = gy = metal_space
        mi[L] = Index([(a - gx, b - gy, c + gx, d + gy) for a, b, c, d in v["obs"].get(L, ())])
    none = Index([])
    out = {}

    def longest(lo, hi, bad):
        best, x = 0, lo
        for a, b in sorted(bad):
            if a > x:
                best = max(best, min(a, hi) - x)
            x = max(x, b)
        return max(best, hi - x)
    for n, p in v["pins"].items():
        if p["use"] in PG:
            continue
        got = dict(free=-1, cut=-1, metal=-1, edge=False)
        for L, (a, b, c, d) in p["shapes"]:
            if L not in UP:
                continue
            got["edge"] |= a <= 0 or b <= 0 or c >= W or d >= H
            cl = UP[L]
            (hx, hy), (px, py) = VIA[cl]
            tall = d - b >= c - a                              # slide the via along the long side, centred on the short one
            lo, hi, mid = (b + hy, d - hy, (a + c) // 2) if tall else (a + hx, c - hx, (b + d) // 2)
            if hi < lo:
                continue

            def blocked(index, qx, qy):
                q = (mid - qx, lo - qy, mid + qx, hi + qy) if tall else (lo - qx, mid - qy, hi + qx, mid + qy)
                return [(r[1] - qy, r[3] + qy) if tall else (r[0] - qx, r[2] + qx) for r in index.hits(q)]
            bc = blocked(ci.get(cl, none), hx, hy)
            bm = blocked(mi.get("M%d" % (int(L[1:]) + 1), none), px, py)
            for k, bad in (("cut", bc), ("metal", bm), ("free", bc + bm)):
                got[k] = max(got[k], longest(lo, hi, bad))
        if -1 < got["free"] < RUN:
            out[n] = got
    return out


WIDE_SPACE = 72                           # M4 / M5 spacing next to a shape wider than 24 nm (LEF SPACINGTABLE): what a grown box costs the router


def _minus(r, h):
    a, b, c, d = r
    x0, y0, x1, y1 = max(a, h[0]), max(b, h[1]), min(c, h[2]), min(d, h[3])
    if x0 >= x1 or y0 >= y1:
        return [r]
    return [q for q in ((a, b, c, y0), (a, y1, c, d), (a, y0, x0, y1), (x1, y0, c, y1)) if q[0] < q[2] and q[1] < q[3]]


def open_pins(view, truth):
    """S81-LEAF t30, 12-25 (DRT-0073 at 4 core pins): a corrected view blocks the core's metal GROWN by a spacing and the router adds its own spacing on
    top; the halo was cut back only 48 nm from a pin, less than the via pad (23) plus the spacing next to a wide shape (72) need.
    Around every signal pin that this can cost a landing, the OBS of the metal above is replaced by the real metal it covers.
    -> (drop {layer: [OBS rect]}, add {layer: [rect]}, [pins]).  The result blocks nothing new and uncovers no real metal."""
    v = read_lef(view) if not isinstance(view, dict) else view
    tight = access(v, {}, metal_space=WIDE_SPACE)
    pins = sorted(n for n, g in tight.items() if g["metal"] < RUN)
    zone = {}
    for n in pins:
        for L, (a, b, c, d) in v["pins"][n]["shapes"]:
            if L in UP:
                cl = UP[L]
                px, py = VIA[cl][1]
                (hx, hy) = VIA[cl][0]
                gx, gy = max(px - hx, 0) + WIDE_SPACE + RUN // 2, max(py - hy, 0) + WIDE_SPACE + RUN // 2
                zone.setdefault(CUTS[cl][1], []).append((a - gx, b - gy, c + gx, d + gy))
    drop, add = {}, {}
    for L, zs in zone.items():
        zi = Index(zs)
        real = Index([tuple(r) for r in truth["metal"].get(L, ())])
        old = v["obs"].get(L, [])
        union = Index(old)
        out = set()
        gone = []
        for r in sorted(set(old)):
            hz = zi.hits(r)
            if not hz:
                continue
            if all(real.covers((max(z[0], r[0]), max(z[1], r[1]), min(z[2], r[2]), min(z[3], r[3]))) for z in hz):
                continue                                    # nothing but real metal near the pins: already exact
            rest = [r]
            for z in hz:
                rest = [q for x in rest for q in _minus(x, z)]
            exact = []
            for m in sorted({m for z in hz for m in real.hits((max(z[0], r[0]), max(z[1], r[1]), min(z[2], r[2]), min(z[3], r[3])))}):
                if union.covers(m):                         # the whole real shape was blocked: keep it in one piece
                    exact.append(m)
                else:
                    exact.append((max(m[0], r[0]), max(m[1], r[1]), min(m[2], r[2]), min(m[3], r[3])))
            exact = [m for m in exact if zi.hits(m)]
            gone.append(r)
            out.update(rest)
            out.update(exact)
        if gone:
            drop[L], add[L] = gone, sorted(out)
    return drop, add, pins


def trim_pins(v, truth):
    """pin extensions that are longer than the real wire (a parent via there would land on nothing) cut back to the real metal connected to the pin.
    -> {(pin, layer, rect): [rect]} for the pins that also have a shape on the database pin; the rest of the real wire goes to the OBS (missing metal)"""
    out = {}
    metal = {L: Index([tuple(r) for r in truth["metal"].get(L, ())]) for L in LOW + METALS}
    cutidx = {L: Index([tuple(r) for r in truth["cuts"].get(L, ())]) for L in (*CUTS, *LOW_CUTS)}
    for n, p in v["pins"].items():
        db = {}
        for L, *r in (truth["pins"].get(n) or {}).get("shapes", ()):
            db.setdefault(L, []).append(tuple(r))
        bad = [(L, r) for L, r in p["shapes"] if L not in db or not Index(db[L]).covers(r)]
        if not bad:
            continue
        if len(bad) == len(p["shapes"]):                    # the database pin was narrowed (KV-SIGN 12-25, two clock pins of head_eighth e0/e5/e6)
            inside = [[r for r in db.get(L, ()) if x[0] <= r[0] and x[1] <= r[1] and r[2] <= x[2] and r[3] <= x[3]] for L, x in bad]
            if p["use"] not in PG and all(inside) and sum(len(rs) for rs in db.values()) == len({(L, r) for (L, _x), rs in zip(bad, inside) for r in rs}):
                out.update({(n, L, x): rs for (L, x), rs in zip(bad, inside)})
            continue
        bad = _foreign_shapes(p["shapes"], bad, metal, cutidx)
        good = [x for x in p["shapes"] if x not in bad]
        for L, (a, b, c, d) in bad:
            tall = d - b >= c - a
            runs = []                                       # stretches of the shape that are real over its full width
            for m in sorted(metal[L].hits((a, b, c, d)), key=lambda m: m[1] if tall else m[0]) if L in metal else ():
                if (m[0] > a or m[2] < c) if tall else (m[1] > b or m[3] < d):
                    continue
                lo, hi = (max(b, m[1]), min(d, m[3])) if tall else (max(a, m[0]), min(c, m[2]))
                if runs and lo <= runs[-1][1]:
                    runs[-1][1] = max(runs[-1][1], hi)
                else:
                    runs.append([lo, hi])
            new = [(L, (a, lo, c, hi) if tall else (lo, b, hi, d)) for lo, hi in runs]
            own = Index(db.get(L, ()))                      # a piece on the database's own pin shape is the pin, connected to its other shapes or not (power straps)
            lost = [x for x in _foreign_shapes(good + new, new, metal, cutidx) if not own.covers(x[1])]
            out[(n, L, (a, b, c, d))] = [r for _L, r in new if (_L, r) not in lost]
    return out


def edit_pins(text, macro, change):
    """the LEF text with single PIN rectangles of `macro` replaced: change {(pin, layer, rect): [rect]}"""
    out, inm, pin, lay = [], False, None, None
    for ln in text.splitlines(keepends=True):
        t = ln.split()
        k = t[0] if t else ""
        if k == "MACRO":
            inm = t[1] == macro
        elif inm and k == "PIN":
            pin, lay = t[1], None
        elif pin and k == "END" and t[1:] == [pin]:
            pin = None
        elif pin and k == "LAYER":
            lay = t[1]
        elif pin and k == "RECT":
            r = tuple(_nm(x) for x in _NUM.findall(ln[ln.index("RECT") + 4:].split("MASK")[-1])[-4:])
            if (pin, lay, r) in change:
                out += [ln[:ln.index("RECT")] + "RECT %.3f %.3f %.3f %.3f ;\n" % tuple(x / 1000 for x in q) for q in change[(pin, lay, r)]]
                continue
        out.append(ln)
    return "".join(out)


def own_window(v, layer, rect):
    """the surroundings (RUN nm) of the signal pin shapes that `rect` continues on the same layer: metal in contact with a pin is the pin's own net, so a parent
    shape there is already too near to the pin itself and the metal needs no blockage of its own"""
    if "sig_index" not in v:
        v["sig_index"] = {}
        for p in v["pins"].values():
            if p["use"] not in PG:
                for L, r in p["shapes"]:
                    v["sig_index"].setdefault(L, []).append(r)
        v["sig_index"] = {L: Index(rs) for L, rs in v["sig_index"].items()}
    if layer not in v["sig_index"]:
        return []
    a, b, c, d = rect
    return [(x1 - RUN, y1 - RUN, x2 + RUN, y2 + RUN) for x1, y1, x2, y2 in v["sig_index"][layer].hits((a - 1, b - 1, c + 1, d + 1))
            if x1 <= c and x2 >= a and y1 <= d and y2 >= b]


def missing_metal(v, truth):
    """real metal that is neither blocked nor a pin -> {layer: [rect]}, cut out of the signal pins"""
    out = {}
    for L in METALS:
        pins = [r for p in v["pins"].values() for M, r in p["shapes"] if M == L]
        have, pi = Index(v["obs"].get(L, []) + pins), Index(pins)
        for r in truth["metal"].get(L, ()):
            r = tuple(r)
            if have.covers(r):
                continue
            rest = [r]
            for h in pi.hits(r) + own_window(v, L, r):       # a blockage that touches the pin takes the router's access (ot_s81c_attn_hcore ld_wp[43])
                rest = [q for x in rest for q in _minus(x, h)]
            out.setdefault(L, []).extend(rest)
    for L in LOW:
        pi = Index([r for p in v["pins"].values() for M, r in p["shapes"] if M == L])
        got = set()
        for r, _cell in hidden_low(v, truth, L):
            rest = [r]
            for h in pi.hits(r) + own_window(v, L, r):
                rest = [q for x in rest for q in _minus(x, h)]
            got.update(rest)
        if got:
            out[L] = sorted(got)
    return out


def drop_obs(text, macro, drop):
    """the LEF text without the given OBS rectangles of `macro`"""
    want = {L: set(rs) for L, rs in drop.items()}
    out, inm, obs, lay = [], False, False, None
    for ln in text.splitlines(keepends=True):
        t = ln.split()
        k = t[0] if t else ""
        if k == "MACRO":
            inm = t[1] == macro
        elif inm and k == "OBS":
            obs, lay = True, None
        elif obs and k == "END":
            obs = False
        elif obs and k == "LAYER":
            lay = t[1]
        elif obs and k == "RECT" and lay in want:
            r = tuple(_nm(x) for x in _NUM.findall(ln[ln.index("RECT") + 4:].split("MASK")[-1])[-4:])
            if r in want[lay]:
                continue
        out.append(ln)
    return "".join(out)


def repair(path, truth, text=None, open_access=False, keep=()):
    """-> (new LEF text or None, receipt).  In this order: pin extensions cut back to real metal, uncovered real metal blocked, (open_access:
    pin access opened: only for a view that the router's pin access check has passed afterwards, COORD 12-25), missing cuts added.
    keep: pins whose extension is not cut back because the router needs it for access (qkd_ahub ck[3], ck[5]); they are listed.  The result is compared again and must be faithful except for cuts left out beside pins that no legal via can reach"""
    old = text = Path(path).read_text() if text is None else text
    v = parse_lef(text, path)
    rec = {}
    trim = trim_pins(v, truth)
    phantom = sorted({n for n, _L, _r in trim} & set(keep))
    trim = {k: r for k, r in trim.items() if k[0] not in keep}
    if trim:
        text = edit_pins(text, v["macro"], trim)
        rec["pins_trimmed"] = sorted({n for n, _L, _r in trim})
        v = parse_lef(text, path)
    before = compare(v, truth)
    if phantom:                                             # the router has no other access: the extension stays and is reported
        rec["pins_with_extension_without_metal"] = phantom
        before["pins"] = [x for x in before["pins"] if x.split(": ")[0] not in phantom]
    if before["pins"] or before["size"]:                    # another build or another pin order of the core: nothing here may be trusted
        return None, {}
    if before["metal"]:
        add = missing_metal(v, truth)
        text = add_obs(text, v["macro"], add)
        rec["metal_added"] = {L: len(r) for L, r in sorted(add.items())}
        v = parse_lef(text, path)
        before["cuts"] = compare(v, truth)["cuts"]          # a V1 / V2 needs no blockage of its own where the metal is blocked now
    drop, add, pins = open_pins(v, truth) if open_access else ({}, {}, [])
    if drop:
        text = add_obs(drop_obs(text, v["macro"], drop), v["macro"], add)
        rec["access_opened"] = dict(pins=len(pins), obs={L: [len(drop[L]), len(add[L])] for L in sorted(drop)})
        v = parse_lef(text, path)
        before["cuts"] = compare(v, truth)["cuts"]          # an opened halo can expose more cuts
    cuts, lost = keep_access(v, before["cuts"])
    if cuts:
        text = add_obs(text, v["macro"], cuts)
        rec["cuts_added"] = {k: len(r) for k, r in sorted(cuts.items())}
    if lost:
        rec["pins_without_legal_via"] = dict(sorted(lost.items()))
        rec["cuts_left_out"] = {k: len(r) - len(cuts.get(k, ())) for k, r in sorted(before["cuts"].items()) if len(r) > len(cuts.get(k, ()))}
    import view_eol_rule
    if text != old and view_eol_rule.failures(text):        # a pin cut back beside a blockage: the same end-of-line repair kit_preflight col_view_eol asks for
        text, eol = view_eol_rule.fix_text(text)
        if eol["after"]:
            raise ValueError(f"{path}: {eol['after']} pin ends stay beside a blockage end (view_eol_rule)")
        rec["line_ends_closed"] = eol["added"]
    if text == old:
        return None, {k: x for k, x in rec.items() if k.startswith("pins_with")}
    after = compare(parse_lef(text, path), truth)
    after["pins"] = [x for x in after["pins"] if x.split(": ")[0] not in phantom]
    left = {k: len(r) for k, r in after["cuts"].items()}
    if after["pins"] or after["size"] or after["metal"] or left != rec.get("cuts_left_out", {}):
        raise ValueError(f"{path}: the repaired view is not faithful: {report(after)[:3]}")
    return text, rec


def keep_access(view, missing):
    """the missing cuts that can be blocked without taking a signal pin its last landing -> (cuts to add, {pin: longest run in nm next to the real cuts}).
    A pin in the second part has a real core cut so close that no legal via of the default size fits (merged DRC would flag it): the core needs a
    longer pin shape there.  Its cuts stay unblocked, so that the router can still connect the pin, and the pin is listed"""
    v = read_lef(view) if not isinstance(view, dict) else view
    low = {L: list(rs) for L, rs in missing.items() if L in LOW_CUTS}        # below the pins' own layer: they never take a landing from above
    missing = {L: rs for L, rs in missing.items() if L in CUTS}
    have = {L: list(rs) for L, rs in v["obs"].items() if L in CUTS}
    before = access(v, have)
    after = access(v, {L: have.get(L, []) + [tuple(r) for r in missing.get(L, ())] for L in set(have) | set(missing)})
    lost = {n: g["cut"] for n, g in after.items() if g["cut"] < RUN and (n not in before or before[n]["cut"] >= RUN)}
    if not lost:
        return {**low, **{L: list(rs) for L, rs in missing.items()}}, {}
    zone = {}
    for n in lost:
        for L, (a, b, c, d) in v["pins"][n]["shapes"]:
            if L in UP:
                zone.setdefault(UP[L], []).append((a - CUT_SPACE, b - CUT_SPACE, c + CUT_SPACE, d + CUT_SPACE))
    zone = {L: Index(rs) for L, rs in zone.items()}
    keep = {L: [r for r in rs if L not in zone or not zone[L].hits(r)] for L, rs in missing.items()}
    return {**low, **{L: rs for L, rs in keep.items() if rs}}, lost


def report(res):
    """the findings as text lines"""
    o = [f"size: {x}" for x in res["size"]]
    if res["pins"]:
        o.append(f"pins: {len(res['pins'])} pin(s) differ, e.g. {res['pins'][0]}")
    for L, rs in sorted(res["cuts"].items()):
        k = res["open_cuts"].get(L, 0)
        o.append(f"cuts: {len(rs)} of {res['need'][L]} {L} cuts a parent via can come close to have no blockage ({len(rs) - k} at pins or the outline, {k} in open area)")
    if res["metal"]:
        o.append("metal: " + ", ".join(f"{n} {L} shapes" for L, n in sorted(res["metal"].items())) + " neither blocked nor a pin")
    for L, (net, cell) in sorted(res.get("low", {}).items()):
        o.append(f"low metal: {L}: {net} of nets, {cell} inside cells; by edge (2 um) " + ", ".join(f"{k} {n}" for k, n in res["where"][L].items()))
    return o


def add_obs(text, macro, cuts):
    """the cut blockages appended to the OBS section of the first macro (a view without one gets one)"""
    block = "".join(f"    LAYER {L} ;\n" + "".join("      RECT %.3f %.3f %.3f %.3f ;\n" % tuple(x / 1000 for x in r) for r in rs) for L, rs in sorted(cuts.items()) if rs)
    if not block:
        return text
    out, obs, done = [], False, False
    for ln in text.splitlines(keepends=True):
        t = ln.split()
        if not done and t[:1] == ["OBS"]:
            obs = True
        elif not done and obs and t == ["END"]:
            out.append(block)
            done = True
        elif not done and t == ["END", macro]:
            out.append("  OBS\n" + block + "  END\n")
            done = True
        out.append(ln)
    if not done:
        raise ValueError(f"no OBS section and no END {macro}")
    return "".join(out)


def wire_patches(odb, wire):
    """(tech layer, x0, y0, x1, y1) of every RECT patch of a routed wire: dbWirePathItr returns segments and vias only (as in merged_landing_check.py)"""
    D = odb.dbWireDecoder
    dec, pt = D(), None
    dec.begin(wire)
    while True:
        op = dec.next()
        if op == D.END_DECODE:
            return
        if op == D.POINT:
            pt = dec.getPoint()
        elif op == D.POINT_EXT:
            pt = dec.getPoint_ext()[:2]
        elif op == D.RECT and pt is not None:
            j = dec.getJunctionId()
            a, b, c, d = (wire.getData(j + i) for i in range(4))
            yield dec.getLayer(), pt[0] + min(a, c), pt[1] + min(b, d), pt[0] + max(a, c), pt[1] + max(b, d)


def extract(odb, blk):
    """openroad: the database as the comparison needs it (nm, origin at the lower left of the die area)"""
    if blk.getDbUnitsPerMicron() != 1000:
        raise ValueError("expects 1000 database units per micron")
    die = blk.getDieArea()
    X, Y = die.xMin(), die.yMin()
    cuts, metal, pins, unwired = {}, {}, {}, 0          # unwired: signal nets of two or more pins without a detailed wire (0 = routed)

    def put(L, a, b, c, d):
        r = (a - X, b - Y, c - X, d - Y)
        if L in CUTS or L in LOW_CUTS:
            cuts.setdefault(L, set()).add(r)
        elif L in METALS or L in LOW:
            metal.setdefault(L, set()).add(r)

    def via(v, p):
        x, y = (p.x(), p.y()) if hasattr(p, "x") else p
        for b in v.getBoxes():
            L = b.getTechLayer()
            if L is not None:
                put(L.getName(), x + b.xMin(), y + b.yMin(), x + b.xMax(), y + b.yMax())
    it, path, sh = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    for n in blk.getNets():
        for sw in n.getSWires():
            for s in sw.getWires():
                if s.isVia():
                    v = s.getTechVia() or s.getBlockVia()
                    if v is not None:
                        via(v, s.getViaXY())
                else:
                    put(s.getTechLayer().getName(), s.xMin(), s.yMin(), s.xMax(), s.yMax())
        w = n.getWire()
        if w is None:
            unwired += not n.isSpecial() and str(n.getSigType()) not in PG and n.getITermCount() + n.getBTermCount() > 1
            continue
        it.begin(w)
        while it.getNextPath(path):
            while it.getNextShape(sh):
                s = sh.shape
                if s.isVia():
                    v = s.getTechVia() or s.getVia()
                    if v is not None:
                        via(v, s.getViaXY())
                else:
                    put(s.getTechLayer().getName(), s.xMin(), s.yMin(), s.xMax(), s.yMax())
        for L, a, b, c, d in wire_patches(odb, w):
            put(L.getName(), a, b, c, d)
    masters, insts, no, low = [], [], {}, set(LOW) | set(LOW_CUTS)
    for i in blk.getInsts():
        if not i.isPlaced():
            raise ValueError(f"{i.getName()} is not placed: not a finished core")
        m = i.getMaster()
        if m.getName() not in no:
            ox, oy = m.getOrigin() if isinstance(m.getOrigin(), (tuple, list)) else (m.getOrigin().x(), m.getOrigin().y())
            if ox or oy:
                raise ValueError(f"cell {m.getName()} with an origin of its own")
            boxes = list(m.getObstructions()) + [b for t in m.getMTerms() for q in t.getMPins() for b in q.getGeometry()]
            rs = {(b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()) for b in boxes if b.getTechLayer() is not None}
            no[m.getName()] = len(masters)
            masters.append(dict(name=m.getName(), size=[m.getWidth(), m.getHeight()], shapes=sorted(r for r in rs if r[0] in low)))
        if masters[no[m.getName()]]["shapes"]:
            b = i.getBBox()
            insts.append([no[m.getName()], str(i.getOrient()), b.xMin() - X, b.yMin() - Y])
    for t in blk.getBTerms():
        p = pins.setdefault(t.getName(), dict(use=str(t.getSigType()), shapes=[]))
        for bp in t.getBPins():
            for b in bp.getBoxes():
                L = b.getTechLayer()
                if L is not None:
                    p["shapes"].append([L.getName(), b.xMin() - X, b.yMin() - Y, b.xMax() - X, b.yMax() - Y])
    hard = sum(1 for i in blk.getInsts() if i.getMaster().isBlock())
    return dict(schema=SCHEMA, cells=dict(masters=masters, insts=insts), block=blk.getName(), size=[die.dx(), die.dy()], macros_inside=hard, unwired=unwired, pins=pins,
                cuts={k: sorted(v) for k, v in sorted(cuts.items())}, metal={k: sorted(v) for k, v in sorted(metal.items())})


def extract_main():
    import odb
    db = odb.dbDatabase.create()
    r = odb.read_db(db, os.environ["CVD_ODB"])
    db = r if r is not None and hasattr(r, "getChip") else db
    d = extract(odb, db.getChip().getBlock())
    d["odb_sha256"] = os.environ.get("CVD_SHA", "")
    out = Path(os.environ["CVD_OUT"])
    tmp = out.with_name(out.name + ".tmp")
    with gzip.open(tmp, "wt", compresslevel=6) as f:
        json.dump(d, f, separators=(",", ":"))
    os.replace(tmp, out)
    print("CVD", d["block"], "pins", len(d["pins"]), "macros inside", d["macros_inside"], {k: len(v) for k, v in list(d["cuts"].items()) + list(d["metal"].items())}, flush=True)


TABLE = Path(__file__).resolve().with_name("lef_overrides") / "core_cuts.tsv"
WRONG = TABLE.with_name("wrong_views.tsv")
RECEIPT = "core_cuts.json"


def table(path=None):
    """{(LEF name, sha256): row} of the committed table for the present views, and for the proven ones.  Row: name, base_sha256, sha256, db_sha256[, note]"""
    out = {}
    for ln in Path(path or TABLE).read_text().splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        t = ln.split("\t")
        if len(t) < 4 or not all(re.fullmatch(r"[0-9a-f]{64}", x) for x in t[1:4]):
            raise ValueError(f"{path or TABLE}: bad row {ln[:80]!r}")
        row = dict(name=t[0], base_sha256=t[1], sha256=t[2], db_sha256=t[3])
        if len(t) > 4 and t[4].strip():
            row["note"] = t[4].strip()
        if out.get((t[0], t[1]), row) != row:
            raise ValueError(f"{path or TABLE}: two rows for {t[0]} {t[1][:12]}")
        out[(t[0], t[1])] = row
        out.setdefault((t[0], t[2]), row)
    return out


RECORD_ONLY = "RECORD-ONLY"


def strict(rows):
    """the rows that make their LEF NAME a listed core (any other view of that name then stops).  A row whose note starts with RECORD-ONLY only names the
    database of exactly its own view (core_build_match, the receipt, KIT odb.sha): other views of the core go on as before."""
    return {k: r for k, r in rows.items() if not str(r.get("note", "")).startswith(RECORD_ONLY)}


def wrong_views(path=None):
    """{(LEF name, sha256): dict(db_sha256, reason)}: views drawn from another version of the core than the one in use.  No setting accepts them.  Row: name, sha256, db_sha256, reason"""
    out = {}
    for ln in Path(path or WRONG).read_text().splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        t = ln.split("\t")
        if len(t) != 4 or not all(re.fullmatch(r"[0-9a-f]{64}", x) for x in t[1:3]) or not t[3].strip():
            raise ValueError(f"{path or WRONG}: bad row {ln[:80]!r}")
        if (t[0], t[1]) in out:
            raise ValueError(f"{path or WRONG}: two rows for {t[0]} {t[1][:12]}")
        out[(t[0], t[1])] = dict(db_sha256=t[2], reason=t[3].strip())
    return out


WITHDRAWN = TABLE.with_name("withdrawn_views.tsv")


def warn_withdrawn(kit, log=print, path=None):
    """TOOLFIX 12-28: a view that core_cuts.tsv once proved and was later withdrawn still reads as proven there.  One WARNING per kit macros/*.lef whose
    bytes are listed in withdrawn_views.tsv (name, sha256, what to use); it stops nothing.  -> the lines"""
    f = Path(path or WITHDRAWN)
    if not f.is_file():
        return []
    rows = {}
    for ln in f.read_text().splitlines():
        if ln.strip() and not ln.startswith("#"):
            t = ln.split("\t")
            if len(t) != 3 or not re.fullmatch(r"[0-9a-f]{64}", t[1]) or not t[2].strip():
                raise ValueError(f"{f}: bad row {ln[:80]!r}")
            rows[(t[0], t[1])] = t[2].strip()
    out = []
    for lef in sorted((Path(kit) / "macros").glob("*.lef")):
        have = _sha(lef.read_bytes())
        if (lef.name, have) in rows:
            out.append(f"OT_CORE_CUTS WARNING WITHDRAWN VIEW {lef.name} {have[:12]} in {kit}: {rows[(lef.name, have)]}")
            log(out[-1])
    return out


def _sha(b):
    import hashlib
    return hashlib.sha256(b).hexdigest()


ACCEPT = "OT_CORE_VIEW_UNPROVEN"            # "core.lef:0123456789ab,..." = these unproven views, by sha, are accepted for this kit; it stands in the receipt


def _source_sha(path):
    try:
        return _sha(Path(path).read_bytes()) if path else None
    except OSError:
        return None


def named_db(lef):
    """the database that KIT/macros/<master>.odb.sha names for the view (gen_phys.name_core_databases), or None"""
    import view_sources
    f = lef.with_name(view_sources.macro_of(lef) + ".odb.sha")
    if not f.is_file():
        return f, None
    t = f.read_text().split()
    return f, t[0] if t and re.fullmatch(r"[0-9a-f]{64}", t[0]) else None


def stage_kit(kit, rows=None, store=None, log=print, accept=None, wrong=None, sources=None):
    """every kit macros/<name>.lef that is a listed present view becomes the proven view of the same core build (cut blockages added; pins, size and
    netlist view unchanged).  A proven view that the store lacks stops: a kit must not silently keep the view without cuts.
    12-25 (COORD, ot_s81_cfg7_seq_bfp c480e4ed3a22): another view of a listed core stops too, and so does a view whose kit names another database than the
    one it was proven against.  OT_CORE_VIEW_UNPROVEN accepts single views by sha.  The kit then names the proven database in macros/<master>.odb.sha.
    A view of wrong_views.tsv is replaced where core_cuts.tsv has the right one, else it stops; it can't be accepted.
    sources {name: the file the staged view was copied from}: a view the generator itself rewrote (pruned pins, opened or added blockages) has a sha nobody
    can list; it is reported, not stopped (COORD 12-25).  Without a readable source the view counts as untouched.
    -> receipt rows (KIT/core_cuts.json): replaced | proven (was already the proven view) | accepted (unproven, named in OT_CORE_VIEW_UNPROVEN) | rewritten"""
    import lef_override
    rows = table() if rows is None else rows
    store = Path(store or lef_override.store_dir())
    wrong = wrong_views() if wrong is None else wrong
    names = {n for n, _s in strict(rows)} | {n for n, _s in wrong}
    accept = {x.strip() for x in (os.environ.get(ACCEPT, "") if accept is None else accept).split(",") if x.strip()}
    bad = sorted(x for x in accept if not re.fullmatch(r"[^:\s]+\.lef:[0-9a-f]{12,64}", x))
    if bad:
        raise ValueError(f"{ACCEPT}: {bad[0]!r} is not <name>.lef:<at least 12 digits of its sha256>")
    out, stop, todo = [], [], []
    for lef in sorted((Path(kit) / "macros").glob("*.lef")):
        have = _sha(lef.read_bytes())
        if lef.name not in names and (lef.name, have) not in rows:
            continue
        row = rows.get((lef.name, have))
        side, db = named_db(lef)
        w = wrong.get((lef.name, have))
        if w and row and have != row["sha256"]:           # the kit gets the right view, so the database it names may be the wrong view's
            log(f"OT_CORE_CUTS WRONG VIEW {lef.name} {have[:12]} replaced: {w['reason']}")
            db = None if db == w["db_sha256"] else db
        elif w:
            stop.append(f"{lef.name} {have[:12]}: WRONG VIEW, {w['reason']}")
            continue
        if row is None:
            src = _source_sha((sources or {}).get(lef.name))
            if (lef.name, src) in wrong:
                stop.append(f"{lef.name} {have[:12]}: rewritten from the WRONG VIEW {src[:12]}, {wrong[(lef.name, src)]['reason']}")
            elif any(lef.name == x.split(":")[0] and have.startswith(x.split(":")[1]) for x in accept):
                out.append(dict(name=lef.name, status="accepted", sha256=have, db_sha256=db, by=ACCEPT))
                log(f"OT_CORE_CUTS WARNING {lef.name} {have[:12]}: unproven view of this core, accepted by {ACCEPT}")
            elif src and src != have:
                out.append(dict(name=lef.name, status="rewritten", sha256=have, source_sha256=src, source=str(sources[lef.name]), source_listed=(lef.name, src) in rows, db_sha256=db))
                log(f"OT_CORE_CUTS WARNING {lef.name} {have[:12]}: rewritten by the generator from {src[:12]}, never compared with the core's database")
            else:
                stop.append(f"{lef.name} {have[:12]}: a view of this core that was never compared with its database; it may hide its metal and via cuts")
            continue
        if db and db != row["db_sha256"]:
            if (lef.name, have) not in strict(rows):
                log(f"OT_CORE_CUTS WARNING {lef.name} {have[:12]}: the kit names core database {db[:12]}, the record row {row['db_sha256'][:12]}")
                continue
            stop.append(f"{lef.name} {have[:12]}: the kit names core database {db[:12]}, the proven view was compared with {row['db_sha256'][:12]}")
            continue
        if row.get("note"):
            log(f"OT_CORE_CUTS NOTE {lef.name} {row['sha256'][:12]}: {row['note']}")
        if have == row["sha256"]:
            out.append(dict(name=lef.name, status="proven", sha256=have, db_sha256=row["db_sha256"]))
            todo.append((lef, None, side, row))
            continue
        f = store / row["sha256"] / lef.name
        if not f.is_file():
            raise ValueError(f"core view {lef.name}: the proven view {f} is absent on this host or not visible in this sandbox; the view without cut blockages is NOT used "
                             f"instead.  Copy the store {store} to the host, or declare it as an input of the action")
        b = f.read_bytes()
        if _sha(b) != row["sha256"]:
            raise ValueError(f"core view {lef.name}: {f} does not match its sha256 {row['sha256']}")
        out.append(dict(name=lef.name, status="replaced", base_sha256=have, sha256=row["sha256"], db_sha256=row["db_sha256"]))
        todo.append((lef, b, side, row))
    if stop:
        raise ValueError("CORE-VIEW-UNPROVEN " + "; ".join(stop) + ".  Compare it (tools/die_plan/core_view_db.py compare) and add the proven view to the store and to "
                         f"{TABLE.name}; TOOLFIX does both on request.  A single trial kit: {ACCEPT}=<name>.lef:<sha>; never for a WRONG VIEW")
    for lef, b, side, row in todo:                     # only now: a stopped kit keeps its files as they were
        if b is not None:
            tmp = lef.with_name(lef.name + ".cvd.tmp")
            tmp.write_bytes(b)
            os.replace(tmp, lef)
        side.write_text(f"{row['db_sha256']} {row['sha256']}\n")
    warn_withdrawn(kit, log)
    if out:
        (Path(kit) / RECEIPT).write_text(json.dumps(dict(schema="opentallas.core_cuts.v1", rows=out), indent=1) + "\n")
        n = {}
        for r in out:
            n[r["status"]] = n.get(r["status"], 0) + 1
        log("OT_CORE_CUTS " + json.dumps(n, sort_keys=True))
    return out


def tight_pins(view, truth):
    """signal pins that the OBS may cost a landing which the real metal leaves free (a note: the router decides)"""
    drop, _add, pins = open_pins(view, truth)
    return pins if drop else []


def main(argv):
    if argv[:1] == ["stage"] and len(argv) == 2:
        try:
            rows = stage_kit(argv[1])
        except (OSError, ValueError) as e:
            print(f"STOPPED: {e}")
            return 2
        return 1 if any(r["status"] == "accepted" for r in rows) else 0
    if len(argv) not in (3, 4) or argv[0] not in ("compare", "form") or (argv[0] == "form") != (len(argv) == 4):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        truth = read_truth(argv[2])
        res = compare(argv[1], truth)
        if argv[0] == "form":
            text, rec = repair(argv[1], truth, open_access=os.environ.get("CVD_OPEN_ACCESS") == "1")
            print(f"{res['macro']}: " + json.dumps(rec, sort_keys=True))
            text = text if text is not None else Path(argv[1]).read_text()
            tmp = Path(argv[3]).with_name(Path(argv[3]).name + ".tmp")
            tmp.write_text(text)
            os.replace(tmp, argv[3])
            res = compare(argv[3], truth)
        blocked = tight_pins(argv[3] if argv[0] == "form" else argv[1], truth) if not (res["pins"] or res["size"]) else []
    except (OSError, ValueError, KeyError) as e:
        print(f"CANNOT COMPARE: {e}")
        return 2
    for x in report(res):
        print(f"{res['macro']}: {x}")
    if blocked:
        print(f"{res['macro']}: note: {len(blocked)} pin(s) may lose their via landing to blockage without real metal, e.g. {blocked[:3]}: check with the router")
    print(f"{'FAITHFUL' if res['ok'] else 'NOT FAITHFUL'} {res['macro']} database {truth.get('odb_sha256', '')[:12]}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    here = str(Path(__file__).resolve().parent)        # python3 -I leaves the script's folder out: view_eol_rule and lef_override were not found
    if here not in sys.path:
        sys.path.insert(0, here)
    if os.environ.get("CVD_ODB"):
        extract_main()
    else:
        sys.exit(main(sys.argv[1:]))
