"""Check only fixed-ranked registers against actual fixed physical cells and each other."""
from collections import defaultdict, Counter
from openroad import Design, Tech
import json,os

t=Tech(); d=Design(t);d.readDb(os.environ["ODB"]); b=d.getBlock()
fixed=defaultdict(list); ranks=[];other=[]
def box(i):
    p=i.getBBox();return (p.xMin(),p.yMin(),p.xMax(),p.yMax())
for i in b.getInsts():
    n=i.getName()
    if i.getPlacementStatus() not in ('FIRM','LOCKED','COVER'):continue
    bounds=box(i)
    if n.startswith(("u_ft6_rank_","u_ft_ft6_o_0/")):
        ranks.append((n,bounds));continue
    other.append((n,bounds,i.getMaster().getName()))
for name,(x,y,z,w),master in other:
    for bin_y in range(y//270, (w-1)//270+1):
        fixed[bin_y].append((x,y,z,w,name,master))
conflicts=Counter(); hits=set()
for name,(x,y,z,w) in ranks:
    bins=range(y//270,(w-1)//270+1)
    seen=set()
    for bin_y in bins:
        for x0,y0,x1,y1,other_name,master in fixed[bin_y]:
            if other_name in seen or min(z,x1)<=max(x,x0) or min(w,y1)<=max(y,y0):continue
            seen.add(other_name);conflicts[master]+=1; hits.add(name)
        fixed[bin_y].append((x,y,z,w,name,"other_rank_ff"))
print(json.dumps(dict(fixed_ranks=len(ranks),other_fixed=len(other),rank_conflicts=len(hits),pairs_by_other_master=conflicts)))
