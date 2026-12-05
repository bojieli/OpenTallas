"""Restore electrically independent copies of the identical FT6 reader-reset flop before CTS."""
import bisect
import collections
import json
import os
import re
from pathlib import Path
import odb
from openroad import Design, Tech

tech=Tech()
design=Design(tech)
design.readDb(os.environ["ODB"])
blk=design.getBlock()
dbu=blk.getDbUnitsPerMicron()
def rect(obj):
    a=obj.getBBox()
    return a.xMin(),a.yMin(),a.xMax(),a.yMax()
def sigpin(t):
    return t.getMTerm().getName()
def flop_source(pin):
    parity=0
    net=pin.getNet()
    for _ in range(12):
        outputs=[i for i in net.getITerms() if i.getIoType()=="OUTPUT" and i.getSigType() not in ("POWER","GROUND")]
        if len(outputs)!=1: raise RuntimeError((net.getName(),"driver count",len(outputs)))
        out=outputs[0]
        cell=out.getInst()
        typ=cell.getMaster().getName()
        if re.match(r"(?:S?DFF)",typ):
            return cell,sigpin(out),parity
        if not re.match(r"(?:BUF|INV)",typ): raise RuntimeError(("unexpected driver",cell.getName(),typ,net.getName()))
        parity^=typ.startswith("INV")
        inputs=[i for i in cell.getITerms() if i.getIoType()=="INPUT" and i.getSigType() not in ("POWER","GROUND")]
        if len(inputs)!=1: raise RuntimeError(("multiple buffer inputs",cell.getName()))
        net=inputs[0].getNet()
    raise RuntimeError("depth >12 in a pre-CTS reset branch")
def signature(cell):
    return {sigpin(t):t.getNet().getName() for t in cell.getITerms()
            if t.getIoType()=="INPUT" and t.getSigType() not in ("POWER","GROUND") and t.getNet()}
macro=next(i for i in blk.getInsts() if i.getMaster().getName()=="kv_cland_w1057_ew_94a44")
pins=[macro.findITerm(f"rst_xn[{j}]") for j in range(35)]
assert all(pins)
paths=[flop_source(p) for p in pins]
targets=[rect(p) for p in pins]
names=[cell.getName() for cell,_,_ in paths]
count=collections.Counter(names)
audit_only=os.getenv("AUDIT_ONLY")=="1"
manifest=Path(os.environ["RECORD"])
if audit_only:
    rec=json.loads(manifest.read_text())
    assert len(count)==35 and len(set(p.getNet().getName() for p in pins))==35
    for idx,(cell,out,parity) in enumerate(paths):
        want=rec["bits"][idx]
        assert (signature(cell),out,parity)==(want["inputs"],want["flop_output"],want["inversions_mod2"])
    print("FT6_RESET_REOPEN 35 independent flop drivers, all D/clock inputs and path polarities preserved")
    raise SystemExit
# Keep each pair east of the ring's literal M4 reset pin. Require vacant legal sites on real rows.
left=rect(macro)[2]+dbu
right=left+50*dbu
bottom=min(t[1] for t in targets)-25*dbu
top=max(t[3] for t in targets)+25*dbu
rows=collections.defaultdict(list)
for row in blk.getRows():
    l,y,r,u=rect(row)
    if bottom<=y<=top and r>left and l<right:
        rows[y].append((l,r,row.getSpacing(),row.getOrient()))
ys=sorted(rows)
occup=collections.defaultdict(list)
def add_box(box):
    l,b,r,t=box
    if l>=right or r<=left or b>top or t<bottom:return
    for y in ys[bisect.bisect_left(ys,b-400):bisect.bisect_left(ys,t)]:
        if y+270>b: occup[y].append((l,r))
for i in blk.getInsts():
    if i.getPlacementStatus() not in ("NONE","UNPLACED"):
        add_box(rect(i))
