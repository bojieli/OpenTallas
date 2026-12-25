#!/usr/bin/env python3
"""DIE-SPOT-CHECK 12-25 (TOOLFIX, from S81-COL col_h9_r1 pv152ea348): does a finished database still have metal or a cut on a die spot?

The ECO route blocks the die's spots (hold_eco_internal_run.py --die-spots) with temporary obstructions.  The router judges only what it routes: between a wire it holds
fixed and an obstruction it reports nothing, so a shape the database already had on a spot is in no DRC report.  This compares the shapes themselves:
every wire, via, patch, supply wire and block terminal on the spots' layers.

  overlap   the shape shares area with the spot (an edge in common is no overlap)
  near      closer than the layer's minimum spacing (euclidean): the tech file's, and for cut layers, where the database gives 0, CUT_SPACE

A hit says that metal is where the die's list forbids it.  It is not a DRC verdict: a list may forbid a whole wide pin although a cut in line with the pin's edge is legal
(V4.M5.AUX.2, S81-COL's lists).  Such a cut counts as `flush`; it is a hit unless DSC_FLUSH_OK=1 says that this list means that rule.

State, always one of
  RAN              spots compared; clean = no overlap and no near shape
  NOT APPLICABLE   the list exists and holds no spot
  NOT RUN          list or layer missing, a row that can't be read, a database that can't be read: never a pass

    openroad -python -exit die_spot_check.py      env DSC_ODB, DSC_SPOTS (x0 y0 x1 y1 um rows, block frame), DSC_LAYERS ("V4", or "M1 M2 ..."), DSC_OUT (json), DSC_FLUSH_OK (1: see above)
    python3 -I die_spot_check.py verdict OUT.json     exit 0 clean or NOT APPLICABLE, 1 hits, 3 NOT RUN or no result
"""
import collections
import json
import math
import os
import sys

SCHEMA = "opentallas.die_spot_check.v1"
CELL = 2000          # nm bin
# nm; the smallest spacing each cut layer's V*.S rules in stack13.lydrc allow in any case (V1 to V3: 18 on one track, up to 30 otherwise, so a pair in between isn't judged here)
CUT_SPACE = dict(V1=18, V2=18, V3=18, V4=33, V5=33, V6=45, V7=45, V8=57, V9=57, V10=90, V11=200, V12=340)


def read_spots(text):
    """[(x0, y0, x1, y1)] um; empty lines and # comments are left out, any other row must have four numbers with x0 < x1 and y0 < y1"""
    out = []
    for n, ln in enumerate(text.splitlines(), 1):
        t = ln.split("#")[0].split()
        if not t:
            continue
        try:
            r = tuple(float(x) for x in t[:4])
        except ValueError:
            r = ()
        if len(r) != 4 or not (r[0] < r[2] and r[1] < r[3]):
            raise ValueError(f"spot list line {n}: {ln.strip()[:80]!r} is not x0 y0 x1 y1")
        out.append(r)
    return out


ORDER = dict(overlap=0, flush=1, near=2)


