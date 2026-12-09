import re,sys,glob,collections
K=sys.argv[1]
req=[]
for l in open(K+"/istations.tcl"):
    m=re.match(r"\s*is_place(?:_alt)? .*?\s([\d.]+) ([\d.]+) (\S+)\s*$",l)
    if m: req.append((float(m[1]),float(m[2]),m[3]))
by=collections.defaultdict(list)
for x,y,t in req: by[t].append((x,y))
fs=glob.glob(K+"/run/results/asap7/*/base/ot_istation*") or glob.glob(K+"/run/results/asap7/*/base/*stations*txt")
print("files",[f.split("/")[-1] for f in fs],"requests",len(req))
d=[];worst={}
for f in fs[:1]:
    for l in open(f):
        p=l.rstrip("\n").split("\t")
        if len(p)>=4 and p[1] in by:
            gx,gy=float(p[2]),float(p[3]); v=min(abs(gx-x)+abs(gy-y) for x,y in by[p[1]]); d.append(v)
            if v>worst.get(p[1],0): worst[p[1]]=v
d.sort()
if d: print("flops",len(d),"median %.1f p99 %.1f max %.1f um"%(d[len(d)//2],d[int(len(d)*.99)],d[-1]),"over 50um:",sum(v>50 for v in d),"over 100um:",sum(v>100 for v in d))
print(sorted(((round(v,1),k) for k,v in worst.items()),reverse=True)[:6])
