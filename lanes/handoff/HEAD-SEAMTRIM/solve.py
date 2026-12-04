import pickle,collections
PB=pickle.load(open("/srv/opentallas-scratch2/claude/HEAD-SEAMTRIM/perbit.pkl","rb"))
rows=[(tuple(r["k"]),r["s"],r["d"],r["m"]["ff"][0],r["m"]["tt"][1],r["m"]["tt"][0]) for r in PB if r["k"][4]=="plain" and r["s"]!=r["d"]]
def solve(margin,skip):
    ids={};E={}
    for key,s,d,h,st,th in rows:
        if key[:4] in skip: continue
        a,b=ids.setdefault(s,len(ids)),ids.setdefault(d,len(ids))
        for u,v,w,k in ((a,b,min(h,th)-margin,key),(b,a,st,key)):
            if (u,v) not in E or w<E[u,v][0]: E[u,v]=(w,k)
    n=len(ids);dist=[0.0]*n;pred=[None]*n
    for it in range(n+1):
        last=None
        for (u,v),(w,k) in E.items():
            if dist[u]+w<dist[v]-1e-6: dist[v]=dist[u]+w;pred[v]=(u,k);last=v
        if last is None: return True,{i:dist[j] for i,j in ids.items()}
    v=last
    for _ in range(n): v=pred[v][0]
    cyc=[];seen=set();u=v
    while u not in seen:
        seen.add(u);p,k=pred[u];cyc.append((k,E[p,u][0]));u=p
    return False,cyc
skip=set()
for it in range(20):
    ok,x=solve(0,skip)
    if ok: break
    print("neg cycle",x)
    fail=[k for k,w in x if min(r[3] for r in rows if r[0]==k)<0]
    skip.add(min(fail,key=lambda k:min(r[3] for r in rows if r[0]==k))[:4])
print("skipped(pad)",skip,"feasible",ok)
# minimal-magnitude shifts: normalise so max is 0
nz={i:v for i,v in x.items()}
m=max(nz.values()); nz={i:v-m for i,v in nz.items()}
mv={i:round(v,1) for i,v in nz.items() if abs(v)>0.05}
print("shifts",len(mv),mv)
C=collections.defaultdict(list)
for key,s,d,h,st,th in rows: C[key].append((h,st,h+x[s]*0+0,s,d))
for key,s,d,h,st,th in []: pass
for k,l in C.items():
    h0=min(r[3] for r in rows if r[0]==k)
    ah=min(r[3]-(x.get(r[2],0)-x.get(r[1],0)) for r in rows if r[0]==k)
    ast=min(r[4]+(x.get(r[2],0)-x.get(r[1],0)) for r in rows if r[0]==k)
    s0=min(r[4] for r in rows if r[0]==k)
    if h0<0 or ah<0 or ast<0: print("CLS"," ".join(k[:4]),"FFh",round(h0,1),"->",round(ah,1),"TTs",round(s0,1),"->",round(ast,1))
