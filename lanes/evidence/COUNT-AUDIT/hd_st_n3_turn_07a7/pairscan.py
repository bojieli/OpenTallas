import json,sys,collections
d=json.load(open(sys.argv[1])); u=d['u']; th=float(sys.argv[2])
bx=[(n,s,l,x0/u*1000,y0/u*1000,x1/u*1000,y1/u*1000) for n,s,l,x0,y0,x1,y1 in d['boxes']]
print("boxes",len(bx),dict(collections.Counter(b[2] for b in bx)))
by=collections.defaultdict(list)
for b in bx: by[b[2]].append(b)
res=[]
for l,L in by.items():
    for i,a in enumerate(L):
        for b in L[i+1:]:
            if a[0]==b[0]: continue
            dx=max(b[3]-a[5],a[3]-b[5],0); dy=max(b[4]-a[6],a[4]-b[6],0)
            if dx<th and dy<th: res.append((l,round(dx,1),round(dy,1),a[0],b[0]))
print("pairs of different nets with dx<%g and dy<%g nm: %d"%(th,th,len(res)))
for r in res: print(r)
