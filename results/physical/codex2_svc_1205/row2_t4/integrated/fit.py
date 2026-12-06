"""Fit single-fanout repeater chains to legal sites while keeping both anchor pins fixed."""
import bisect
from collections import defaultdict
from math import ceil, hypot
from pathlib import Path
from itertools import groupby

root = Path('/out')
rows = defaultdict(list)
occupied = defaultdict(list)
obstacles = []
with (root/'sites.tsv').open() as file:
    for line in file:
        tag,*fields=line.split()
        if tag=='R':
            x,y,pitch,count,height=map(int,fields[:5])
            rows[y].append((x,x+pitch*count))
            if len(rows[y])==1:
                rows[y].append(fields[5])
        else:
            obstacles.append(tuple(map(int,fields)))
ys=sorted(rows)
row_meta={}
for y,items in rows.items():
    orient=items.pop(1)
    items.sort()
    row_meta[y]=(orient,items[0][0] % pitch)
large=[]
for l,b,r,t in obstacles:
    if t-b>10*height: large.append((l,b,r,t))
    i=bisect.bisect_right(ys,b-height)
    while i<len(ys) and ys[i]<t:
        occupied[ys[i]].append((l,r)); i+=1
gaps={}
for y,segs in rows.items():
    occ=sorted(occupied[y]); i=0
    avail=[]
    phase=row_meta[y][1]
    for l,r in segs:
        while i<len(occ) and occ[i][1]<=l: i+=1
        j=i
        while j<len(occ) and occ[j][0]<r:
            a,b=occ[j]
            end=phase+((min(a,r)-phase)//pitch)*pitch
            if end>l: avail.append((l,end))
            l=max(l,phase+ceil((b-phase)/pitch)*pitch)
            j+=1
        if r>l: avail.append((l,r))
    gaps[y]=avail

indexes={}
def valid(y,w):
    key=(y,w)
    if key not in indexes:
        intervals=[(a,b-w) for a,b in gaps[y] if b-a>=w]
        indexes[key]=([a for a,b in intervals],intervals)
    return indexes[key]

def nearest(x,y,w):
    i=bisect.bisect_left(ys,y); j=i-1
    best=None; cost=float('inf')
    while i<len(ys) or j>=0:
        hi=abs(ys[i]-y) if i<len(ys) else float('inf')
        lo=abs(ys[j]-y) if j>=0 else float('inf')
        if min(lo,hi)>=cost: break
        if hi<lo: cy=ys[i]; i+=1
        else: cy=ys[j]; j-=1
        starts,ranges=valid(cy,w)
        phase=row_meta[cy][1]
        tx=phase+round((x-phase)/pitch)*pitch
        k=bisect.bisect_right(starts,tx)
        for idx in (k-1,k):
            if 0<=idx<len(ranges):
                a,b=ranges[idx]
                cx=max(a,min(b,tx))
                d=abs(x-cx)+abs(y-cy)
                if d<cost: best=(cx,cy); cost=d
    return best

def reserve(x,y,w):
    result=[]
    for a,b in gaps[y]:
        if x+w<=a or x>=b: result.append((a,b)); continue
        if a>x or b<x+w: raise ValueError('reservation overlaps another site')
        if a<x: result.append((a,x))
        if x+w<b: result.append((x+w,b))
    gaps[y]=result
    for sw in widths:
        indexes.pop((y,sw),None)

def paths():
    nodes=[]
    for line in (root/'paths.before.tsv').read_text().splitlines():
        c=line.split('\t')
        if c[0]=='P':
            if nodes: yield nodes
            nodes=[]
        else:
            nodes.append((c[1],c[2],*map(int,c[3:])))
    if nodes: yield nodes

def chains():
    for path in paths():
        groups=[list(g) for _,g in groupby(path,key=lambda n:n[0])]
        i=1
        while i<len(groups)-1:
            start=i
            while i<len(groups)-1 and any(n[6] for n in groups[i]): i+=1
            if i-start>=1:
                yield groups[start-1][-1], [next(n for n in g if n[6]) for g in groups[start:i]], groups[i][0]
            if i==start:i+=1

def cost(a,b,driver):
    length=(abs(a[0]-b[0])+abs(a[1]-b[1]))/1000
    # Quadratic distributed wire delay plus a linear load-dependent driver term.
    linear=175 if 'DFF' in driver or 'x1_' in driver or 'x1p' in driver else 38
    return length*(length+linear)

work=list(chains())
widths={n[4] for _,chain,_ in work for n in chain}
moved=set()
with (root/'moves.tsv').open('w') as out:
    for a,chain,b in work:
        if any(n[0] in moved for n in chain):continue
        orig=[a[2:4]]+[n[2:4] for n in chain]+[b[2:4]]
        drivers=[a[1]]+[n[1] for n in chain]
        old=sum(cost(l,r,d) for l,r,d in zip(orig,orig[1:],drivers))
        x0,y0=orig[0]; x1,y1=orig[-1]
        dx,dy=abs(x1-x0),abs(y1-y0)
        sx=1 if x1>=x0 else -1; sy=1 if y1>=y0 else -1
        states={orig[0]:(0.0,[])}
        for step,n in enumerate(chain,1):
            # The launch flop has less drive than the midpoint repeaters.
            t=(step-0.46)/(len(chain)+1-0.46)
            travel=t*(dx+dy)
            low=max(0,travel-dy); high=min(dx,travel)
            targets=[(x0+sx*(low+(high-low)*f/8),y0+sy*(travel-low-(high-low)*f/8)) for f in range(9)]
            targets.append((x0+t*(x1-x0),y0+t*(y1-y0)))
            nx,ny=targets[-1]
            for l,bot,r,top in large:
                if l<=nx<=r and bot<=ny<=top:
                    targets.extend([(l-900,ny),(r+900,ny),(nx,bot-900),(nx,top+900)])
            candidates={nearest(x,y,n[4]) for x,y in targets}
            candidates.discard(None)
            candidates.add(orig[step])
            updated={}
            for q in candidates:
                value,p,history=min((prior+cost(p,q,drivers[step-1]),p,h) for p,(prior,h) in states.items())
                updated[q]=(value,history+[q])
            states=updated
        best,selected=min((v+cost(p,orig[-1],drivers[-1]),h) for p,(v,h) in states.items())
        if not best<old*.96:continue
        new=[(q,n) for q,n in zip(selected,chain) if q!=n[2:4]]
        if any(qa[1]==qb[1] and qa[0]<qb[0]+nb[4] and qb[0]<qa[0]+na[4]
               for idx,(qa,na) in enumerate(new) for qb,nb in new[:idx]):continue
        for (x,y),n in new:
            reserve(x,y,n[4]); print(n[0],x,y,row_meta[y][0],sep='\t',file=out)
        moved.update(n[0] for n in chain)
        print('WIRE_CHAIN',a[0],b[0],'length',len(chain),'moves',len(new),'cost_ratio',round(best/old,3))
