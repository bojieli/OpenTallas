# openroad: apply plan.json to a database: move the VIA12 by rebuilding the net wire with a shifted via definition. in /in/6_final.odb, /w/plan.json. out /w/new.odb + checks. lane DRC-FIX
import odb,json,collections
db=odb.dbDatabase.create(); odb.read_db(db,"/in/6_final.odb"); b=db.getChip().getBlock(); t=db.getTech()
assert b.getDefUnits()==1000
P={(int(round(p["x"]*1000)),int(round(p["y"]*1000))):p["dx_nm"] for p in json.load(open("/w/plan.json"))}
M={x.getName():x for x in t.getLayers()}
D=odb.dbWireDecoder
NAME={getattr(D,n):n for n in ("PATH","JUNCTION","SHORT","VWIRE","POINT","POINT_EXT","VIA","TECH_VIA","RECT","ITERM","BTERM","RULE","END_DECODE") if hasattr(D,n)}
def stream(w):
    d=odb.dbWireDecoder(); d.begin(w); out=[]
    while True:
        o=NAME[d.next()]
        if o=="END_DECODE": return out
        if o in("PATH","SHORT","VWIRE","JUNCTION"):
            out.append((o,d.getLayer().getName(),d.getWireType().getName() if hasattr(d.getWireType(),"getName") else d.getWireType(),d.getJunctionId()))
        elif o=="POINT": x,y=d.getPoint(); out.append((o,x,y,d.getJunctionId()))
        elif o=="POINT_EXT": x,y,e=d.getPoint_ext(); out.append((o,x,y,e,d.getJunctionId()))
        elif o=="TECH_VIA": out.append((o,d.getTechVia().getName(),d.getJunctionId()))
        elif o=="VIA": out.append((o,d.getVia().getName(),d.getJunctionId()))
        elif o=="RECT": i=d.getJunctionId(); out.append((o,i))
        else: out.append((o,))
nv={}
def via(d):
    if d not in nv:
        name="VIA12_X%s%d"%("M" if d<0 else "P",abs(d)); v=b.findVia(name)
        if v is None:
            v=odb.dbVia.create(b,name)
            odb.dbBox.create(v,M["M1"],-9+d,-11,9+d,11); odb.dbBox.create(v,M["V1"],-9+d,-9,9+d,9)
            odb.dbBox.create(v,M["M2"],min(-14,-14+d),-9,max(14,14+d),9)
        nv[d]=v
    return nv[d]
def hits(w):
    last=None
    for x in stream(w):
        if x[0] in("POINT","POINT_EXT"): last=x[1:3]
        elif x[0]=="TECH_VIA" and x[1]=="VIA12" and last in P: yield last
done={}; skipped=[]
for n in b.getNets():
    w=n.getWire()
    if not w or not list(hits(w)): continue
    s0=stream(w)
    bad=sorted({x[0] for x in s0}-{"PATH","POINT","POINT_EXT","TECH_VIA","RECT","VIA"})
    if bad: skipped.append((n.getName(),bad)); continue
    rects=[[w.getData(x[1]+i) for i in range(4)] for x in s0 if x[0]=="RECT"]
    rr=iter(rects); e=odb.dbWireEncoder(); e.begin(w); pt=None; ids=[]
    for x in s0:
        o=x[0]
        if o=="PATH": e.newPath(M[x[1]],x[2])
        elif o=="POINT": pt=x[1:3]; e.addPoint(*pt)
        elif o=="POINT_EXT": pt=x[1:3]; e.addPoint(*x[1:4])
        elif o=="RECT": e.addRect(*next(rr))
        elif o=="VIA": e.addVia(b.findVia(x[1]))
        elif x[1]=="VIA12" and pt in P: e.addVia(via(P[pt])); done[pt]=n.getName()
        else: e.addTechVia(t.findVia(x[1]))
    e.end()
    s1=stream(w)
    assert len(s0)==len(s1),(n.getName(),len(s0),len(s1))
    for p,q in zip(s0,s1):
        if p!=q and not (p[0]=="TECH_VIA" and q[0]=="VIA") and p[0]!="RECT": assert p[:-1]==q[:-1],(n.getName(),p,q)
    assert rects==[[w.getData(x[1]+i) for i in range(4)] for x in s1 if x[0]=="RECT"],n.getName()
odb.write_db(db,"/w/new.odb")
json.dump(sorted(set(done.values())),open("/w/nets.json","w"))
json.dump([[k[0],k[1],v] for k,v in done.items()],open("/w/done.json","w"))
print("APPLY planned",len(P),"moved",len(done),"nets",len(set(done.values())),"nets skipped",len(skipped),skipped[:3])
