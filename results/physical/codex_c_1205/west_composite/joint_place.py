"""Legalize ft6 and both broadcast pipelines jointly against the actual strip macros and row sites."""
import bisect
import collections
import json
import os
from pathlib import Path
from openroad import Design, Tech

tech=Tech()
design=Design(tech)
design.readDb(os.environ["ODB"])
b=design.getBlock()
u=b.getDbUnitsPerMicron()
insts={i.getName().replace("\\",""):i for i in b.getInsts()}
def rect(obj):
    r=obj.getBBox()
    return (r.xMin(),r.yMin(),r.xMax(),r.yMax())
def center(obj):
    l,b,r,t=rect(obj)
    return (l+r)/2,(b+t)/2
def dist(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])
macros={n:rect(i) for n,i in insts.items() if i.getMaster().isBlock()}
assert len(macros)==2
rows=collections.defaultdict(list)
for row in b.getRows():
    l,y,r,t=rect(row)
    if r-l>u:
        rows[y].append((l,r,row.getSpacing(),row.getOrient()))
ys=sorted(rows)
taken=collections.defaultdict(list)
def add_interval(row,l,r):
    bisect.insort(taken[row],(l,r))
def obstacles(y,w,h):
    result=[(a-w-100,z+100) for a,z in taken[y]]
    result += [(l-w-2*u,r+2*u) for l,bot,r,t in macros.values() if y+h>bot-2*u and y<t+2*u]
    return result
def place(inst,xgoal,ygoal):
    w,h=inst.getMaster().getWidth(),inst.getMaster().getHeight()
    candidates=[]
    j=min(len(ys)-1,bisect.bisect_left(ys,ygoal-h/2))
    for off in range(100):
        for k in sorted({j-off,j+off}):
            if not 0<=k<len(ys): continue
            y=ys[k]
            dy=abs(y+h/2-ygoal)
            if candidates and dy>min(candidates)[0]: continue
            unavailable=obstacles(y,w,h)
            for l,r,pitch,orient in rows[y]:
                if r-l<w: continue
                ideal=round((min(r-w,max(l,xgoal-w/2))-l)/pitch)
                xs=[ideal]
                for a,z in unavailable:
                    xs.extend(((a-l)//pitch, -((l-z)//pitch)))
                for i in sorted(set(xs),key=lambda a:abs(a-ideal)):
                    x=l+i*pitch
                    if l<=x<=r-w and not any(a<x<z for a,z in unavailable):
                        candidates.append((abs(x+w/2-xgoal)+dy,x,y,orient))
                        break
        if candidates and off>2 and off*min(ys[1]-ys[0],h)>min(candidates)[0]+h:
            break
    if not candidates: raise ValueError(inst.getName())
    _,x,y,orient=min(candidates)
    add_interval(y,x,x+w)
    inst.setOrient(orient)
    inst.setLocation(x,y)
    inst.setPlacementStatus("FIRM")
    l,bot,r,t=rect(inst)
    assert l==x and bot==y and r-l==w,(inst.getName(),x,y,rect(inst))
    assert all(not(l<R and L<r and bot<T and B<t) for L,B,R,T in macros.values())
    return center(inst)
def term(name):
    return center(b.findBTerm(name))
def cap(master,bit):
    return center(insts[master].findITerm(f"q[{bit}]"))
def station(name,bit,width):
    return f"{name}/q[{bit}]$_DFF_P_" if bit<width else f"{name}/eq$_DFF_PN0_"
legs=collections.defaultdict(list)
names_used=set()
def seed(bus,bit,start,end,names):
    points=[start]
    for j,name in enumerate(names):
        assert name not in names_used
        names_used.add(name)
        frac=(1+j)/(1+len(names))
        y=start[1]+(end[1]-start[1])*frac
        # Alternate columns distribute same-bit ranks and leave room for inserted buffers.
        x=u*(16.2+((31*bit+17*j)%79))
        points.append(place(insts[name],x,y))
    points.append(end)
    for j,(a,z) in enumerate(zip(points,points[1:])):
        legs[f"{bus}_{j}"].append(dist(a,z)/u)
for idx in range(1057):
    names=[station(s,idx,1056) for s in ("u_ft_ft6_o_0","u_ft6_rank_1","u_ft6_rank_2","u_ft6_rank_3")]
    seed("ft6",idx,cap("u_cland_ft6_i",idx),term(f"b_ft6_o[{idx}]"),names)
for i in range(1593):
    if i<16: bus,idx="e",i+16
    elif i<1559: bus,idx="t",i-16
    elif i<1575: bus,idx="e",i-1559
    elif i<1591: bus,idx="t",i-1575+1543
    elif i==1591: bus,idx="e",32
    else: bus,idx="t",1559
    if bus=="t":
        start=cap("u_cl",idx)
        names=[station("u_bin",idx,1559),f"u_lpad.q[{idx}]$_DFF_P_"]
    else:
        start=term(f"i_ectl_eN_i[{idx}]")
        names=[station("u_e.u_bin",idx,32)]
    names.append(f"u_cross.q[{i}]$_DFF_P_")
    output=f"a_bt_o[{i}]" if i<1559 else (f"a_be_o[{i-1559}]" if i<1591 else ("e_epoch" if i==1591 else "t_epoch"))
    seed(bus,idx,start,term(output),names)
assert len(names_used)==8974
for intervals in taken.values():
    assert all(a[1]<=z[0] for a,z in zip(intervals,intervals[1:]))
def summary(vals):
    vals=sorted(vals)
    return dict(n=len(vals),maximum_um=round(vals[-1],3),p95_um=round(vals[int(.95*(len(vals)-1))],3),above_405_um=sum(v>405 for v in vals))
Path(os.environ.get("JOINT_RECORD","/out/placed.json")).write_text(json.dumps(dict(placed=len(names_used),macros=macros,units=u,
    hops={k:summary(v) for k,v in legs.items()},all=summary(sum(legs.values(),[]))),indent=2)+"\n")
design.writeDb(os.environ["NEW_ODB"])
