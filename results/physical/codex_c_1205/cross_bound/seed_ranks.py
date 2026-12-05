"""Seed the six tN / five eN sequential ranks along macro-clear, bit-indexed paths."""
import bisect
import collections
import heapq
import json
import math
import os
import re
from pathlib import Path
from openroad import Design, Tech

tech=Tech()
design=Design(tech)
design.readDb(os.environ["ODB"])
block=design.getBlock()
dbu=block.getDbUnitsPerMicron()
def box(obj):
    bb=obj.getBBox()
    return bb.xMin(),bb.yMin(),bb.xMax(),bb.yMax()
def center(obj):
    l,b,r,t=box(obj)
    return ((l+r)/2,(b+t)/2)
def md(p,q):
    return abs(p[0]-q[0])+abs(p[1]-q[1])
def summarize(vals):
    return dict(count=len(vals),max_um=round(max(vals)/dbu,3),p95_um=round(sorted(vals)[int(.95*len(vals))]/dbu,3),
                over_405_um=sum(v>405*dbu for v in vals))
insts={i.getName().replace("\\",""):i for i in block.getInsts()}
cap=insts["u_cl"]
macros=[box(i) for n,i in insts.items() if n.startswith("obs_")]
assert len(macros)==16
routespace=[(l-4*dbu,b-4*dbu,r+4*dbu,t+4*dbu) for l,b,r,t in macros]
xlines=sorted(set(x for l,b,r,t in routespace for x in (l,r)))
ylines=sorted(set(y for l,b,r,t in routespace for y in (b,t)))
def pathway(start,end):
    xs=sorted(set([math.ceil(start[0]),math.floor(end[0])]+xlines))
    ys=sorted(set([math.ceil(start[1]),math.floor(end[1])]+ylines))
    start=(math.ceil(start[0]),math.ceil(start[1]))
    end=(math.floor(end[0]),math.floor(end[1]))
    ix,iy=xs.index(start[0]),ys.index(start[1])
    goal=(xs.index(end[0]),ys.index(end[1]))
    queue=[(0,0,ix,iy)]
    dist={(ix,iy):0}
    prev={}
    while queue:
        _,d,x,y=heapq.heappop(queue)
        if d!=dist[x,y]:
            continue
        if (x,y)==goal:
            result=[]
            while True:
                result.append((xs[x],ys[y]))
                if (x,y)==(ix,iy):
                    return list(reversed(result))
                x,y=prev[x,y]
        for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if not (0<=a<len(xs) and 0<=b<len(ys)):
                continue
            p=(xs[a],ys[b])
            mx,my=(xs[x]+p[0])/2,(ys[y]+p[1])/2
            if any(l<mx<r and bot<my<t for l,bot,r,t in routespace):
                continue
            length=abs(p[0]-xs[x])+abs(p[1]-ys[y])
            # Among equally short paths prefer a distributed diagonal progression.
            deviation=abs((p[0]-start[0])*(end[1]-start[1])-(p[1]-start[1])*(end[0]-start[0]))
            penalty=deviation/(dbu*(md(start,end)+1))
            new=d+length+penalty
            if new < dist.get((a,b),float("inf")):
                dist[a,b]=new
                prev[a,b]=(x,y)
                heapq.heappush(queue,(new+md(p,end),new,a,b))
    raise ValueError((start,end))
def point_at(path,frac):
    lengths=[md(p,q) for p,q in zip(path,path[1:])]
    remaining=sum(lengths)*frac
    for i,n in enumerate(lengths):
        if n and remaining<=n:
            p,q=path[i:i+2]
            return tuple(p[k]+(q[k]-p[k])*remaining/n for k in (0,1))
        remaining-=n
    return path[-1]
rows=collections.defaultdict(list)
for row in block.getRows():
    l,y,r,t=box(row)
    if r-l>4*dbu:
        rows[y].append((l,r,row.getOrient(),row.getSpacing()))