class Spots:
    """spots in dbu, looked up by bin.  space {layer: minimum spacing in dbu}"""

    def __init__(self, rects, layers, space, flush_ok=False):
        self.rects, self.space, self.flush_ok = list(rects), dict(space), flush_ok
        missing = [x for x in layers if x not in self.space]
        if missing or not layers:
            raise ValueError(f"no such layer in the database: {missing}" if missing else "no layer named")
        self.reach = max(self.space.values())
        self.index = collections.defaultdict(list)
        for k, r in enumerate(self.rects):
            for b in self._bins((r[0] - self.reach, r[1] - self.reach, r[2] + self.reach, r[3] + self.reach)):
                self.index[b].append(k)
        self.hits, self.shapes = {}, collections.Counter()

    @staticmethod
    def _bins(r):
        for g in range(int(r[0]) // CELL, int(r[2]) // CELL + 1):
            for h in range(int(r[1]) // CELL, int(r[3]) // CELL + 1):
                yield g, h

    def feed(self, layer, rect, net, use):
        if layer not in self.space:
            return
        self.shapes[layer] += 1
        for k in {k for b in self._bins(rect) for k in self.index.get(b, ())}:
            s = self.rects[k]
            dx, dy = max(s[0] - rect[2], rect[0] - s[2]), max(s[1] - rect[3], rect[1] - s[3])
            gap = math.hypot(max(dx, 0), max(dy, 0))
            kind = "overlap" if dx < 0 and dy < 0 else "near" if gap < self.space[layer] else None
            if kind == "overlap" and layer in CUT_SPACE and s[0] <= rect[0] and rect[2] <= s[2] and (rect[0] == s[0]) != (rect[2] == s[2]):
                kind = "flush"          # inside a wider spot, in line with one side of it
            if kind:
                old = self.hits.get((k, layer, net))
                if old is None or (ORDER[kind], gap) < (ORDER[old["kind"]], old["gap"]):
                    self.hits[k, layer, net] = dict(kind=kind, spot=list(s), layer=layer, net=net, use=use, shape=list(rect), gap=round(gap, 1))

    def result(self, **more):
        n = collections.Counter(h["kind"] for h in self.hits.values())
        return dict(schema=SCHEMA, state="RAN", spots=len(self.rects), layers=sorted(self.space), spacing=self.space, shapes=dict(self.shapes), overlap=n["overlap"], flush=n["flush"], flush_ok=self.flush_ok, near=n["near"],
                    by_use=dict(collections.Counter(f"{h['kind']} {h['use']}" for h in self.hits.values())), clean=not n["overlap"] and not n["near"] and (self.flush_ok or not n["flush"]),
                    hits=sorted(self.hits.values(), key=lambda h: (ORDER[h["kind"]], h["gap"], h["spot"])), **more)


def not_run(why):
    return dict(schema=SCHEMA, state="NOT RUN", why=str(why)[:400], clean=False)


def verdict(res):
    """-> (exit code, line)"""
    st = (res or {}).get("state")
    if (res or {}).get("schema") != SCHEMA or st not in ("RAN", "NOT APPLICABLE", "NOT RUN"):
        return 3, "DIE-SPOTS NOT RUN: no result"
    if st == "NOT RUN":
        return 3, "DIE-SPOTS NOT RUN: " + res.get("why", "")
    if st == "NOT APPLICABLE":
        return 0, "DIE-SPOTS NOT APPLICABLE: the list holds no spot"
    if not res["spots"] or not res["shapes"]:
        return 3, f"DIE-SPOTS NOT RUN: {res['spots']} spots against {sum(res['shapes'].values())} shapes is no comparison"
    line = f"DIE-SPOTS RAN {res['spots']} spots on {' '.join(res['layers'])}: {res['overlap']} shape(s) on a spot, {res['flush']} in line with its edge{' (allowed)' if res['flush_ok'] else ''}, {res['near']} closer than the minimum spacing"
    return (0 if res["overlap"] == res["near"] == 0 and (res["flush_ok"] or not res["flush"]) and res["clean"] is True else 1), line


def database_shapes(odb, blk, wanted):
    """(layer name, rect, net, use) of every shape of every net on the wanted layers"""
    from merged_landing_check import terminal_shapes, wire_patches
    names, cache = {}, {}

    def lname(layer):
        k = layer.getId()
        if k not in names:
            names[k] = layer.getName()
        return names[k]

    def boxes(via, block_via):
        if via is None:
            return ()
        key = block_via, via.getId()
        if key not in cache:
            cache[key] = [(lname(b.getTechLayer()), b.xMin(), b.yMin(), b.xMax(), b.yMax()) for b in via.getBoxes() if b.getTechLayer() is not None and lname(b.getTechLayer()) in wanted]
        return cache[key]
    itr, path, ps = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    for n in blk.getNets():
        net, use = n.getName(), str(n.getSigType())
        for sw in n.getSWires():
            for s in sw.getWires():
                if s.isVia():
                    t = s.getTechVia()
                    (x, y) = s.getViaXY()
                    for la, a, b, c, d in boxes(t or s.getBlockVia(), t is None):
                        yield la, (x + a, y + b, x + c, y + d), net, use
                elif lname(s.getTechLayer()) in wanted:
                    yield lname(s.getTechLayer()), (s.xMin(), s.yMin(), s.xMax(), s.yMax()), net, use
        for layer, r in terminal_shapes(n):
            if layer is not None and lname(layer) in wanted:
                yield lname(layer), r, net, use
        w = n.getWire()
        if w is None:
            continue
        itr.begin(w)
        while itr.getNextPath(path):
            while itr.getNextShape(ps):
                s = ps.shape
                if s.isVia():
                    t = s.getTechVia()
                    (x, y) = s.getViaXY()
                    for la, a, b, c, d in boxes(t or s.getVia(), t is None):
                        yield la, (x + a, y + b, x + c, y + d), net, use
                elif lname(s.getTechLayer()) in wanted:
                    yield lname(s.getTechLayer()), (s.xMin(), s.yMin(), s.xMax(), s.yMax()), net, use
        for layer, a, b, c, d in wire_patches(odb, w):
            if lname(layer) in wanted:
                yield lname(layer), (a, b, c, d), net, use


def spacing(stated, layer, dbu):
    """minimum spacing in dbu; a layer without one can't be judged for `near`"""
    got = stated or CUT_SPACE.get(layer, 0) * dbu // 1000
    if got <= 0:
        raise ValueError(f"no minimum spacing known for {layer}")
    return got


def run(odb, blk, spots_um, layers, flush_ok=False):
    dbu = blk.getDbUnitsPerMicron()
    tech = blk.getDb().getTech() if hasattr(blk, "getDb") else blk.getTech()
    space = {x: spacing(tech.findLayer(x).getSpacing(), x, dbu) for x in layers if tech.findLayer(x) is not None}
    sp = Spots([tuple(round(v * dbu) for v in r) for r in spots_um], layers, space, flush_ok)
    for la, r, net, use in database_shapes(odb, blk, set(space)):
        sp.feed(la, r, net, use)
    return sp.result(dbu=dbu, block=blk.getName())


def main():
    out, res = os.environ["DSC_OUT"], None
    try:
        with open(os.environ["DSC_SPOTS"]) as fh:
            spots = read_spots(fh.read())
        layers = os.environ.get("DSC_LAYERS", "").split()
        if not layers:
            raise ValueError("DSC_LAYERS names no layer")
        if not spots:
            res = dict(schema=SCHEMA, state="NOT APPLICABLE", spots=0, layers=layers, clean=True)
        else:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import odb
            db = odb.dbDatabase.create()
            got = odb.read_db(db, os.environ["DSC_ODB"])
            db = got if got is not None and hasattr(got, "getChip") else db
            res = run(odb, db.getChip().getBlock(), spots, layers, os.environ.get("DSC_FLUSH_OK") == "1")
    except Exception as e:  # noqa: BLE001 - whatever went wrong, the state says it
        res = not_run(f"{type(e).__name__}: {e}")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
    print(verdict(res)[1])


if __name__ == "__main__":
    if os.environ.get("DSC_OUT"):
        main()
    elif len(sys.argv) == 3 and sys.argv[1] == "verdict":
        try:
            with open(sys.argv[2]) as f:
                got = json.load(f)
        except (OSError, ValueError):
            got = None
        rc, text = verdict(got if isinstance(got, dict) else None)
        print(text)
        sys.exit(rc)
    else:
        sys.exit(__doc__)
