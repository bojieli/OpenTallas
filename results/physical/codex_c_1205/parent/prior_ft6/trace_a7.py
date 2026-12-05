"""Trace the logic-equivalent ft6[36] data path through the rerouted buffer tree."""
import json
from pathlib import Path
from openroad import Design,Tech
root=Path("/out")
old=next(iter(json.loads((root/"logic.json").read_text()).values()))
worker=[477660,10830,481650,14820]
tech=Tech()
design=Design(tech)
design.readDb("/in/5_1_grt.odb")
blk=design.getBlock()
(src,srct,sm),=old["logic_upstream"]
(dst,dstt,dm),=old["logic_downstream"]
def rect(r): return [r.xMin(),r.yMin(),r.xMax(),r.yMax()]
def intersect(a,b):return a[0]<b[2] and a[1]<b[3] and b[0]<a[2] and b[1]<a[3]
def port(inst,pin):
    i=blk.findInst(inst)
    if not i:raise ValueError(f"missing instance {inst}")
    return i.findITerm(pin)
source=port(src,srct); dest=port(dst,dstt)
results=[]
stack=[(source.getNet(),[],set())]
while stack:
    net,prior,visited=stack.pop()
    if net.getId() in visited:continue
    for it in net.getITerms():
        if it.getMTerm().getIoType()!="INPUT":continue
        inst=it.getInst()
        gs=[[g.getLayer().getName(),rect(g.getBox())] for g in net.getGuides()]
        rec={"net":net.getName(),"sink":inst.getName(),"sink_type":inst.getMaster().getName(),"sink_pin":it.getMTerm().getName(),"pin_box":rect(it.getBBox()),"guides":gs}
        path=prior+[rec]
        if it.getId()==dest.getId():
            results.append(path)
        elif inst.getMaster().getName().startswith(("BUF","INV","HB")):
            for out in inst.getITerms():
                if out.getMTerm().getIoType()=="OUTPUT" and out.getNet():
                    stack.append((out.getNet(),path,visited|{net.getId()}))
assert len(results)==1,len(results)
guides=[(r["net"],g,b) for r in results[0] for g,b in r["guides"]]
doc={"source":[src,srct,rect(source.getBBox())],"destination":[dst,dstt,rect(dest.getBBox())],"worker":worker,"path":results[0],"guides":len(guides),"guide_hits":[r for r in guides if intersect(r[2],worker)]}
(root/"a7_path.json").write_text(json.dumps(doc,indent=1)+"\n")
