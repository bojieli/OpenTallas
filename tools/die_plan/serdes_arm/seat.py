# CODEX-R 12-05 (serdes capture-skew ECO "arm4"), packaged verbatim by SERDES-ECO 12-06; see run.py.
"""Seat ECO chains on contiguous empty row sites, keeping every existing instance fixed."""
import bisect
import csv
import sys
from collections import defaultdict
from pathlib import Path
import odb

seed, plan, output = map(Path,sys.argv[1:4])
db=odb.dbDatabase.create()
odb.read_db(db,str(seed))
block=db.getChip().getBlock()
rows=list(block.getRows())
pitch=rows[0].getSite().getWidth()
height=rows[0].getSite().getHeight()
x0=min(r.getBBox().xMin() for r in rows)
free=defaultdict(int)
orient={}
for r in rows:
    bb=r.getBBox()
    assert r.getSite().getWidth()==pitch and r.getSite().getHeight()==height
    left,rem=divmod(bb.xMin()-x0,pitch)
    n,tail=divmod(bb.xMax()-bb.xMin(),pitch)
    assert rem==tail==0
    y=bb.yMin()
    assert orient.get(y,r.getOrient())==r.getOrient()
    orient[y]=r.getOrient()
    free[y] |= ((1<<n)-1)<<left
ys=sorted(free)
def block_box(bb):
    lo=max(0,(bb.xMin()-x0)//pitch)
    hi=max(0,-((x0-bb.xMax())//pitch))
    if lo>=hi: return
    mask=~(((1<<(hi-lo))-1)<<lo)
    for y in ys[bisect.bisect_right(ys,bb.yMin()-height):bisect.bisect_left(ys,bb.yMax())]:
        free[y] &= mask

targets=list(csv.reader(plan.open(),delimiter="\t"))
names={r[1] for r in targets}
instances={}
for i in block.getInsts():
    bb=i.getBBox()
    block_box(bb)
    name=i.getName().replace(r"\[","[").replace(r"\]","]").replace(r"\/","/")
    if name in names:
        if name in instances: raise ValueError(name)
        instances[name]=i
for bl in block.getBlockages():
    if not bl.isSoft(): block_box(bl.getBBox())
widths={}
for row in targets:
    for m in row[3].split(","):
        if m not in widths:
            master=db.findMaster(m)
            widths[m],rem=divmod(master.getWidth(),pitch)
            assert not rem and master.getHeight()==height
with output.open("w") as f:
    for k,(kind,inst,pin,chain) in enumerate(targets):
        ms=chain.split(","); w=sum(widths[m] for m in ms)
        rect=instances[inst].findITerm(pin).getBBox()
        cx=(rect.xMin()+rect.xMax())//2
        cy=(rect.yMin()+rect.yMax())//2
        ideal=max(0,round((cx-x0)/pitch-w/2))
        radius=35*db.getTech().getDbUnitsPerMicron()
        best=None
        for y in ys[bisect.bisect_left(ys,cy-radius):bisect.bisect_right(ys,cy+radius)]:
            if best and abs(y+height/2-cy)>best[0]: continue
            first=max(ideal-radius//pitch,0)
            length=ideal+radius//pitch-first+1
            region=(free[y]>>first) & ((1<<(length+w))-1)
            starts=region
            for offset in range(1,w): starts &= region>>offset
            if not starts: continue
            left=starts & ((1<<(ideal-first+1))-1)
            right=starts>>(ideal-first)
            choices=[]
            if left: choices.append(first+left.bit_length()-1)
            if right: choices.append(ideal+(right & -right).bit_length()-1)
            for col in choices:
                dist=abs(x0+(col+w/2)*pitch-cx)+abs(y+height/2-cy)
                item=(dist,y,col)
                if dist<=radius and (best is None or item<best): best=item
        if best is None: raise ValueError(f"no contiguous {w} sites within 35 um of {inst}/{pin}")
        _,y,col=best
        free[y] &= ~(((1<<w)-1)<<col)
        for j,m in enumerate(ms):
            print(f"ot_cs_{kind}_{k}_{j}",x0+col*pitch,y,orient[y],sep="\t",file=f)
            col+=widths[m]
print("SEATED",len(targets),"chains")
