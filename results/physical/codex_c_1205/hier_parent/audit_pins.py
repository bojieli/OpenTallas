"""Check every emitted physical pin rectangle against the persisted D1/strap overlay."""
import json
import os
import re
from pathlib import Path
import odb
from openroad import Design,Tech
tech=Tech()
d=Design(tech)
root=Path("/work")
d.readDb(os.environ["HIER_DB"])
b=d.getBlock()
pins={}
for line in (root/"io.tcl").read_text().splitlines():
    m=re.match(r"place_pin -pin_name \{?([^}\s]+)\}? -layer (\w+) -location \{([^ ]+) ([^}]+)\} -pin_size \{([^ ]+) ([^}]+)\}",line)
    if not m: continue
    n,l,*geom=m.groups()
    pins[n]=(l,*map(float,geom))
dbu=b.getDbUnitsPerMicron()
errors=[]
supplies=0
for bt in b.getBTerms():
    n=bt.getName()
    if bt.getSigType() in ("POWER","GROUND"):
        supplies+=1;continue
    if n not in pins:
        errors.append((n,"missing plan"));continue
    l,x,y,w,h=pins.pop(n)
    exp=tuple(round(a*dbu) for a in (x-w/2,y-h/2,x+w/2,y+h/2))
    boxes=[(box.getTechLayer().getName(),(box.xMin(),box.yMin(),box.xMax(),box.yMax())) for bp in bt.getBPins() for box in bp.getBoxes()]
    if len(boxes)!=1 or boxes[0][0]!=l or max(abs(a-c) for a,c in zip(exp,boxes[0][1]))>1: errors.append((n,l,exp,boxes))
errors.extend((n,"missing BTerm") for n in pins)
result={"bterms":len(b.getBTerms()),"supplies":supplies,"signal":len(b.getBTerms())-supplies,"errors":len(errors),"examples":errors[:12]}
print(json.dumps(result))
(root/"pin_audit.json").write_text(json.dumps(result,indent=2))
if errors: raise RuntimeError("D1 physical pin audit")
