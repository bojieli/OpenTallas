# klayout: plan the VIA12 moves. in: W (dir with c.gds, c.lyrdb of the full deck on the core alone). out: W/plan.json. lane DRC-FIX
import pya,re,json,collections
import xml.etree.ElementTree as E
RULES=("M1.S.2","M1.S.4-5","M1.S.6","V1.S.2","V1.S.3","V1.S.4"); LIM={"V1.S.2":23,"V1.S.3":30,"M1.S.2":25,"M1.S.4-5":31,"M1.S.6":20,"V1.S.4":27}
ly=pya.Layout(); ly.read(W+"/c.gds"); u=ly.dbu; top=ly.top_cell(); f=lambda nm:int(round(nm/1000/u))
M1,V1,M2=ly.layer(19,0),ly.layer(21,0),ly.layer(20,0)
import os
BL=set((round(a,4),round(b,4),d) for a,b,d in (json.load(open(W+"/black.json")) if os.path.exists(W+"/black.json") else [])); STRICT=[True]
todo=[]
for i in E.parse(W+"/c.lyrdb").getroot().iter("item"):
    k=i.findtext("category").strip("'").strip() or "M1.S.2"
    if k not in RULES or i.findtext("cell")!=top.name: continue
    n=[float(x) for x in re.findall(r"-?\d+\.\d+|-?\d+",i.find("values/value").text.split(":",1)[1])]
    todo.append((k,pya.Box(*[int(round(v/u)) for v in(min(n[0::2]),min(n[1::2]),max(n[0::2]),max(n[1::2]))])))
