import odb,math
db=odb.dbDatabase.create(); odb.read_db(db,'/in.odb'); b=db.getChip().getBlock(); u=float(b.getDefUnits())
B=[]
for t in b.getBTerms():
    if t.getSigType() in ('POWER','GROUND'): continue
    n=t.getName().replace('\\','')
    for p in t.getBPins():
        for x in p.getBoxes(): B.append((x.getTechLayer().getName(),x.xMin()/u,x.yMin()/u,x.xMax()/u,x.yMax()/u,n))
moved={'strap_u_t_0_1_tile_id[%d]'%i for i in range(16)}
def scan(B,lim=0.200):
    L={}
    for r in B: L.setdefault(r[0],[]).append(r)
    out={}
    for l,R in L.items():
        R.sort(key=lambda r:r[1]); mg=(9e9,'','');mm=(9e9,'','');n72=0;n40=0;m72=0
        for i,a in enumerate(R):
            for c in R[i+1:]:
                if c[1]-a[3]>lim: break
                if a[5]==c[5]: continue
                g=math.hypot(max(0,c[1]-a[3],a[1]-c[3]),max(0,c[2]-a[4],a[2]-c[4])); g=round(g,4)
                if g<mg[0]: mg=(g,a[5],c[5])
                if a[5] in moved or c[5] in moved:
                    if g<mm[0]: mm=(g,a[5],c[5])
                    if g<0.072: m72+=1
                if g<0.072: n72+=1
                if g<0.040: n40+=1
        w=min(min(r[3]-r[1],r[4]-r[2]) for r in R); W=[min(r[3]-r[1],r[4]-r[2]) for r in R if r[5] in moved]
        out[l]=dict(boxes=len(R),min_gap=mg,pairs_lt72=n72,pairs_lt40=n40,min_width=round(w,4),moved_boxes=len(W),moved_min_width=round(min(W),4) if W else None,moved_min_gap=mm,moved_pairs_lt72=m72)
    return out
for l,v in sorted(scan(B).items()): print('LAYER',l,v)
m=[r for r in B if r[5]=='strap_u_t_0_1_tile_id[0]'][0]
fake=(m[0],m[3]+0.030,m[2],m[3]+0.060,m[4],'CONTROL')
print('CONTROL',m[0],scan(B+[fake])[m[0]]['moved_pairs_lt72'])
