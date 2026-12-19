"""read-only: for each marker box list instances, their pin/obs geometry on the layer, and block obstructions near it. env IN, MARKERS(json), LAYER, MARGIN"""
import odb, os, json
def T(inst, g):
    ms = inst.getMaster(); W, H = ms.getWidth(), ms.getHeight(); o = str(inst.getOrient()); bb = inst.getBBox()
    x0, x1, y0, y1 = g.xMin(), g.xMax(), g.yMin(), g.yMax()
    if o in ("MY", "R180"): x0, x1 = W - x1, W - x0
    if o in ("MX", "R180"): y0, y1 = H - y1, H - y0
    return odb.Rect(bb.xMin() + x0, bb.yMin() + y0, bb.xMin() + x1, bb.yMin() + y1)
db = odb.dbDatabase.create(); odb.read_db(db, os.environ["IN"]); blk = db.getChip().getBlock()
mg = int(os.environ.get("MARGIN", "80")); L = os.environ.get("LAYER", "M2")
for m in json.load(open(os.environ["MARKERS"])):
    if m["layer"] != L: continue
    x0, y0, x1, y1 = m["box"]; print("MARKER", m["rule"], m["layer"], m["box"], m["nets"], m.get("why"))
    for inst in blk.getInsts():
        bb = inst.getBBox()
        if bb.xMax() < x0 - mg or bb.xMin() > x1 + mg or bb.yMax() < y0 - mg or bb.yMin() > y1 + mg: continue
        ms = inst.getMaster(); tr = inst.getTransform()
        print("  INST", inst.getName(), ms.getName(), ms.getType(), "bbox", bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax(), "placed", inst.getPlacementStatus())
        for mt in ms.getMTerms():
            for mp in mt.getMPins():
                for g in mp.getGeometry():
                    if g.getTechLayer() and g.getTechLayer().getName() == L:
                        r = T(inst, g)
                        if r.xMax() >= x0 - mg and r.xMin() <= x1 + mg and r.yMax() >= y0 - mg and r.yMin() <= y1 + mg:
                            it = [i for i in inst.getITerms() if i.getMTerm().getName() == mt.getName()]
                            print("    PIN", mt.getName(), "net", it[0].getNet().getName() if it and it[0].getNet() else None, r.xMin(), r.yMin(), r.xMax(), r.yMax())
        for o in ms.getObstructions():
            if o.getTechLayer() and o.getTechLayer().getName() == L:
                r = T(inst, o)
                if r.xMax() >= x0 - mg and r.xMin() <= x1 + mg and r.yMax() >= y0 - mg and r.yMin() <= y1 + mg:
                    print("    OBS", r.xMin(), r.yMin(), r.xMax(), r.yMax())
    for o in blk.getObstructions():
        b = o.getBBox()
        if b.getTechLayer().getName() == L and not (b.xMax() < x0 - mg or b.xMin() > x1 + mg or b.yMax() < y0 - mg or b.yMin() > y1 + mg):
            print("  BLOCKOBS", b.xMin(), b.yMin(), b.xMax(), b.yMax())
