#!/usr/bin/env python3
# read-only: per-bus pin spans from a kit's pins.json. usage: pins.py <gen/unit dir>
import sys,json,collections
K=sys.argv[1].rstrip('/')
d=json.load(open(K+'/pins.json'))
b=collections.defaultdict(list)
for p in d: b[(p['bus'],p.get('face'))].append((p['x'],p['y'],p['layer']))
rows=[]
for (bus,face),v in b.items():
    xs=[a for a,_,_ in v];ys=[c for _,c,_ in v];ls=collections.Counter(l for _,_,l in v)
    rows.append((face,min(ys) if face in('E','W') else min(xs),bus,len(v),min(xs),max(xs),min(ys),max(ys),dict(ls)))
tot=collections.Counter()
for r in sorted(rows,key=lambda r:(str(r[0]),r[1])):
    tot[r[0]]+=r[3]
    if r[3]>=64:
        span=(r[7]-r[6]) if r[0] in('E','W') else (r[5]-r[4])
        print(f"{str(r[0]):2s} {r[2]:26s} n={r[3]:5d} x[{r[4]:8.1f},{r[5]:8.1f}] y[{r[6]:8.1f},{r[7]:8.1f}] span {span:7.1f} um  {r[3]/max(span,1e-9):5.2f} pins/um {r[8]}")
print('faces',dict(tot))
