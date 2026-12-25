# openroad -python -exit rect_only_patch.py   env ODB RPT OUT [LAYER=M7] [SPACE_NM=80] [RESULT=/w/result.json]
# RECT-ONLY PATCH (STACK-TOOLS 12-09, QC die route: 645 "Rect Only" markers on M7 at landing / START nets).  A signal-wire stub that only partly
# overlaps a wider pin (an 80 nm bterm pin with a 32 nm wire leaving its top edge) makes the net's M7 union a non-rectangle: check_drc marks the three small
# rectangles at the corner.  For each marked net the component of the net's M7 metal around the markers is completed to its bounding rectangle with one
# special-wire box (STRIPE, same net) when no OTHER net's M7 metal lies within SPACE_NM (80 nm covers the diagonal corner spacing) of the added area; otherwise the cluster is left and reported.
import json, os, re, collections
import odb
ODB, RPT, OUT = os.environ["ODB"], os.environ["RPT"], os.environ["OUT"]
LAYER, SPACE = os.environ.get("LAYER", "M7"), int(os.environ.get("SPACE_NM", "80"))
db = odb.dbDatabase.create(); odb.read_db(db, ODB); blk = db.getChip().getBlock(); tech = db.getTech(); lay = tech.findLayer(LAYER)
u = blk.getDefUnits() // 1000 or 1                                   # dbu per nm (1 for 1000 dbu/um)
marks = []
for e in open(RPT).read().split("violation type: ")[1:]:
    if e.split("\n")[0].strip() != "Rect Only":
        continue
    b = re.search(r"bbox = \( *([-\d.]+), *([-\d.]+) *\) - \( *([-\d.]+), *([-\d.]+) *\) on Layer (\S+)", e); s = re.search(r"srcs:\s*(.*)", e)
    if b and b.group(5) == LAYER and s:
        marks.append(([int(round(float(b.group(i)) * 1000)) * u for i in range(1, 5)], [x[4:] for x in s.group(1).split() if x.startswith("net:")]))
nets = {n for _, ns in marks for n in ns}
shapes = collections.defaultdict(list)                              # net name -> [rect] on LAYER
path, ps, itr = odb.dbWirePath(), odb.dbWirePathShape(), odb.dbWirePathItr(); vc = {}
def via_boxes(v):
    r = vc.get(v.getName())
    if r is None:
        bs = [q for q in v.getBoxes() if q.getTechLayer()]
        ox, oy = min(q.xMin() for q in bs), min(q.yMin() for q in bs)
        r = vc[v.getName()] = [(q.getTechLayer().getName(), q.xMin() - ox, q.yMin() - oy, q.xMax() - ox, q.yMax() - oy) for q in bs]
    return r
for net in blk.getNets():
    n = net.getName()
    w = net.getWire()
    if w:
        itr.begin(w)
        while itr.getNextPath(path):
            while itr.getNextShape(ps):
                s = ps.shape
                if s.isVia():
                    for L, a, c, d, e in via_boxes(s.getTechVia() or s.getVia()):
                        if L == LAYER:
                            shapes[n].append([s.xMin() + a, s.yMin() + c, s.xMin() + d, s.yMin() + e])
                elif s.getTechLayer() and s.getTechLayer().getName() == LAYER:
                    shapes[n].append([s.xMin(), s.yMin(), s.xMax(), s.yMax()])
        # dbWirePathItr skips RECT. The four signed offsets start at the decoder index.
        dec = odb.dbWireDecoder()
        dec.begin(w)
        for _op_index in range(w.length() + 1):
            op = dec.next()
            if op == dec.END_DECODE:
                break
            if op == dec.RECT:
                j = dec.getJunctionId()
                x, y = dec.getPoint()
                dx0, dy0, dx1, dy1 = (w.getData(j + i) for i in range(4))
                patch = (x + min(dx0, dx1), y + min(dy0, dy1), x + max(dx0, dx1), y + max(dy0, dy1))
                if dec.getLayer().getName() == LAYER:
                    shapes[n].append(list(patch))
        else:
            raise RuntimeError("wire decoder exceeded opcode count")
    for sw in net.getSWires():
        for sb in sw.getWires():
            if not sb.isVia() and sb.getTechLayer() and sb.getTechLayer().getName() == LAYER:
                shapes[n].append([sb.xMin(), sb.yMin(), sb.xMax(), sb.yMax()])
    for bt in net.getBTerms():
        for bp in bt.getBPins():
            for b in bp.getBoxes():
                if b.getTechLayer() and b.getTechLayer().getName() == LAYER:
                    shapes[n].append([b.xMin(), b.yMin(), b.xMax(), b.yMax()])
def txr(tr, g):
    p = odb.Point(g.xMin(), g.yMin()); q = odb.Point(g.xMax(), g.yMax()); tr.apply(p); tr.apply(q)
    return [min(p.x(), q.x()), min(p.y(), q.y()), max(p.x(), q.x()), max(p.y(), q.y())]
