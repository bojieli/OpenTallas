"""Compare the physical three-input strip pins independently to D1 and the receiving column."""
import collections
import hashlib
import json
import os
import re
from pathlib import Path
from openroad import Design, Tech

odb=Path(os.environ["ODB"])
tech=Tech()
design=Design(tech)
design.readDb(str(odb))
block=design.getBlock()
units=block.getDbUnitsPerMicron()
width=block.getDieArea().xMax()/units
counts=collections.Counter()
errors=[]
def verify(bus,bit,layer,x,y,edge):
    term=block.findBTerm(f"{bus}[{bit}]" if bit is not None else bus)
    counts[bus]+=1
    x,y=round(x*units),round(y*units)
    rects=[rect for pin in term.getBPins() for rect in pin.getBoxes()] if term else []
    if not any(r.getTechLayer().getName()==layer and r.xMin()<=x<=r.xMax() and r.yMin()<=y<=r.yMax()
               and (edge!="W" or r.xMin()==0) and (edge!="E" or r.xMax()==block.getDieArea().xMax())
               for r in rects):
        errors.append([bus,bit,layer,x,y])
busmap={"ft6_i":"ft6_i_i","i_ectl_Q_N_tN":"i_ectl_tN_i","i_ectl_Q_N_eN":"i_ectl_eN_i"}
for name,bit,layer,x,y,edge in json.loads(Path("/in/d1_external.json").read_text()):
    verify(busmap[name],bit,layer,x,y,edge)
for p in json.loads(Path("/col/pins.json").read_text())["pins"]:
    m=re.fullmatch(r"(a_be0|a_be1|a_bt|b_ft6)_i\[(\d+)\]",p["name"])
    if m:
        assert p["x"]==0
        bus,bit=m[1],int(m[2])
        if bus.startswith("a_be"):
            bit+=16*int(bus[-1])
            bus="a_be"
        verify(bus+"_o",bit,p["layer"],width,p["y"],"E")
macro_boxes={}
for inst in block.getInsts():
    if inst.getMaster().isBlock():
        b=inst.getBBox()
        macro_boxes[inst.getName()]=[v/units for v in (b.xMin(),b.yMin(),b.xMax(),b.yMax())]
assert len(macro_boxes)==2 and sum(counts.values())==5298
h=hashlib.sha256()
with odb.open("rb") as f:
    for chunk in iter(lambda:f.read(1<<20),b""):
        h.update(chunk)
Path("/out/audit.json").write_text(json.dumps(dict(odb=odb.name,sha256=h.hexdigest(),counts=counts,errors=errors,
    macros_um=macro_boxes,pins_total=len(block.getBTerms())),indent=2)+"\n")
assert not errors,errors[:3]