VI=[x for x in top.each_inst() if x.cell.name=="VIA_VIA12"]
def bx(x): c=x.bbox().center(); return (c.x,c.y)
grid=collections.defaultdict(list); G=f(500)
for x in VI: c=bx(x); grid[c[0]//G,c[1]//G].append(x)
def vias_near(b):
    e=b.enlarged(f(1),f(1)); return [x for gx in range(e.left//G-1,e.right//G+2) for gy in range(e.bottom//G-1,e.top//G+2) for x in grid.get((gx,gy),[]) if x.bbox().enlarged(f(1),f(1)).touches(b)]
moved={}; added={}   # centre -> (rule,d); layer -> [(box of a moved via shape)]
def shapes(layer,w,skip,cells_only=False):
    r=pya.Region(); it=top.begin_shapes_rec_touching(layer,w)
    while not it.at_end():
        nm=it.cell().name; p=it.shape().polygon
        if p and ("ASAP7" in nm or not cells_only):
            q=p.transformed(it.trans()); c=(q.bbox().center().x,q.bbox().center().y)
            if not (nm=="VIA_VIA12" and (c==skip)):
                if nm=="VIA_VIA12":
                    vc=[(x.bbox().center().x,x.bbox().center().y) for x in vias_near(q.bbox())]
                    if any(v in moved and v!=skip for v in vc): it.next(); continue
                r.insert(q)
        it.next()
    if not cells_only:
        for c,b in added.get(layer,[]):
            if c!=skip and b.touches(w): r.insert(b)
    return r.merged()
def s6(R):   # the M1.S.6 test of the short deck (no side-by-side exemption); regions of the corner-pair boxes
    out=pya.Region(); lim=f(20)**2
    for ep in R.space_check(f(20),True,pya.Region.Euclidian,None,0,1).each():
        d,c,q=min((((p.x-r.x)**2+(p.y-r.y)**2,p,r) for p in (ep.first.p1,ep.first.p2) for r in (ep.second.p1,ep.second.p2)),key=lambda t:t[0])
        if c.x==q.x or c.y==q.y or d>=lim: continue
        def facing(e,v,w):
            ex,ey=e.p2.x-e.p1.x,e.p2.y-e.p1.y; o=e.p2 if (v.x==e.p1.x and v.y==e.p1.y) else e.p1
            return (w.x-v.x)*-ey+(w.y-v.y)*ex>0 and (w.x-v.x)*(v.x-o.x)+(w.y-v.y)*(v.y-o.y)>0
        if facing(ep.first,c,q) and facing(ep.second,q,c): out.insert(pya.Box(min(c.x,q.x),min(c.y,q.y),max(c.x,q.x),max(c.y,q.y)))
    return out
def viol(R):   # the M1 spacing lines of the deck (stack.lydrc 7623526470a8), violation polygons per rule
    E_=R.edges(); L=lambda a,b:E_.with_length(f(a),f(b) if b else 2**31-1,False); S=lambda d:R.space_check(f(d)).polygons(1)
    return {"M1.S.1":S(18).not_interacting(L(0,36)),"M1.S.2":S(25).not_interacting(L(36,0)),"M1.S.3":S(27).not_interacting(L(0,24)).not_interacting(L(36,0)),
            "M1.S.4-5":S(31).not_interacting(L(24,0)),"M1.S.6":s6(R)}
def try_move(x,d):
    c=bx(x); w=x.bbox().enlarged(f(200),f(200)); cut=pya.Box(c[0]+f(d)-f(9),c[1]-f(9),c[0]+f(d)+f(9),c[1]+f(9))
    cells=shapes(M1,w,None,True)
    pad=pya.Box(cut.left,c[1]-f(11),cut.right,c[1]+f(11))
    if (round(c[0]*u,4),round(c[1]*u,4),d) in BL: return "blacklisted"
    if STRICT[0]:
        if not (pya.Region(cut)-cells).is_empty(): return "cut off the cell pin"
    elif (pya.Region(pad)&cells).area()<f(9)*f(18): return "pad off the cell pin"
    old2=pya.Box(c[0]-f(14),c[1]-f(9),c[0]+f(14),c[1]+f(9)); new2=pya.Box(c[0]+f(min(-14,-14+d)),c[1]-f(9),c[0]+f(max(14,14+d)),c[1]+f(9))
    M2r=shapes(M2,new2.enlarged(f(60),f(60)),c); others=M2r-M2r.interacting(pya.Region(old2))
    if d<-0 and not (others&pya.Region(pya.Box(new2.left-f(31),c[1]-f(9),old2.left,c[1]+f(9)))).is_empty(): return "M2 line end"
    if d>0 and not (others&pya.Region(pya.Box(old2.right,c[1]-f(9),new2.right+f(31),c[1]+f(9)))).is_empty(): return "M2 line end"
    R=(shapes(M1,w,c)+pya.Region(pad)).merged(); z=pad.enlarged(f(12),f(12))
    new,own=viol(R),viol(cells); Z=pya.Region(z)
    for k in new:
        a=new[k].interacting(Z); b_=own[k].interacting(Z)
        if not (a-b_).is_empty(): return "%s remains"%k
    other=shapes(V1,w,c)
    if not (other.separation_check(pya.Region(cut),f(LIM["V1.S.4"]),False,pya.Region.Euclidian)).is_empty(): return "V1 closer than 27 nm"
    return None
left=[]
def accept(x,k,d):
    c=bx(x); moved[c]=(k,d)
    for l,b in ((M1,pya.Box(c[0]+f(d-9),c[1]-f(11),c[0]+f(d+9),c[1]+f(11))),(V1,pya.Box(c[0]+f(d-9),c[1]-f(9),c[0]+f(d+9),c[1]+f(9))),(M2,pya.Box(c[0]+f(min(-14,-14+d)),c[1]-f(9),c[0]+f(max(14,14+d)),c[1]+f(9)))):
        added.setdefault(l,[]).append((c,b))
for k,b in todo:
    near=sorted(vias_near(b),key=lambda x:abs(bx(x)[0]-b.center().x)+abs(bx(x)[1]-b.center().y))
    if any(bx(x) in moved for x in near): continue
    why=[]; hit=False
    for st in (True,False):
        STRICT[0]=st
        for x in near:
            for d in (2,-2,3,-3,4,-4,-9,9,-18,18,1,-1,5,-5,6,-6,7,-7,8,-8,10,-10,11,-11,12,-12,13,-13,14,-14,16,-16,22,-22,27,-27,36,-36):
                r=try_move(x,d)
                if r is None: accept(x,k,d); hit=True; break
                why.append("%+d %s"%(d,r))
            if hit: break
        if hit: break
    if not hit: left.append(dict(rule=k,x=b.center().x*u,y=b.center().y*u,vias=len(near),why=why[-44:]))
plan=[dict(rule=k,x=c[0]*u,y=c[1]*u,dx_nm=d) for c,(k,d) in moved.items()]
json.dump(plan,open(W+"/plan.json","w")); json.dump(left,open(W+"/left.json","w"))
print("PLAN places",len(todo),dict(collections.Counter(k for k,_ in todo)),"vias to move",len(plan),"places without a move",len(left),dict(collections.Counter(x["rule"] for x in left)))
