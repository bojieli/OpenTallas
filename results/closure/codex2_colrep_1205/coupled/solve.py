import collections,json,itertools,time
from pathlib import Path
import pya

def xy(b):return(b.left,b.bottom,b.right,b.top)
def box(b):return pya.Box(*b)
def dist(u,v):
    return max(u[0]-v[2],v[0]-u[2],u[1]-v[3],v[1]-u[3],0)
def size(u,n):
    a,b,c,d=u
    return a-n,b-n,c+n,d+n
def same_layer(left,right):
    return left["layer"]==right["layer"] and dist(left["bbox_dbu"],right["bbox_dbu"])<=1300
def groups(rows):
    clusters=[]
    for r in rows:
        matching=[i for i,c in enumerate(clusters) if any(same_layer(s,r) for s in c)]
        result=[r]
        for i in reversed(matching):result.extend(clusters.pop(i))
        clusters.append(result)
    return clusters
def write(name,obj):Path(name).write_text(json.dumps(obj,indent=1))
def read(p):return json.loads(Path(p).read_text())
def norm(rect):return (rect[1],rect[0],rect[3],rect[2]) if vertical else tuple(rect)
def count_marks(r):
    # Marker keys stay in the parent coordinate system.
    m=set()
    for lim,ends,prl in ((100,False,True),(160,True,False),(96,False,False)):
        for pair in r.space_check(lim,False,pya.Region.Projection).each():
            for e in (pair.first,pair.second):
                a,b,c,d=norm(xy(e.bbox()))
                if ends:
                    if a!=c:continue
                elif b!=d:continue
                if prl and c-a>176:continue
                m.add((lim,xy(e.bbox())))
    expanded=r.sized(0,192,2).merged()
    def endsets(pairs):
        e=pya.Edges()
        for pp in pairs.each():
            for ee in (pp.first,pp.second):
                a,b,c,d=norm(xy(ee.bbox()))
                if a==c:e.insert(ee)
        return e.merged()
    base=endsets(r.space_check(160,False,pya.Region.Projection))
    for label,method in ((3,expanded.space_check),(4,expanded.notch_check)):
        others=endsets(method(160,False,pya.Region.Projection))
        for ee in ((others-base)&r).each():
            m.add((label,xy(ee.bbox())))
    return m

geoms={}; layouts={}
for k in ("merged","parent_only"):
    ly=pya.Layout();ly.read("/feedback/"+k+".oas")
    layouts[k]=ly
    geoms[k]={n:pya.Region(ly.top_cell().begin_shapes_rec(ly.layer(n,0))).merged() for n in (40,50)}