for inst in blk.getInsts():                                        # block obstructions and instance pins are foreign metal too (a widened shape came 8 nm from one)
    ma = inst.getMaster()
    tr = inst.getTransform()
    for g in ma.getObstructions():
        if g.getTechLayer() and g.getTechLayer().getName() == LAYER:
            shapes["OBS:" + inst.getName()].append(txr(tr, g))
    for mt in ma.getMTerms():
        n2 = inst.findITerm(mt.getName()); nn = n2.getNet().getName() if n2 and n2.getNet() else "OBS:" + inst.getName()
        for mp in mt.getMPins():
            for g in mp.getGeometry():
                if g.getTechLayer() and g.getTechLayer().getName() == LAYER:
                    shapes[nn if nn != "OBS:" + inst.getName() else nn].append(txr(tr, g))
for ob in blk.getObstructions():                                   # block-level routing obstructions
    bx = ob.getBBox()
    if bx.getTechLayer() and bx.getTechLayer().getName() == LAYER:
        shapes["BLKOBS"].append([bx.xMin(), bx.yMin(), bx.xMax(), bx.yMax()])
B = 4000; grid = collections.defaultdict(list)
for n, rs in shapes.items():
    for r in rs:
        for i in range(r[0] // B, r[2] // B + 1):
            for j in range(r[1] // B, r[3] // B + 1):
                grid[(i, j)].append((n, r))
def touch(a, b): return a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]
def foreign(box, own, gap):
    q = [box[0] - gap, box[1] - gap, box[2] + gap, box[3] + gap]
    for i in range(q[0] // B, q[2] // B + 1):
        for j in range(q[1] // B, q[3] // B + 1):
            for n, r in grid.get((i, j), ()):
                if n != own and touch(q, r):
                    if os.environ.get("EUCLID") == "1":              # true distance (corner to corner), not the box distance
                        dx = max(r[0] - box[2], box[0] - r[2], 0); dy = max(r[1] - box[3], box[1] - r[3], 0)
                        if (dx * dx + dy * dy) ** 0.5 >= gap:
                            continue
                    return n, r
    return None
def added_cells(rs, bb):                                           # parts of the bounding rect not covered by the net's own metal (the only new metal a fill adds)
    xs = sorted({v for r in rs for v in (r[0], r[2])} | {bb[0], bb[2]}); ys = sorted({v for r in rs for v in (r[1], r[3])} | {bb[1], bb[3]}); out = []
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            if not any(r[0] <= cx <= r[2] and r[1] <= cy <= r[3] for r in rs):
                out.append([xs[i], ys[j], xs[i + 1], ys[j + 1]])
    return out
def union_area(rs):
    xs = sorted({v for r in rs for v in (r[0], r[2])}); ys = sorted({v for r in rs for v in (r[1], r[3])}); a = 0
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            if any(r[0] <= cx <= r[2] and r[1] <= cy <= r[3] for r in rs):
                a += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j])
    return a
patched, left, seen = [], [], set()
for box, ns in marks:
    for n in ns:
        comp = [r for r in shapes.get(n, []) if touch(r, [box[0] - 1, box[1] - 1, box[2] + 1, box[3] + 1])]
        if not comp:
            left.append(dict(net=n, box=box, why="no metal of the net under the marker")); continue
        todo, got = list(comp), []
        while todo:                                                    # connected component of the net's M7 metal
            r = todo.pop()
            if r in got: continue
            got.append(r)
            todo += [x for x in shapes[n] if x not in got and touch(r, x)]
        bb = [min(r[0] for r in got), min(r[1] for r in got), max(r[2] for r in got), max(r[3] for r in got)]
        key = (n, tuple(bb))
        if key in seen: continue
        seen.add(key)
        if union_area(got) == (bb[2] - bb[0]) * (bb[3] - bb[1]):
            left.append(dict(net=n, box=bb, why="component already a rectangle")); continue
        hit = next((h for h in (foreign(c, n, SPACE * u) for c in added_cells(got, bb)) if h), None)   # only the ADDED area must keep its distance
        if hit:
            left.append(dict(net=n, box=bb, why="foreign metal within %d nm: %s %s" % (SPACE, hit[0], hit[1]))); continue
        net = blk.findNet(n)
        if os.environ.get("MODE", "wire") == "swire":
            sw = odb.dbSWire.create(net, "ROUTED")
            odb.dbSBox.create(sw, lay, bb[0], bb[1], bb[2], bb[3], "STRIPE")
        else:                                                       # a RECT patch in the net's own routed wire (what the router writes for a pad patch)
            w = net.getWire() or odb.dbWire.create(net)
            e = odb.dbWireEncoder()
            e.append(w)
            cx, cy = (bb[0] + bb[2]) // 2, (bb[1] + bb[3]) // 2
            e.newPath(lay, "ROUTED")
            e.addPoint(cx, cy)
            e.addRect(bb[0] - cx, bb[1] - cy, bb[2] - cx, bb[3] - cy)
            e.end()
        patched.append(dict(net=n, rect=bb, parts=len(got)))
odb.write_db(db, os.environ.get("PATCHED", OUT))
json.dump(dict(markers=len(marks), nets=len(nets), patched=patched, left=left), open(OUT, "w"))
print("ROPATCH markers", len(marks), "nets", len(nets), "patched", len(patched), "left", len(left), flush=True)
