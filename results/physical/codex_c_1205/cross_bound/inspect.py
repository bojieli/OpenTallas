"""Verify the crossing pin sites and collect placed station-to-station reach."""
import collections
import json
import os
import re
from pathlib import Path
from openroad import Tech, Design

tech=Tech()
design=Design(tech)
design.readDb(os.environ["ODB"])
block=design.getBlock()
units=block.getDbUnitsPerMicron()
def rect(obj):
    bb=obj.getBBox()
    return [bb.xMin(),bb.yMin(),bb.xMax(),bb.yMax()]
pins=json.loads(Path("/work/pins.json").read_text())
bad=[]
counts=collections.Counter()
for p in pins:
    name = p["bus"] if p["bit"] is None else f"{p['bus']}[{p['bit']}]"
    term = block.findBTerm(name)
    x,y=(round(p[k]*units) for k in ("x","y"))
    if not any(r.getTechLayer().getName()==p["layer"] and r.xMin()<=x<=r.xMax()
               and r.yMin()<=y<=r.yMax() for bp in term.getBPins() for r in bp.getBoxes()):
        bad.append(name)
    counts[p["bus"]]+=1
ranks=collections.Counter()
names=collections.defaultdict(list)
for inst in block.getInsts():
    master=inst.getMaster()
    n=inst.getName().replace("\\","")
    if not master.getName().startswith("DFF"):
        continue
    if "u_cross" in n or "u_lpad" in n or "u_bin" in n:
        stem=n.split("[",1)[0]
        ranks[stem]+=1
        if len(names[stem])<2:
            names[stem].append(n)
obs={i.getName():rect(i) for i in block.getInsts() if i.getName().startswith("obs_")}
data={"database":Path(os.environ["ODB"]).name,"pin_counts":counts,"bad_pin_count":len(bad),"bad_pins":bad,
      "obstacles_dbu":obs,"landing_macro_dbu":rect(block.findInst("u_cl")),
      "rank_cells":ranks,"rank_samples":names}
Path(os.environ["RESULT"]).write_text(json.dumps(data,indent=2)+"\n")
assert len(obs)==16 and not bad
