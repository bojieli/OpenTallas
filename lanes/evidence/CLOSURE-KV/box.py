"""nets touching a box: groups, extents, far-end location. args: geom.tsv x0 y0 x1 y1"""
import sys,collections,re
f=sys.argv[1]; BX=list(map(float,sys.argv[2:6]))
cells={}; macros={}; nets=[]; pins={}
for ln in open(f,errors='replace'):
    t=ln.rstrip('\n').split('\t'); k=t[0]
    if k=='C':
        x0,y0,x1,y1=map(float,t[4:8]); cells[t[1]]=((x0+x1)/2,(y0+y1)/2,(x1-x0)*(y1-y0),t[3],t[8] if len(t)>8 else '')
    elif k=='MC': macros[t[1]]=(float(t[2]),float(t[3]))
    elif k=='P': pins[t[1]]=(float(t[6]),float(t[7]),t[2],t[5])
    elif k=='N': nets.append(t[2:])
def norm(n):
    n=re.sub(r'\\?\[\d+\\?\]','[#]',n); n=re.sub(r'\d+','#',n); return n
def inb(q): return BX[0]<=q[0]<=BX[2] and BX[1]<=q[1]<=BX[3]
# cells in box by hierarchy
hc=collections.Counter(); ha=collections.Counter(); hb=collections.Counter()
for i,c in cells.items():
    if i in macros or not inb(c): continue
    n=norm(c[4]); g=n.split('/')[0] if '/' in n else re.sub(r'_+#_*$','',n)
    hc[g[:70]]+=1; ha[g[:70]]+=c[2]
    if c[3].startswith('BUF') or c[3].startswith('HB'): hb[g[:70]]+=1
A=(BX[2]-BX[0])*(BX[3]-BX[1])
print("box",BX,"area",round(A),"std cell area in box",round(sum(ha.values())),"util %.3f"%(sum(ha.values())/A))
for g,v in ha.most_common(18): print("  cells %-70s n %6d buf %6d area %7.0f"%(g,hc[g],hb[g],v))
# port pins in box
pc=collections.Counter()
for i,p in pins.items():
    if inb(p): pc[(norm(p[2]),p[3])]+=1
print("die pins in box:",pc.most_common(15))
# all die pins by bus: face location summary for buses matching vport
bus=collections.defaultdict(list)
for i,p in pins.items(): bus[norm(p[2])].append(p)
print("die-pin buses > 200 bits: name n xrange yrange layer")
for b,v in sorted(bus.items(),key=lambda kv:-len(kv[1])):
    if len(v)<200: break
    xs=[q[0] for q in v]; ys=[q[1] for q in v]
    print("  %-40s %5d x %.0f-%.0f y %.0f-%.0f %s"%(b[:40],len(v),min(xs),max(xs),min(ys),max(ys),v[0][3]))
def pos(p):
    p=p.split(':')[0]
    if p[0]=='i':
        if p[1:] in macros: return macros[p[1:]]+('M',cells[p[1:]][4] if p[1:] in cells else 'macro')
        c=cells.get(p[1:]); return (c[0],c[1],'C',c[4]) if c else None
    if p[0]=='p':
        q=pins.get(p[1:]); return (q[0],q[1],'P',q[2]) if q else None
    return None
G=collections.defaultdict(lambda:[0,0.0,0.0,0.0,0.0,0,0,collections.Counter()])
for pl in nets:
    pts=[q for q in (pos(p) for p in pl) if q]
    if len(pts)<2 or not any(inb(q) for q in pts): continue
    xs=[q[0] for q in pts]; ys=[q[1] for q in pts]
    w=max(xs)-min(xs); h=max(ys)-min(ys)
    nm=None
    for q in pts:
        if q[2]=='C' and q[3]: nm=q[3]; break
    nm=norm(nm or pts[0][3]); g=(nm.split('/')[0] if '/' in nm else re.sub(r'_+#_*$','',nm))[:70]
    out=[q for q in pts if not inb(q)]
    r=G[g]; r[0]+=1; r[1]+=w; r[2]+=h
    if out:
        r[5]+=1; r[3]+=sum(q[0] for q in out)/len(out); r[4]+=sum(q[1] for q in out)/len(out)
        for q in out:
            if q[2] in 'MP': r[7][norm(q[3])[:50] if q[2]=='M' else 'PIN:'+norm(q[3])[:40]]+=1
print("net groups touching box: group nets sumW sumH leaving meanFarX meanFarY far-macros/pins")
for g,r in sorted(G.items(),key=lambda kv:-(kv[1][1]+kv[1][2]))[:22]:
    print("  %-60s n %6d W %8.0f H %8.0f leave %6d far(%.0f,%.0f) %s"%(g[:60],r[0],r[1],r[2],r[5],r[3]/max(1,r[5]),r[4]/max(1,r[5]),dict(r[7].most_common(3))))
