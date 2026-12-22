# openroad -python -exit drc_truth_geo.py  (env ODB RPT OUT [HALO nm]): dump every shape on the marker layer within HALO of each check_drc marker
# (DRC-TRUTH 12-08 geo.py, kept logic; used by drc_truth.py)
import odb, re, os, sys, json, collections
ODB=os.environ["ODB"]; RPT=os.environ["RPT"]; OUT=os.environ["OUT"]; HALO=int(os.environ.get("HALO","120"))
db=odb.dbDatabase.create(); odb.read_db(db,ODB); blk=db.getChip().getBlock()
marks=[]
for e in open(RPT).read().split("violation type: ")[1:]:
    b=re.search(r"bbox = \( *([-\d.]+), *([-\d.]+) *\) - \( *([-\d.]+), *([-\d.]+) *\) on Layer (\S+)",e); s=re.search(r"srcs:\s*(.*)",e)
    marks.append(dict(rule=e.split("\n")[0].strip(),srcs=s.group(1).split() if s else [],box=[int(round(float(b.group(i))*1000)) for i in range(1,5)],layer=b.group(5)))

# Capture the routed database's actual spacing response rather than inferring
# PRL mode or the wide row from a kit name. Probe only layers needed here.
def probe_spacing(layer):
    tech = db.getTech()
    table = tech.findLayer(layer)
    widths = [24, 25, 26, 120]
    runs = [20, 43, 44, 106, 1632]
    return dict(layer=layer, dbu=blk.getDbUnitsPerMicron(), widths=widths, runs=runs,
                spacing=[[table.findV55Spacing(w, r) for r in runs] for w in widths])


probes = {}
for m in marks:
    layer = m["layer"]
    if (layer in ("M4", "M5") and m["rule"] in ("Metal Spacing", "Corner Spacing")
            and len(m["srcs"]) == 2 and all(s.startswith("net:") for s in m["srcs"])):
        if layer not in probes:
            try:
                probes[layer] = probe_spacing(layer)
            except (AttributeError, RuntimeError, TypeError) as exc:
                probes[layer] = dict(error=str(exc)[:160])
        m["spacing_probe"] = probes[layer]

def ov(a,b): return a[0]<=b[2] and b[0]<=a[2] and a[1]<=b[3] and b[1]<=a[3]
shapes={}; bylay=collections.defaultdict(list)
for m in marks: bylay[m["layer"]].append([m["box"][0]-HALO,m["box"][1]-HALO,m["box"][2]+HALO,m["box"][3]+HALO])
_WINDOW_BIN_DBU = 8192


