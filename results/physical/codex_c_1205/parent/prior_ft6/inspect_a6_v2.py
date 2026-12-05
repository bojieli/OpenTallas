import json
from collections import Counter
from pathlib import Path
from openroad import Tech,Design
box0=[477660,10830,481650,14820]
target="u_bound.u_ft_ft6_o_0/net259162"
def overlaps(a,b):
    return a[0]<b[2] and a[1]<b[3] and b[0]<a[2] and b[1]<a[3]
def box(z):
    return [z.xMin(),z.yMin(),z.xMax(),z.yMax()]
tech=Tech()
design=Design(tech)
design.readDb("/in/5_1_grt.odb")
block=design.getBlock()
def describe(n):
    return dict(net=n.getName(),terminals=[[t.getInst().getName(),t.getInst().getMaster().getName(),t.getMTerm().getName(),box(t.getBBox())] for t in n.getITerms()],guides=[[g.getLayer().getName(),box(g.getBox())] for g in n.getGuides()])
def ends(net,backwards):
    pending=[net]
    seen=set()
    result=[]
    while pending:
        current=pending.pop()
        if current.getId() in seen:
            continue
        seen.add(current.getId())
        for term in current.getITerms():
            dir=term.getMTerm().getIoType()
            if dir!=("OUTPUT" if backwards else "INPUT"):
                continue
            inst=term.getInst()
            master=inst.getMaster().getName()
            if master.startswith(("BUF","INV","HB")):
                opposite=("INPUT" if backwards else "OUTPUT")
                candidates=[p.getNet() for p in inst.getITerms() if p.getMTerm().getIoType()==opposite and p.getNet()]
                if candidates:
                    pending.extend(candidates)
                    continue
            result.append([inst.getName(),term.getMTerm().getName(),master])
    return result
rows={}
if block.findNet(target):
    rows[target]=describe(block.findNet(target))
    rows[target]["logic_upstream"]=ends(block.findNet(target),True)
    rows[target]["logic_downstream"]=ends(block.findNet(target),False)
ctx={}
layer_counts=Counter()
with open("/in/route.guide") as file:
    hit=None
    for line in file:
        line=line.rstrip()
        if line=="(" or line==")":
            continue
        parts=line.split(" ")
        if len(parts)==1:
            net=line
            continue
        if len(parts)!=5:
            raise ValueError(line)
        x0,y0,x1,y1,l=parts
        b=[int(x0),int(y0),int(x1),int(y1)]
        if overlaps(b,box0):
            layer_counts[l]+=1
            ctx.setdefault(net,[]).append([l,b])
ft={k:v for k,v in ctx.items() if "u_ft_ft6_o_0/" in k}
if Path("/out/peers.json").exists():
    for inst, pin in json.loads(Path("/out/peers.json").read_text()):
        i=block.findInst(inst)
        if i and i.findITerm(pin) and i.findITerm(pin).getNet():
            n=i.findITerm(pin).getNet()
            rows[n.getName()]=describe(n)
for k in ft:
    n=block.findNet(k)
    if n and len(ft)<=45:
        rows[k]=describe(n)
pg=[]
for netname in ("VDD","VSS"):
    n=block.findNet(netname)
    if n is None: continue
    for w in n.getSWires():
        for sb in w.getWires():
            b=box(sb)
            if overlaps(b,box0):
                layer=sb.getTechLayer()
                pg.append([netname,layer.getName() if layer else "VIA",b])
Path("/out/diagnose.json").write_text(json.dumps(dict(worker=box0,target=target,rows=rows,guide_hits=ctx,ft6_hits=ft,layers=layer_counts,pg=pg)))
