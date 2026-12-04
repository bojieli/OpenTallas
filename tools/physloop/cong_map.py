#!/usr/bin/env python3
"""overflow map of one congestion.rpt: per-gcell H/V, clusters, over-macro share, top net groups, png."""
import sys,re,collections,json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
rpt,macros,out=sys.argv[1:4]
V=[]
for b in open(rpt).read().split('violation type:')[1:]:
    d='H' if b.lstrip().startswith('H') else 'V'
    ov=int(re.search(r'congestion:(\d+)',b).group(1))
    x0,y0,x1,y1=map(float,re.search(r'bbox = \(([\d.]+), ([\d.]+)\) - \(([\d.]+), ([\d.]+)\)',b).groups())
    nets=re.findall(r'net:(\S+)',b)
    V.append((d,(x0+x1)/2,(y0+y1)/2,ov,nets))
M=[]
for l in open(macros).read().splitlines()[1:]:
    f=l.split('\t'); M.append((f[0].replace('\\','').split('u_bound.u_io_collective_u_io_')[-1],*map(float,f[2:6])))
# outline from the data itself (the largest macro / marker coordinate)
W=max([m[3] for m in M]+[v[1] for v in V]); H=max([m[4] for m in M]+[v[2] for v in V])
def over(x,y): return next((m[0] for m in M if m[1]<=x<=m[3] and m[2]<=y<=m[4]),None)
tot=sum(v[3] for v in V)
res={'total':tot,'H':sum(v[3] for v in V if v[0]=='H'),'V':sum(v[3] for v in V if v[0]=='V'),'gcells':len(V),
     'over_macro':sum(v[3] for v in V if over(v[1],v[2]))}
# clusters: 15um bins, 8-neighbour components
B=12.0
bins=collections.defaultdict(list)
for v in V: bins[(int(v[1]//B),int(v[2]//B))].append(v)
seen=set(); cl=[]
for k in bins:
    if k in seen: continue
    st=[k]; seen.add(k); mem=[]
    while st:
        c=st.pop(); mem+=bins[c]
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                n=(c[0]+dx,c[1]+dy)
                if n in bins and n not in seen: seen.add(n); st.append(n)
    cl.append(mem)
cl.sort(key=lambda m:-sum(v[3] for v in m))
def grp(n):
    n=n.replace('\\','')
    m=re.search(r'u_bound\.(u_[A-Za-z0-9_]+)',n)
    if m: return m.group(1)[:60]
    m=re.search(r'u_bound\.([a-z0-9_]+)\[',n)
    return m.group(1) if m else 'anon'
res['clusters']=[]
for i,m in enumerate(cl[:12]):
    xs=[v[1] for v in m]; ys=[v[2] for v in m]; o=sum(v[3] for v in m)
    bb=[min(xs),min(ys),max(xs),max(ys)]
    g=collections.Counter()
    for v in m:
        for n in v[4]:
            if grp(n)!='anon': g[grp(n)]+=1
    near=[(mm[0],round(max(mm[1]-bb[2],bb[0]-mm[3],0)),round(max(mm[2]-bb[3],bb[1]-mm[4],0))) for mm in M]
    near=[n for n in near if n[1]<=15 and n[2]<=15]
    res['clusters'].append({'id':i,'ov':o,'share':round(o/tot,3),'H':sum(v[3] for v in m if v[0]=='H'),'V':sum(v[3] for v in m if v[0]=='V'),
      'bbox':[round(a,1) for a in bb],'gcells':len(m),'max':max(v[3] for v in m),'over_macro':sum(v[3] for v in m if over(v[1],v[2])),
      'near':near[:8],'top_groups':g.most_common(5)})
json.dump(res,open(out+'.json','w'),indent=1)
fig,ax=plt.subplots(1,2,figsize=(13,13))
for a,d in zip(ax,'HV'):
    a.set_xlim(0,W); a.set_ylim(0,H); a.set_aspect('equal'); a.set_title(f'{d} overflow {res[d]}')
    for mm in M:
        a.add_patch(Rectangle((mm[1],mm[2]),mm[3]-mm[1],mm[4]-mm[2],fc='#ddd',ec='#888'))
        a.text(mm[1]+2,mm[2]+2,mm[0].replace('u_collective.u_coll.','').replace('g_face_','f').replace('.g_codec.u_codec','')[:28],fontsize=5)
    p=[v for v in V if v[0]==d]
    a.scatter([v[1] for v in p],[v[2] for v in p],c=[v[3] for v in p],s=3,cmap='autumn_r',vmin=0,vmax=6)
    for c in res['clusters'][:8]:
        x0,y0,x1,y1=c['bbox']; a.add_patch(Rectangle((x0-3,y0-3),x1-x0+6,y1-y0+6,fill=False,ec='b')); a.text(x1+4,y1,f"{c['id']}:{c['ov']}",color='b',fontsize=9)
plt.tight_layout(); plt.savefig(out+'.png',dpi=140)
