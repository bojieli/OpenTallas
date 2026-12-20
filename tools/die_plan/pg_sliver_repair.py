#!/usr/bin/env python3
"""PG sliver repair: delete / trim the die PG M5 metal that lies ON another net's macro pin or routed wire (the
VDD|VSS "sliver" shorts of odb_short_scan.py, e.g. 72 x 288 nm).  S81-SLIVER-SHORTS 2026-12-11.

Cause (EXTRACTED, col_h10_r2 cl8b686b3e db a6cada09f021: 171 of its 178 short sites are M5; 148 are this one):
the die PG grid puts a via5_6 (M5 landing pad 120 x 288 nm on the M6 rail) every 2.7 um along every M6 rail, and the
M5 strap that pad was meant to land on is cut away over a macro.  The orphan pads stay.  A macro's own M5 supply comb
sits on a 4.32 um pitch, so the pad grid (2.7 um) and the comb (4.32 um) coincide only every 21.6 um; at that phase
the pad is 144 nm off the comb: it covers a SAME-net comb finger on the next track fully (a harmless tie) and the
OTHER-net finger of that pair by 72 nm (the sliver).  The same PG-over-macro-metal overlap also appears as a short
M5 strap segment (36 nm over a pin, 8 sites) and as a pad over a macro signal pin (24 nm, 14 sites).

Repair, smallest and local to the overlap:
  - a PG special via whose M5 pad overlaps a foreign-net M5 shape  -> the via is destroyed (an orphan pad ties nothing
    else: the M6 rail it hangs on is one continuous wire, only its V5 cut and M5/M6 pads go);
  - a PG special M5 strap segment overlapping a foreign-net M5 shape -> the strap box is replaced by the pieces left
    after cutting the overlapped span (+ margin) out of it (a strap runs over a macro for nothing: the macro own comb
    is its supply).
Never touches signal wires, macro views or any shape that does not overlap foreign metal.  Reports `ties_lost`: a
deleted via that also overlapped a SAME-net macro pin (a real tie): such a via is re-added shifted in x onto that pin when the shifted pad overlaps no foreign M5 (reseat_dx).
Two layers: pure geometry (plan, pieces) is unit-tested without odb; odb glue (collect / apply / run) needs openroad -python:
  openroad -no_init -python -exit pg_sliver_repair.py plan  IN.odb REPORT.json            (read only)
  openroad -no_init -python -exit pg_sliver_repair.py apply IN.odb OUT.odb REPORT.json    (writes OUT, never IN)
"""
import json
import sys

LAYER = "M5"
BIN = 20000                         # dbu grid cell of the foreign-shape index
CUT_MARGIN_DBU_DEFAULT = 100        # extra length cut from a strap beyond the overlapped span (EOL clearance)


def overlap(a, b):
    """strict rectangle overlap (touching edges do not overlap; odb_short_scan counts area overlap)"""
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def _inter(a, b):
    return (max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3]))