def _window_bins(box):
    return tuple(coordinate // _WINDOW_BIN_DBU for coordinate in box)


def _window_cells(bounds):
    x0, y0, x1, y1 = bounds
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            yield x, y


class MarkerWindows:
    """Index the small marker windows, then still test exact closed-box overlap."""

    def __init__(self, windows):
        self.windows = tuple(windows)
        self.by_cell = collections.defaultdict(list)
        for window in self.windows:
            for cell in _window_cells(_window_bins(window)):
                self.by_cell[cell].append(window)

    def contains_overlap(self, box):
        bounds = _window_bins(box)
        x0, y0, x1, y1 = bounds
        if (x1 - x0 + 1) * (y1 - y0 + 1) > len(self.windows):
            # A long strap or macro can span more cells than there are windows.
            return any(ov(box, window) for window in self.windows)
        return any(
            ov(box, window)
            for cell in _window_cells(bounds)
            for window in self.by_cell.get(cell, ())
        )


windows_by_layer = {layer: MarkerWindows(windows) for layer, windows in bylay.items()}
all_windows = MarkerWindows(window for windows in bylay.values() for window in windows)


def want(layer, box):
    windows = windows_by_layer.get(layer)
    return windows is not None and windows.contains_overlap(box)


def add(l,box,kind,owner): shapes.setdefault(l,[]).append((box,kind,owner))
def txr(tr,g):
    p=odb.Point(g.xMin(),g.yMin()); q=odb.Point(g.xMax(),g.yMax()); tr.apply(p); tr.apply(q)
    return [min(p.x(),q.x()),min(p.y(),q.y()),max(p.x(),q.x()),max(p.y(),q.y())]


def add_via(via, xy, net):
    vx, vy = xy
    for box in via.getBoxes():
        layer = box.getTechLayer()
        if layer is None:
            continue
        name = layer.getName()
        bounds = [box.xMin() + vx, box.yMin() + vy, box.xMax() + vx, box.yMax() + vy]
        if want(name, bounds):
            add(name, bounds, "via", net.getName())


for net in blk.getNets():
    w=net.getWire()
    if w:
        it=odb.dbWirePathItr(); path=odb.dbWirePath(); ps=odb.dbWirePathShape(); it.begin(w)
        while it.getNextPath(path):
            while it.getNextShape(ps):
                s=ps.shape
                if s.isVia():
                    add_via(s.getTechVia() or s.getVia(), s.getViaXY(), net)
                else:
                    L=s.getTechLayer().getName(); bx=[s.xMin(),s.yMin(),s.xMax(),s.yMax()]
                    if want(L,bx): add(L,bx,"wire",net.getName())
    for sw in net.getSWires():
        for sb in sw.getWires():
            if sb.isVia():
                # The SBox spans all layers. Its envelope is only a spatial filter,
                # never evidence of metal on a particular layer.
                if all_windows.contains_overlap([sb.xMin(), sb.yMin(), sb.xMax(), sb.yMax()]):
                    add_via(sb.getTechVia() or sb.getBlockVia(), sb.getViaXY(), net)
                continue
            L=sb.getTechLayer().getName(); bx=[sb.xMin(),sb.yMin(),sb.xMax(),sb.yMax()]
            if want(L,bx): add(L,bx,"swire",net.getName())
for bt in blk.getBTerms():
    for bp in bt.getBPins():
        for b in bp.getBoxes():
            L=b.getTechLayer().getName(); bx=[b.xMin(),b.yMin(),b.xMax(),b.yMax()]
            if want(L,bx): add(L,bx,"bterm",bt.getName()+" net="+(bt.getNet().getName() if bt.getNet() else "-"))
for inst in blk.getInsts():
    bb=inst.getBBox(); ib=[bb.xMin(),bb.yMin(),bb.xMax(),bb.yMax()]
    if not all_windows.contains_overlap(ib): continue
    tr=inst.getTransform(); mas=inst.getMaster()
    for mt in mas.getMTerms():
        it=inst.findITerm(mt.getName()); n=it.getNet().getName() if it and it.getNet() else "-"
        for mp in mt.getMPins():
            for g in mp.getGeometry():
                if g.getTechLayer() is None: continue
                bx=txr(tr,g); L=g.getTechLayer().getName()
                if want(L,bx): add(L,bx,"ipin",inst.getName()+"/"+mt.getName()+"("+mas.getName()+") net="+n)
    for g in mas.getObstructions():
        if g.getTechLayer() is None: continue
        bx=txr(tr,g); L=g.getTechLayer().getName()
        if want(L,bx): add(L,bx,"obs","OBS:"+inst.getName()+"("+mas.getName()+")")
# block-level obstructions (OBS_HALO=1 only): no instance, no slot, no fill, no min-spacing, no effective width
if os.environ.get("OBS_HALO")=="1":
    for o in blk.getObstructions():
        if o.getInstance() is not None or o.isSlotObstruction() or o.isFillObstruction() or o.hasMinSpacing() or o.hasEffectiveWidth(): continue
        b=o.getBBox(); l=b.getTechLayer()
        if l is None: continue
        bx=[b.xMin(),b.yMin(),b.xMax(),b.yMax()]
        if want(l.getName(),bx): add(l.getName(),bx,"bobs","BLOCK-OBS")
# wire RECT patches: the Python path iterator does not return them (dbWireDecoder.getRect cannot be called), so read them from a DEF
if os.environ.get("GEO_DEF","1")=="1" and marks:
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
    import drc_truth_def
    dp=os.path.join(os.path.dirname(OUT) or ".","geo_tmp.def")
    odb.write_def(blk,dp)
    with open(dp) as fh:
        for L,bx,nm in drc_truth_def.parse_def_rects(fh,want): add(L,bx,"rect",nm)
    os.remove(dp)
for m in marks:
    w=[m["box"][0]-HALO,m["box"][1]-HALO,m["box"][2]+HALO,m["box"][3]+HALO]
    m["near"]=sorted([dict(box=b,kind=k,owner=o) for b,k,o in shapes.get(m["layer"],[]) if ov(b,w)],key=lambda d:d["box"])
json.dump(marks,open(OUT,"w"),indent=0); print("GEO_DONE",len(marks))
