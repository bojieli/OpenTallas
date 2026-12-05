"""Measure placed center-to-center Manhattan gaps of the four ft6 data ranks."""
import json
import os
import re
from statistics import median
from openroad import Tech, Design

t=Tech()
d=Design(t)
d.readDb(os.environ["ODB"])
blk=d.getBlock()
u=blk.getDbUnitsPerMicron()
def center(box):
    return (0.5*(box.xMin()+box.xMax())/u,0.5*(box.yMin()+box.yMax())/u)
def pin(inst,name):
    return center(inst.findITerm(name).getBBox())
def stats(items):
    vals=sorted(items)
    return dict(n=len(vals),over405=sum(x>405 for x in vals),p50=round(median(vals),3),p99=round(vals[int(.99*(len(vals)-1))],3),max=round(vals[-1],3))
def dist(x,y):
    return abs(x[0]-y[0])+abs(x[1]-y[1])
landing=blk.findInst("u_cland_ft6_i")
source={}
for it in landing.getITerms():
    m=re.fullmatch(r"q\[(\d+)\]",it.getMTerm().getName().replace("\\",""))
    if m:source[int(m[1])]=center(it.getBBox())
assert len(source)==1057
by_rank={k:{} for k in range(4)}
for i in blk.getInsts():
    name=i.getName().replace("\\","")
    pat=r"(u_ft_ft6_o_0|u_ft6_rank_[123])/(q\[(\d+)\]|eq)\$_DFF_P(N0)?_"
    m=re.fullmatch(pat,name)
    if m:
        rank=0 if m[1]=="u_ft_ft6_o_0" else int(m[1][-1])
        bit=1056 if m[3] is None else int(m[3])
        by_rank[rank][bit]=(pin(i,"D"),pin(i,"QN"))
ends={}
for port in blk.getBTerms():
    m=re.fullmatch(r"b_ft6_o\[(\d+)\]",port.getName())
    if m:ends[int(m[1])]=center(port.getBPins()[0].getBoxes()[0])
legs=[[] for _ in range(5)]
for bit in range(1057):
    last=source[bit]
    for r in range(4):
        dest,launch=by_rank[r][bit]
        legs[r].append(dist(last,dest))
        last=launch
    legs[4].append(dist(last,ends[bit]))
print(json.dumps({"units":"um","file":os.environ["ODB"].split("/")[-1],"manhattan_pin_center_legs":[stats(x) for x in legs],"metric":"Placement-only; excludes routing detours and inserted buffers."}))