rows=[r for r in read("/seed/geometry.json") if r["category"] in ("M4.S.5","M5.S.5")]
recipes=[]; summary=[]
for cn,g in enumerate(groups(rows)):
    vertical=g[0]["layer"]=="M5"
    n=50 if vertical else 40
    bounds=g[0]["bbox_dbu"]
    for r in g:bounds=xy(box(bounds)+box(r["bbox_dbu"]))
    # 0.45 um beyond all marker coordinates includes adjacent routing track interactions.
    roi=pya.Region(box(size(bounds,1800)))
    masks=[(geoms[k][n]&roi).merged() for k in ("merged","parent_only")]
    base=[count_marks(m) for m in masks]
    targets={(100,tuple(r["bbox_dbu"])) for r in g}
    available=targets&base[0]
    if not available:continue
    clean=base[0]-available
    # Distinguish parent, child and own-net footprints around each access.
    bynet=collections.defaultdict(set)
    for row in g:
        for net,shapes in row['parent'].items():
            bynet[net].update(tuple(s[1:]) for s in shapes)
    occ={}
    for net,shapes in bynet.items():
        rr=pya.Region()
        for a in shapes:rr.insert(box(a))
        occ[net]=rr.merged()
    options=[]; signatures=set()
    for net,shapes in bynet.items():
        for b in shapes:
            x,y,z,t=norm(b)
            if t-y!=96:continue
            for end,d in ((x,-1),(z,1)):
                if min(dist(norm((end,y,end,t)),r["bbox_dbu"]) for r in g)>390:continue
                lengths=set(range(16,457,16))|{180,184}
                for row in g:
                    a,_,c,_=norm(row["bbox_dbu"])
                    for v in (a,c):
                        for off in (-180,-160,0,160,180):
                            length=d*(v+off-end)
                            if length>0 and length<=464 and length%4==0:lengths.add(length)
                for length in sorted(lengths):
                    newend=end+d*length
                    start=end-d*4
                    rect=norm((min(start,newend),y,max(start,newend),t))
                    if any(v%4 for v in rect):continue
                    patch=pya.Region(box(rect))
                    # No newly contacted conductor or accidentally coalesced same-layer net.
                    if masks[0].interacting(patch).count()!=1:continue
                    added=(patch-masks[0]).merged()
                    if added.is_empty():continue
                    if any(other!=net and not foreign.interacting(patch).is_empty() for other,foreign in occ.items()):continue
                    sig=(net,tuple(str(poly) for poly in added.each()))
                    if sig in signatures:continue
                    signatures.add(sig)
                    options.append((net,rect,patch,round(added.area())))
    # Solve a marker neighborhood jointly, assigning one extension to each short run.
    target_boxes=[b for l,b in available]
    cache={}
    def evaluate(ix):
        if ix in cache:return cache[ix]
        a=[m.dup() for m in masks]
        for i in ix:
            for pol in a:pol+=options[i][2]
        m0,m1=[count_marks(p.merged()) for p in a]
        left=m0&available
        new0=m0-(clean|available)
        new1=m1-base[1]
        # Stable preference for no new parent or merged violations.
        cost=(len(left)+len(new0)+len(new1),len(new0)+len(new1),len(ix),sum(options[i][3] for i in ix))
        result=cost,left,new0,new1
        cache[ix]=result
        return result
    picked=(); frontier=[()]
    for depth in range(min(10,len(g)+3)):
        proposals={}
        for state in frontier:
            _,left,new0,new1=evaluate(state)
            bad=sorted(left|new0|new1,key=lambda m:m[1])
            if not bad:break
            # Candidate extension must be near an active edge. Base candidates with no impact are discarded.
            for i,(net,rect,patch,area) in enumerate(options):
                if i in state or min(dist(rect,b) for _,b in bad)>192:continue
                if any(net!=options[j][0] and not options[j][2].interacting(patch).is_empty() for j in state):continue
                key=tuple(sorted((*state,i)))
                if key in proposals:continue
                cost,*details=evaluate(key)
                if tuple(frozenset(s) for s in details)==tuple(frozenset(s) for s in evaluate(state)[1:]):continue
                proposals[key]=(cost,*map(frozenset,details))
                if cost<evaluate(picked)[0]:picked=key
        if not evaluate(picked)[0][0] or not proposals:break
        next_states=[];seen=set()
        for key,(cost,*details) in sorted(proposals.items(),key=lambda kv:kv[1][0]):
            signature=tuple(details)
            if signature in seen:continue
            seen.add(signature);next_states.append(key)
            if len(next_states)>=4:break
        frontier=next_states
    cost,left,new0,new1=evaluate(picked)
    if new0 or new1:
        feasible=[ix for ix,(c,l,n0,n1) in cache.items() if not n0 and not n1]
        picked=min(feasible,key=lambda ix:evaluate(ix)[0]);cost,left,new0,new1=evaluate(picked)
    summary.append(dict(cluster=cn,calibrated=len(available),total=len(targets),options=len(options),fix=len(available-left),patches=len(picked)))
    for i in picked:
        net,rect,_,_=options[i]
        recipes.append(dict(cluster=cn,net=net,rect_nm=[v//4 for v in rect],layer=g[0]["layer"]))
    print(summary[-1],flush=True)
    write("recipes.json",recipes);write("summary.json",summary)
