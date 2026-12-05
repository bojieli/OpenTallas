import collections
import itertools
import math
from pathlib import Path
rows=[line.rstrip().split('\t') for line in Path('slow-cu-grt.tsv').open()]
# Actual hard-macro footprints in ec, in nm.
blocks=[(73440,y,289440,y+216000) for y in (17280,388800,656640,941760)]
plans={}
for _, group in itertools.groupby(rows,key=lambda r:r[0]):
    path=list(group)
    for a,b in zip(path,path[1:]):
        if a[5]!=b[5] or a[1].rsplit('/',1)[0]==b[1].rsplit('/',1)[0]:continue
        if b[1].rsplit('/',1)[-1] not in ('A','D') or float(b[2])-float(a[2])<50:continue
        x1,y1=map(int,a[4].split());x2,y2=map(int,b[4].split())
        if abs(y2-y1)<115000:continue
        crossed=[r for r in blocks if min(y1,y2)<r[1] and max(y1,y2)>r[3] and r[0]<max(x1,x2) and min(x1,x2)<r[2]]
        if not crossed:continue
        bx,_,ex,_=crossed[0]
        track=min((bx-4000,ex+4000),key=lambda x:abs(x1-x)+abs(x2-x))
        # Two or three active repeaters along the side bay keep both ends of the long roof crossing driven.
        count=max(2, math.ceil(abs(y2-y1)/85000)-1)
        sites=[(track,round(y1+(y2-y1)*(i+.5)/count)) for i in range(count)]
        plans[b[1]]=(a[5],sites)
with open('bay.tsv','w') as f:
 for pin,(net,sites) in plans.items():
    f.write(f'{pin}\t{net}\t'+' '.join(f'{x} {y}' for x,y in sites)+'\n')
print('branches',len(plans),'repeaters',sum(len(v[1]) for v in plans.values()))
