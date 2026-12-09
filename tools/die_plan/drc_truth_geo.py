# openroad -python -exit drc_truth_geo.py  (env ODB RPT OUT [HALO nm]): dump every shape on the marker layer within HALO of each check_drc marker
# (DRC-TRUTH 12-08 geo.py, kept logic; used by drc_truth.py)
import odb, re, os, sys, json, collections
ODB=os.environ["ODB"]; RPT=os.environ["RPT"]; OUT=os.environ["OUT"]; HALO=int(os.environ.get("HALO","120"))
db=odb.dbDatabase.create(); odb.read_db(db,ODB); blk=db.getChip().getBlock()
marks=[]
for e in open(RPT).read().split("violation type: ")[1:]:
    b=re.search(r"bbox = \( *([-\d.]+), *([-\d.]+) *\) - \( *([-\d.]+), *([-\d.]+) *\) on Layer (\S+)",e); s=re.search(r"srcs:\s*(.*)",e)
    marks.append(dict(rule=e.split("\n")[0].strip(),srcs=s.group(1).split() if s else [],box=[int(round(float(b.group(i))*1000)) for i in range(1,5)],layer=b.group(5)))
def ov(a,b): return a[0]<=b[2] and b[0]<=a[2] and a[1]<=b[3] and b[1]<=a[3]
shapes={}; bylay=collections.defaultdict(list)
for m in marks: bylay[m["layer"]].append([m["box"][0]-HALO,m["box"][1]-HALO,m["box"][2]+HALO,m["box"][3]+HALO])
allw=[w for ws in bylay.values() for w in ws]
def want(l,box): return any(ov(box,w) for w in bylay.get(l,()))
def add(l,box,kind,owner): shapes.setdefault(l,[]).append((box,kind,owner))
def txr(tr,g):
    p=odb.Point(g.xMin(),g.yMin()); q=odb.Point(g.xMax(),g.yMax()); tr.apply(p); tr.apply(q)
    return [min(p.x(),q.x()),min(p.y(),q.y()),max(p.x(),q.x()),max(p.y(),q.y())]
for net in blk.getNets():
    w=net.getWire()
    if w:
        it=odb.dbWirePathItr(); path=odb.dbWirePath(); ps=odb.dbWirePathShape(); it.begin(w)
        while it.getNextPath(path):
            while it.getNextShape(ps):
                s=ps.shape
                if s.isVia():
                    v=s.getTechVia() or s.getVia(); xy=s.getViaXY(); vx,vy=xy[0],xy[1]
                    for vb in v.getBoxes():
                        L=vb.getTechLayer()
                        if L is None: continue
                        bx=[vb.xMin()+vx,vb.yMin()+vy,vb.xMax()+vx,vb.yMax()+vy]
                        if want(L.getName(),bx): add(L.getName(),bx,"via",net.getName())
                else:
                    L=s.getTechLayer().getName(); bx=[s.xMin(),s.yMin(),s.xMax(),s.yMax()]
                    if want(L,bx): add(L,bx,"wire",net.getName())
    for sw in net.getSWires():
        for sb in sw.getWires():
            if sb.isVia(): continue
            L=sb.getTechLayer().getName(); bx=[sb.xMin(),sb.yMin(),sb.xMax(),sb.yMax()]
            if want(L,bx): add(L,bx,"swire",net.getName())
for bt in blk.getBTerms():
    for bp in bt.getBPins():
        for b in bp.getBoxes():
            L=b.getTechLayer().getName(); bx=[b.xMin(),b.yMin(),b.xMax(),b.yMax()]
            if want(L,bx): add(L,bx,"bterm",bt.getName()+" net="+(bt.getNet().getName() if bt.getNet() else "-"))
for inst in blk.getInsts():
    bb=inst.getBBox(); ib=[bb.xMin(),bb.yMin(),bb.xMax(),bb.yMax()]
    if not any(ov(ib,w) for w in allw): continue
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