def place(cell,target,offset):
    xgoal=left+offset
    ygoal=(target[1]+target[3])//2
    w=cell.getMaster().getWidth()
    h=cell.getMaster().getHeight()
    for y in sorted(ys,key=lambda z:abs(z+h//2-ygoal)):
        for l,r,step,orient in rows[y]:
            low=max(l,left)
            high=min(r,right)-w
            first=l+max(0,(low-l+step-1)//step)*step
            for x in sorted(range(first,high+1,step),key=lambda z:abs(z-xgoal)):
                if any(x<R and L<x+w for L,R in occup[y]):continue
                cell.setOrient(orient);cell.setLocation(x,y);cell.setPlacementStatus("FIRM")
                bx=rect(cell)
                assert bx==(x,y,x+w,y+h),(cell.getName(),bx,x,y)
                add_box(bx)
                return ((bx[0]+bx[2])/2,(bx[1]+bx[3])/2)
    raise RuntimeError(("no vacant site within 50 um",cell.getName()))
def make_net(name):
    assert not blk.findNet(name)
    return odb.dbNet_create(blk,name)
def make_cell(name,master):
    assert not blk.findInst(name)
    cell=odb.dbInst_create(blk,master,name)
    for t in cell.getITerms():
        if t.getSigType() in ("POWER","GROUND") and not t.getNet():
            n=blk.findNet(sigpin(t))
            if n and n.getSigType()==t.getSigType(): t.connect(n)
    return cell
def driver(master):
    hits=[m for lib in blk.getDataBase().getLibs() for m in lib.getMasters() if m.getName()==master]
    assert len(hits)==1,(master,len(hits))
    return hits[0]
inv=driver("INVx2_ASAP7_75t_R")
rec={"source":os.environ["ODB"],"macro":macro.getName(),"before_unique_flops":len(count),"bits":[]}
for idx,(pin,(donor,out,parity),target) in enumerate(zip(pins,paths,targets)):
    control=signature(donor)
    assert not any(re.search(r"(^|[/.])clknet_",n) for n in control.values()),"apply before CTS"
    record={"bit":idx,"original_flop":donor.getName(),"flop_output":out,"inputs":control,"inversions_mod2":parity}
    if count[donor.getName()]>1:
        prefix=f"codex_ft6_reset_bit{idx:02d}"
        replica=make_cell(prefix+"_ff",donor.getMaster())
        for t in donor.getITerms():
            if t.getNet() and (t.getIoType()=="INPUT" or t.getSigType() in ("POWER","GROUND")):
                replica.findITerm(sigpin(t)).connect(t.getNet())
        state=make_net(prefix+"_state")
        replica.findITerm(out).connect(state)
        fp=place(replica,target,3*dbu)
        newnet=state
        if parity:
            buf=make_cell(prefix+"_inv",inv)
            buf.findITerm("A").connect(state)
            newnet=make_net(prefix+"_q")
            buf.findITerm("Y").connect(newnet)
            fp=place(buf,target,0)
        pin.disconnect();pin.connect(newnet)
        record["new_flop"]=replica.getName()
        record["last_driver_pin_manhattan_um"]=(abs(fp[0]-(target[0]+target[2])/2)+abs(fp[1]-(target[1]+target[3])/2))/dbu
    rec["bits"].append(record)
assert len({flop_source(p)[0].getName() for p in pins})==35
assert len({p.getNet().getName() for p in pins})==35
design.writeDb(os.environ["NEW_ODB"])
rec["new_flops"]=sum("new_flop" in j for j in rec["bits"])
rec["max_new_driver_distance_um"]=max((j.get("last_driver_pin_manhattan_um",0) for j in rec["bits"]),default=0)
manifest.write_text(json.dumps(rec,indent=2)+"\n")
print("FT6_RESET_RESTORE",rec["before_unique_flops"],"to 35; new flops",rec["new_flops"],"max driver distance um",rec["max_new_driver_distance_um"])