rowys=sorted(rows)
used=collections.defaultdict(list)
guard=2*dbu
def place(inst,point):
    tw=inst.getMaster().getWidth()
    th=inst.getMaster().getHeight()
    cx,cy=point
    j=bisect.bisect_left(rowys,cy-th/2)
    best=None
    for delta in range(200):
        for k in ({j+delta,j-1-delta}):
            if not 0<=k<len(rowys): continue
            y=rowys[k]
            yoff=abs(y+th/2-cy)
            if best and yoff>=best[0]: continue
            for l,r,orient,pitch in rows[y]:
                lo=l; hi=r-tw
                if hi<lo: continue
                first=round((max(lo,min(hi,cx-tw/2))-l)/pitch)
                x=l+first*pitch
                # Subtract occupied cells and whole LEF master outlines, retaining legal rows.
                bans=[(a-tw-pitch,b+pitch) for a,b in used[y]]
                bans += [(a-guard-tw,b+guard) for a,bot,b,top in macros+[box(cap)] if y<top+guard and y+th>bot-guard]
                candidates=[x]
                for a,b in bans:
                    candidates.extend((l+math.floor((a-l)/pitch)*pitch,l+math.ceil((b-l)/pitch)*pitch))
                for x0 in sorted(set(candidates),key=lambda v:abs(v+tw/2-cx)):
                    if lo<=x0<=hi and not any(a<x0<b for a,b in bans):
                        off=abs(x0+tw/2-cx)+yoff
                        if best is None or off<best[0]:
                            best=(off,x0,y,orient)
                        break
        if best and delta>2 and min(abs(rowys[min(len(rowys)-1,j+delta)]-cy),abs(rowys[max(0,j-1-delta)]-cy))>best[0]+th:
            break
    if best is None: raise ValueError((inst.getName(),point))
    _,x,y,o=best
    used[y].append((x,x+tw))
    inst.setOrient(o)
    inst.setLocation(x,y)
    inst.setPlacementStatus("FIRM")
    return center(inst)
readback=os.environ.get("READBACK") == "1"
bits=[]
for output in range(1593):
    if output<16: bus="e"; idx=output+16
    elif output<1559: bus="t"; idx=output-16
    elif output<1575: bus="e"; idx=output-1559
    elif output<1591: bus="t"; idx=output-1575+1543
    elif output==1591: bus="e"; idx=32
    else: bus="t"; idx=1559
    if bus=="t":
        start=center(cap.findITerm(f"q[{idx}]"))
        pathr=[f"u_bin/q[{idx}]$_DFF_P_" if idx<1559 else "u_bin/eq$_DFF_PN0_",f"u_lpad.q[{idx}]$_DFF_P_"]
    else:
        start=center(block.findBTerm(f"i_ectl_eN_i[{idx}]"))
        pathr=[f"u_e.u_bin/q[{idx}]$_DFF_P_" if idx<32 else "u_e.u_bin/eq$_DFF_PN0_"]
    endname=f"a_bt_o[{output}]" if output<1559 else (f"a_be_o[{output-1559}]" if output<1591 else ("e_epoch" if output==1591 else "t_epoch"))
    end=center(block.findBTerm(endname))
    names=pathr+[f"u_cross.r[{k}][{output}]$_DFF_P_" for k in range(3)]+[f"u_cross.q[{output}]$_DFF_P_"]
    # Escape the landing master to the east and reach the target pin from inside the D face.
    escape=(max(start[0]+2*dbu,box(cap)[2]+guard) if bus=="t" else 8*dbu,start[1])
    near=(end[0]-6*dbu,end[1])
    path=[start,end] if readback else [start]+pathway(escape,near)+[end]
    bits.append((output,path,names))
hops=collections.defaultdict(list)
for output,path,names in bits:
    n=len(names)
    actual=[path[0]]
    for j,name in enumerate(names):
        if readback:
            assert insts[name].isPlaced(), name
            actual.append(center(insts[name]))
        else:
            actual.append(place(insts[name],point_at(path,(j+1)/(n+1))))
    actual.append(path[-1])
    for i,(p,q) in enumerate(zip(actual,actual[1:])):
        hops[(n,i)].append(md(p,q))
result={"dbu":dbu,"bits":len(bits),"placed_flops":sum(len(names) for _,_,names in bits),
        "center_manhattan_hops":{f"{n}ranks-leg{i}":summarize(vals) for (n,i),vals in sorted(hops.items())},
        "all_hops":summarize(sum(hops.values(),[]))}
Path(os.environ["RESULT"]).write_text(json.dumps(result,indent=2)+"\n")
if not readback:
    design.writeDb(os.environ["NEW_ODB"])
