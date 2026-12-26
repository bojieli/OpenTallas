# parent wires (signal + supply, incl. vias) against the metal of the cores inside, own reading of both databases (QC-SIGN-B)
# contact = same layer, rectangles overlap or touch, and the two nets aren't joined by a core pin. usage: ovl.json {"parent":path,"cores":{master:path},"inject":[net,layer,x1,y1,x2,y2]}
import odb,json,time,collections
C=json.load(open('/w/ovl.json')); T0=time.time(); TS=4000
def say(*a): print('OV','%5d s'%(time.time()-T0),*a,flush=True)
def viaboxes(v,x,y):
    for z in v.getBoxes(): yield z.getTechLayer().getName(),x+z.xMin(),y+z.yMin(),x+z.xMax(),y+z.yMax()
def netshapes(n):
    w=n.getWire()
    if w:
        i=odb.dbWirePathItr(); i.begin(w); pa=odb.dbWirePath(); ps=odb.dbWirePathShape()
        while i.getNextPath(pa):
            while i.getNextShape(ps):
                s=ps.shape
                if s.isVia(): yield from viaboxes(s.getTechVia() or s.getVia(),ps.point.x(),ps.point.y())
                else: yield s.getTechLayer().getName(),s.xMin(),s.yMin(),s.xMax(),s.yMax()
    for sw in n.getSWires():
        for s in sw.getWires():
            if s.isVia():
                xy=s.getViaXY(); yield from viaboxes(s.getTechVia() or s.getBlockVia(),xy[0],xy[1])
            else: yield s.getTechLayer().getName(),s.xMin(),s.yMin(),s.xMax(),s.yMax()
def load(p):
    db=odb.dbDatabase.create(); odb.read_db(db,p); return db,db.getChip().getBlock()
db,b=load(C['parent']); inst=[]
for i in b.getInsts():
    m=i.getMaster()
    if m.isBlock():
        q=i.getBBox(); o=i.getOrient(); assert o in('R0','MX','MY','R180'),o
        pin={t.getMTerm().getName():(t.getNet().getName() if t.getNet() else None) for t in i.getITerms()}
        inst.append(dict(n=i.getName(),m=m.getName(),b=(q.xMin(),q.yMin(),q.xMax(),q.yMax()),o=o,pin=pin,sh=collections.defaultdict(list),cnt=collections.Counter())); say('core',i.getName(),m.getName(),inst[-1]['b'],o,'pins',len(pin))
def tiles(x1,y1,x2,y2):
    for a in range(x1//TS,x2//TS+1):
        for c in range(y1//TS,y2//TS+1): yield a,c
X0=min(i['b'][0] for i in inst); tot=0
def add(net,l,x1,y1,x2,y2):
    for i in inst:
        B=i['b']
        if x1<=B[2] and x2>=B[0] and y1<=B[3] and y2>=B[1]:
            o=i['o']; a,c,d,e=x1,y1,x2,y2
            if o in('MY','R180'): a,d=B[2]-x2,B[2]-x1
            else: a,d=x1-B[0],x2-B[0]
            if o in('MX','R180'): c,e=B[3]-y2,B[3]-y1
            else: c,e=y1-B[1],y2-B[1]
            i['cnt'][l]+=1; W=B[2]-B[0]; H=B[3]-B[1]
            for t in tiles(max(a,0),max(c,0),min(d,W),min(e,H)): i['sh'][(l,)+t].append((a,c,d,e,net,(x1,y1,x2,y2)))
for n in b.getNets():
    nm=n.getName()
    for s in netshapes(n): tot+=1; add(nm,*s)
if C.get('inject'): add(*C['inject']); say('INJECTED',C['inject'])
say('parent shapes',tot)
for i in inst: say('over',i['n'],dict(sorted(i['cnt'].items())))
bad=0
for mst in sorted({i['m'] for i in inst}):
    if mst not in C['cores']: say('NOT CHECKED',mst); continue
    d2,k=load(C['cores'][mst]); D=k.getDieArea(); I=[i for i in inst if i['m']==mst]
    for i in I: assert (D.xMin(),D.yMin(),D.xMax(),D.yMax())==(0,0,i['b'][2]-i['b'][0],i['b'][3]-i['b'][1]),(mst,D.xMax(),D.yMax(),i['b'])
    t2p={}
    for t in k.getBTerms(): t2p.setdefault(t.getNet().getName(),[]).append(t.getName())
    miss=[t for i in I for v in t2p.values() for t in v if t not in i['pin']]; ns=hit=0; lay=collections.Counter(); found=collections.Counter()
    def test(cn,l,x1,y1,x2,y2):
        global bad
        for i in I:
            sh=i['sh']; seen=set()
            for t in tiles(x1,y1,x2,y2):
                for r in sh.get((l,)+t,()):
                    if r[0]<=x2 and r[2]>=x1 and r[1]<=y2 and r[3]>=y1 and r not in seen:
                        seen.add(r)
                        if cn is not None and any(i['pin'].get(p)==r[4] for p in t2p.get(cn,())): found['same net']+=1; continue
                        k2='PLANTED' if r[4]=='PLANTED' else 'CONTACT'; found[k2]+=1; bad+=(k2=='CONTACT')
                        if found[k2]<=4: say(k2,i['n'],mst,l,'block net',r[4],r[5],'core net',cn,(x1,y1,x2,y2),'overlap',min(r[2],x2)-max(r[0],x1),min(r[3],y2)-max(r[1],y1))
    f=next((x for n in k.getNets() for x in netshapes(n)),None)
    for t in tiles(*f[1:]): I[0]['sh'][(f[0],)+t].append((f[1],f[2],f[3],f[4],'PLANTED','control'))
    say('PLANTED on',I[0]['n'],f)
    for n in k.getNets():
        cn=n.getName()
        for s in netshapes(n): ns+=1; lay[s[0]]+=1; test(cn,*s)
    ob=0
    for j in k.getInsts():
        m=j.getMaster()
        if m.isBlock():     # inner macros: only their blocked areas and pins in the view, not their own database
            q=j.getBBox(); o=j.getOrient()
            for z in m.getObstructions():
                if z.isVia(): continue
                a,c,d,e=z.xMin(),z.yMin(),z.xMax(),z.yMax(); w=m.getWidth(); h=m.getHeight()
                if o in('MY','R180'): a,d=w-d,w-a
                if o in('MX','R180'): c,e=h-e,h-c
                if o not in('R0','MX','MY','R180'): say('ORIENT',o); continue
                ob+=1; test(None,z.getTechLayer().getName(),a+q.xMin(),c+q.yMin(),d+q.xMin(),e+q.yMin())
    say('CORE',mst,'n',len(I),'shapes',ns,dict(sorted(lay.items())),'inner blocked areas',ob,'pins missing in block',len(miss),miss[:4],'RESULT',dict(found))
say('TOTAL CONTACT',bad); print('OVEND')
