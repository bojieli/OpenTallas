# openroad -python drc_abort_probe.py ; env ODB NET BOX="x0 y0 x1 y1"(dbu) OUT
# Reads the GRT-stage DB of a detailed-route abort and records what is at the named net / routeBox (read-only).
import odb, os, json
db = odb.dbDatabase.create(); odb.read_db(db, os.environ['ODB']); blk = db.getChip().getBlock()
um = blk.getDbUnitsPerMicron()
box = [int(v) for v in os.environ['BOX'].split()]
def U(r): return [round(r.xMin()/um, 3), round(r.yMin()/um, 3), round(r.xMax()/um, 3), round(r.yMax()/um, 3)]
def hit(r, b): return not (r.xMax() < b[0] or r.xMin() > b[2] or r.yMax() < b[1] or r.yMin() > b[3])
name = os.environ['NET']
net = blk.findNet(name) or blk.findNet(name.replace('[', '\\[').replace(']', '\\]'))
res = {"net": name, "found": bool(net), "routebox_um": [v/um for v in box], "terms": [], "guides": [], "macros_in_box": [],
       "macros_under_guides": {}, "blockages_in_box": [], "obstructions_in_box": 0, "insts_in_box": 0}
macros = [i for i in blk.getInsts() if i.getMaster().isBlock()]
for i in macros:
    q = i.getBBox()
    if hit(q, box): res["macros_in_box"].append([i.getName(), i.getMaster().getName(), U(q)])
for i in blk.getInsts():
    if not i.getMaster().isBlock() and hit(i.getBBox(), box): res["insts_in_box"] += 1
for b in blk.getBlockages():
    if hit(b.getBBox(), box): res["blockages_in_box"].append(U(b.getBBox()))
res["obstructions_in_box"] = sum(1 for o in blk.getObstructions() if hit(o.getBBox(), box))
if net:
    pts = []
    for t in net.getITerms():
        i = t.getInst(); r = t.getBBox(); layers = sorted({g.getTechLayer().getName() for mp in t.getMTerm().getMPins() for g in mp.getGeometry() if g.getTechLayer()})
        try: naps = sum(len(v) for v in t.getAccessPoints().values()) if hasattr(t.getAccessPoints(), 'values') else len(t.getAccessPoints())
        except Exception as e: naps = -1
        pts.append(((r.xMin()+r.xMax())//2, (r.yMin()+r.yMax())//2, t.getIoType()))
        res["terms"].append({"pin": i.getName() + "/" + t.getMTerm().getName(), "master": i.getMaster().getName(), "io": t.getIoType(),
            "bbox_um": U(r), "layers": layers, "pref_access_points": len(t.getPrefAccessPoints()), "dont_touch": i.isDoNotTouch(), "in_routebox": hit(r, box)})
    for b in net.getBTerms():
        r = b.getBBox(); pts.append(((r.xMin()+r.xMax())//2, (r.yMin()+r.yMax())//2, b.getIoType()))
        res["terms"].append({"pin": b.getName(), "master": "BTERM", "io": b.getIoType(), "bbox_um": U(r), "in_routebox": hit(r, box)})
    if pts:
        res["span_um"] = round((max(p[0] for p in pts)-min(p[0] for p in pts)+max(p[1] for p in pts)-min(p[1] for p in pts))/um, 1)
    res["dont_touch_net"] = net.isDoNotTouch()
    r = net.getNonDefaultRule(); res["ndr"] = r.getName() if r else None
    for g in net.getGuides():
        q = g.getBox()
        res["guides"].append([g.getLayer().getName(), U(q), hit(q, box)])
        for m in macros:
            mb = m.getBBox()
            if hit(q, [mb.xMin(), mb.yMin(), mb.xMax(), mb.yMax()]):
                e = res["macros_under_guides"].setdefault(m.getName(), {"master": m.getMaster().getName(), "bbox_um": U(mb), "layers": []})
                if g.getLayer().getName() not in e["layers"]: e["layers"].append(g.getLayer().getName())
# master obstruction layers of the macros under the net
for n, e in res["macros_under_guides"].items():
    m = blk.findInst(n).getMaster()
    e["obs_layers"] = sorted({g.getTechLayer().getName() for g in m.getObstructions() if g.getTechLayer()})
res["tracks_M"] = {}
for tg in blk.getTrackGrids():
    l = tg.getTechLayer().getName()
    res["tracks_M"][l] = [tg.getNumGridPatternsX(), tg.getNumGridPatternsY()]
# OBS coverage of every guide segment that crosses a macro (share of the segment covered by master OBS on its own layer)
tech = db.getTech()
res["routing_layers"] = [l.getName() for l in tech.getLayers() if l.getType() == "ROUTING"]
def xf(i, r):  # master-local -> block, macro orientations R0/MX/MY/R180 (master origin 0 0)
    o = i.getOrient(); mm = i.getMaster(); W, H = mm.getWidth(), mm.getHeight(); b = i.getBBox()
    x0, x1, y0, y1 = r.xMin(), r.xMax(), r.yMin(), r.yMax()
    if o in ("MY", "R180"): x0, x1 = W - x1, W - x0
    if o in ("MX", "R180"): y0, y1 = H - y1, H - y0
    return odb.Rect(b.xMin()+x0, b.yMin()+y0, b.xMin()+x1, b.yMin()+y1)
res["guide_obs_cover"] = []
if net:
    for g in net.getGuides():
        q = g.getBox(); lay = g.getLayer().getName(); area = max(1, (q.xMax()-q.xMin())*(q.yMax()-q.yMin()))
        for n in res["macros_under_guides"]:
            i = blk.findInst(n); cov = 0
            for o in i.getMaster().getObstructions():
                if o.getTechLayer() is None or o.getTechLayer().getName() != lay: continue
                r = xf(i, odb.Rect(o.xMin(), o.yMin(), o.xMax(), o.yMax()))
                dx = min(r.xMax(), q.xMax()) - max(r.xMin(), q.xMin()); dy = min(r.yMax(), q.yMax()) - max(r.yMin(), q.yMin())
                if dx > 0 and dy > 0: cov += dx*dy
            if cov: res["guide_obs_cover"].append([lay, U(q), n, round(min(1.0, cov/area), 3)])
res["block_obstruction_layers_in_box"] = sorted({o.getBBox().getTechLayer().getName() for o in blk.getObstructions() if hit(o.getBBox(), box) and o.getBBox().getTechLayer()})
json.dump(res, open(os.environ['OUT'], 'w'), indent=1)
print("PROBE", json.dumps({k: res[k] for k in ("found", "span_um", "insts_in_box", "macros_in_box", "blockages_in_box", "obstructions_in_box") if k in res}))