def f_by_net_all(bins, rect, net):
    """-> [(foreign net, [rects overlapping the bins of `rect`])] for every foreign net other than `net` (own-net pins never conflict)"""
    out = {}
    for i in range(rect[0] // BIN, rect[2] // BIN + 1):
        for j in range(rect[1] // BIN, rect[3] // BIN + 1):
            for fn, r, _o in bins.get((i, j), ()):
                if fn != net:
                    out.setdefault(fn, set()).add(r)
    return [(k, sorted(v)) for k, v in out.items()]

def plan(pg, foreign, cut_margin=CUT_MARGIN_DBU_DEFAULT, same_net=()):
    """pg: [dict(id, net, kind 'via'|'wire', rect (x0,y0,x1,y1) dbu)] the die PG special M5 metal (via pads and strap boxes)
    foreign: [(net, rect, owner)] every other M5 metal the scan counts: macro pins and routed wires (owner = text for the report)
    same_net: [(net, rect, owner)] macro pins whose net equals a PG net (only to report ties_lost)
    -> dict(delete=[ids], cut={id: [(a, b)]}, items=[... reseat_dx=[dx] on a delete-via that also overlapped a same-net pin: re-add the via shifted dx in x], ties_lost=N, by_owner={owner kind: n}); deterministic, no side effects."""
    bins = {}                                  # grid index of the foreign shapes: plan() must stay near-linear on a 1 GB database
    for net, r, owner in foreign:
        for i in range(r[0] // BIN, r[2] // BIN + 1):
            for j in range(r[1] // BIN, r[3] // BIN + 1):
                bins.setdefault((i, j), []).append((net, r, owner))
    delete, cut, items, ties = [], {}, [], 0
    by_owner = {}
    for s in sorted(pg, key=lambda s: (s["rect"], s["id"])):
        seen, hits = set(), []
        for i in range(s["rect"][0] // BIN, s["rect"][2] // BIN + 1):
            for j in range(s["rect"][1] // BIN, s["rect"][3] // BIN + 1):
                for fn, r, owner in bins.get((i, j), ()):
                    if fn != s["net"] and (fn, r, owner) not in seen and overlap(s["rect"], r):
                        seen.add((fn, r, owner))
                        hits.append((r, owner))
        if not hits:
            continue
        for _r, owner in hits:
            k = owner.split("|")[0]
            by_owner[k] = by_owner.get(k, 0) + 1
        if s["kind"] == "via":
            ties_r = [r for n, r, o in same_net if n == s["net"] and overlap(s["rect"], r)]
            lost = ties_r
            ties += bool(lost)
            delete.append(s["id"])
            reseat = []
            for r in ties_r:                    # keep the tie: the same pad moved in x onto the same-net pin it overlapped
                dx = (r[0] + r[2]) // 2 - (s["rect"][0] + s["rect"][2]) // 2
                pad = (s["rect"][0] + dx, s["rect"][1], s["rect"][2] + dx, s["rect"][3])
                if not any(overlap(pad, fr) for fn, lst in f_by_net_all(bins, pad, s["net"]) for fr in lst):
                    reseat.append(dx)
                    break
            items.append(dict(id=s["id"], action="delete-via", net=s["net"], rect=s["rect"], hits=len(hits), tie_lost=len(lost), reseat_dx=reseat))
        else:
            x0, y0, x1, y1 = s["rect"]
            vertical = (y1 - y0) >= (x1 - x0)
            spans = []
            for r, _o in hits:
                i = _inter(s["rect"], r)
                spans.append((i[1], i[3]) if vertical else (i[0], i[2]))
            spans.sort()
            merged = []
            for a, b in spans:
                a, b = a - cut_margin, b + cut_margin
                if merged and a <= merged[-1][1]:
                    merged[-1] = (merged[-1][0], max(merged[-1][1], b))
                else:
                    merged.append((a, b))
            cut[s["id"]] = merged
            items.append(dict(id=s["id"], action="cut-strap", net=s["net"], rect=s["rect"], hits=len(hits), cuts=merged))
    return dict(delete=delete, cut=cut, items=items, ties_lost=ties, by_owner=by_owner)


def pieces(rect, cuts, vertical):
    """the sub-rectangles of a strap box after removing the (a, b) spans along its length -> [rect]"""
    x0, y0, x1, y1 = rect
    lo, hi = (y0, y1) if vertical else (x0, x1)
    out, cur = [], lo
    for a, b in sorted(cuts):
        if a > cur:
            out.append((cur, min(a, hi)))
        cur = max(cur, b)
        if cur >= hi:
            break
    if cur < hi:
        out.append((cur, hi))
    out = [(a, b) for a, b in out if b > a]
    return [(x0, a, x1, b) if vertical else (a, y0, b, y1) for a, b in out]


# ---------------------------------------------------------------------------------------------------------------
# odb glue (openroad -python only)
# ---------------------------------------------------------------------------------------------------------------
def _via_rects(b, layer):
    """the `layer` boxes of a special-wire via box b, placed"""
    v = b.getTechVia() or b.getBlockVia()
    if v is None:
        return []
    bb = v.getBBox()
    return [(b.xMin() + bx.xMin() - bb.xMin(), b.yMin() + bx.yMin() - bb.yMin(), b.xMin() + bx.xMax() - bb.xMin(), b.yMin() + bx.yMax() - bb.yMin())
            for bx in v.getBoxes() if bx.getTechLayer() is not None and bx.getTechLayer().getName() == layer]


def collect(db, layer=LAYER):
    """-> (pg, foreign, same_net, handles): handles[id] = the dbSBox (live objects, valid until the db is written)"""
    import odb
    block = db.getChip().getBlock()
    pg, handles = [], {}
    for net in block.getNets():
        if net.getSigType() not in ("POWER", "GROUND"):
            continue
        for si, sw in enumerate(net.getSWires()):
            for bi, b in enumerate(sw.getWires()):
                if b.isVia():
                    rs = _via_rects(b, layer)
                    kind = "via"
                else:
                    tl = b.getTechLayer()
                    rs = [(b.xMin(), b.yMin(), b.xMax(), b.yMax())] if tl is not None and tl.getName() == layer else []
                    kind = "wire"
                for k, r in enumerate(rs):
                    i = "%s/%d/%d/%d" % (net.getName(), si, bi, k)
                    pg.append(dict(id=i, net=net.getName(), kind=kind, rect=r))
                    handles[i] = b
    foreign, same = [], []
    pgnets = {n.getName() for n in block.getNets() if n.getSigType() in ("POWER", "GROUND")}
    for inst in block.getInsts():
        m = inst.getMaster()
        if not m.isBlock():
            continue
        w, h, bb, orient = m.getWidth(), m.getHeight(), inst.getBBox(), str(inst.getOrient())
        f = {"R0": lambda x, y: (x, y), "R180": lambda x, y: (w - x, h - y), "MX": lambda x, y: (x, h - y), "MY": lambda x, y: (w - x, y),
             "R90": lambda x, y: (h - y, x), "R270": lambda x, y: (y, w - x), "MXR90": lambda x, y: (y, x), "MYR90": lambda x, y: (h - y, w - x)}[orient]
        for t in m.getMTerms():
            it = inst.findITerm(t.getName())
            n = it.getNet().getName() if it is not None and it.getNet() is not None else "<open>"
            for mp in t.getMPins():
                for g in mp.getGeometry():
                    if g.isVia() or g.getTechLayer() is None or g.getTechLayer().getName() != layer:
                        continue
                    a, c = f(g.xMin(), g.yMin()), f(g.xMax(), g.yMax())
                    r = (bb.xMin() + min(a[0], c[0]), bb.yMin() + min(a[1], c[1]), bb.xMin() + max(a[0], c[0]), bb.yMin() + max(a[1], c[1]))
                    own = "%s|%s|%s" % (m.getName(), inst.getName(), t.getName())
                    foreign.append((n, r, own))
                    if n in pgnets:
                        same.append((n, r, own))
    path, shape, itr = odb.dbWirePath(), odb.dbWirePathShape(), odb.dbWirePathItr()
    for net in block.getNets():
        wr = net.getWire()
        if wr is None or net.getName() in pgnets:
            continue
        itr.begin(wr)
        while itr.getNextPath(path):
            while itr.getNextShape(shape):
                sh = shape.shape
                if sh.isVia() or sh.getTechLayer() is None or sh.getTechLayer().getName() != layer:
                    continue
                foreign.append((net.getName(), (sh.xMin(), sh.yMin(), sh.xMax(), sh.yMax()), "wire|" + net.getName()))
        # dbWirePathItr skips RECT. The four signed offsets start at the decoder index.
        dec = odb.dbWireDecoder()
        dec.begin(wr)
        for _op_index in range(wr.length() + 1):
            op = dec.next()
            if op == dec.END_DECODE:
                break
            if op == dec.RECT:
                j = dec.getJunctionId()
                x, y = dec.getPoint()
                dx0, dy0, dx1, dy1 = (wr.getData(j + i) for i in range(4))
                patch = (x + min(dx0, dx1), y + min(dy0, dy1), x + max(dx0, dx1), y + max(dy0, dy1))
                if dec.getLayer().getName() == layer:
                    foreign.append((net.getName(), patch, "wire|" + net.getName()))
        else:
            raise RuntimeError("wire decoder exceeded opcode count")
    return pg, foreign, same, handles


def apply(db, result, handles, layer=LAYER):
    """destroy the planned vias, replace the planned strap boxes by their pieces (same wire, same shape type)"""
    import odb
    lay = db.getTech().findLayer(layer)
    rect_of = {i["id"]: i["rect"] for i in result["items"]}
    done = dict(deleted=0, cut=0, pieces=0)
    seat = {i["id"]: i["reseat_dx"] for i in result["items"] if i.get("reseat_dx")}
    done["reseated"] = 0
    for i in result["delete"]:
        b = handles[i]
        keep = None
        if i in seat:
            v = b.getTechVia() or b.getBlockVia()
            xy = b.getViaXY()
            px, py = (xy[0], xy[1]) if isinstance(xy, (list, tuple)) else (xy.x(), xy.y())
            keep = (b.getSWire(), v, px + seat[i][0], py, b.getWireShapeType())
        odb.dbSBox.destroy(b)
        done["deleted"] += 1
        if keep:
            odb.dbSBox.create(keep[0], keep[1], keep[2], keep[3], keep[4])
            done["reseated"] += 1
    for i, spans in result["cut"].items():
        b = handles[i]
        sw, r, st = b.getSWire(), rect_of[i], b.getWireShapeType()
        vertical = (r[3] - r[1]) >= (r[2] - r[0])
        odb.dbSBox.destroy(b)
        for p in pieces(tuple(r), [tuple(s) for s in spans], vertical):
            odb.dbSBox.create(sw, lay, p[0], p[1], p[2], p[3], st)
            done["pieces"] += 1
        done["cut"] += 1
    return done


def run(argv):
    import odb
    mode, src = argv[0], argv[1]
    db = odb.dbDatabase.create()
    odb.read_db(db, src)
    pg, foreign, same, handles = collect(db)
    result = plan(pg, foreign, same_net=same)
    summary = dict(pg_m5_shapes=len(pg), foreign_m5_shapes=len(foreign), delete_vias=len(result["delete"]), cut_straps=len(result["cut"]),
                   ties_lost=result["ties_lost"], by_owner=result["by_owner"], src=src)
    if mode == "apply":
        out, rep = argv[2], argv[3]
        summary["applied"] = apply(db, result, handles)
        odb.write_db(db, out)
    else:
        rep = argv[2]
    json.dump(dict(summary=summary, items=result["items"]), open(rep, "w"), indent=1, default=str)
    print("PG_SLIVER_REPAIR", json.dumps(summary, default=str))


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("plan", "apply"):
        print("usage: pg_sliver_repair.py plan IN.odb REPORT.json | apply IN.odb OUT.odb REPORT.json", file=sys.stderr)
        sys.exit(2)
    run(sys.argv[1:])
