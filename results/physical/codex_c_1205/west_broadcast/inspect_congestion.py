"""Identify concrete drivers and load populations on nets named by GRT's congestion report."""
from pathlib import Path
import collections
import json
import os
from openroad import Design, Tech
tech = Tech()
design = Design(tech)
design.readDb(os.environ["ODB"])
block = design.getBlock()
summary = {}
for name in os.environ["HOT_NETS"].split():
    net=block.findNet(name)
    if not net:
        summary[name]=None
        continue
    out=[]
    masters=collections.Counter()
    for pin in net.getITerms():
        if pin.getIoType()=="OUTPUT":
            out.append([pin.getInst().getName(),pin.getMTerm().getName(),pin.getInst().getMaster().getName()])
        else:
            masters[pin.getInst().getMaster().getName(),pin.getMTerm().getName()]+=1
    summary[name]=dict(drivers=out,bterms=[pin.getName() for pin in net.getBTerms()],sinks=sum(masters.values()),top=masters.most_common(8))
p=Path("/audit/hot_nets.json")
p.write_text(json.dumps(summary,indent=2)+"\n")
print(summary)
