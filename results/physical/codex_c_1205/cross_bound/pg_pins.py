"""Check all rectangular block-terminal shapes for positive-area overlap with PDN wires."""
import collections
import json
import os
from pathlib import Path
from openroad import Design,Tech

tech=Tech()
design=Design(tech)
design.readDb(os.environ["ODB"])
block=design.getBlock()
slab=2000
index=collections.defaultdict(list)
groups=collections.defaultdict(set)
checked=0
for term in block.getBTerms():
    if term.getSigType() in ("GROUND","POWER"):
        continue
    for pin in term.getBPins():
        for rect in pin.getBoxes():
            layer=rect.getTechLayer().getName()
            bounds=rect.xMin(),rect.yMin(),rect.xMax(),rect.yMax()
            for bucket in range(bounds[0]//slab,bounds[2]//slab+1):
                index[layer,bucket].append((term.getName(),bounds))
                groups[layer].add(bucket)
            checked+=1
collisions=set()
for net in (block.findNet("VDD"),block.findNet("VSS")):
    for swire in net.getSWires():
        for wire in swire.getWires():
            if wire.isVia():
                continue
            layer=wire.getTechLayer().getName()
            if layer not in groups:
                continue
            x0,y0,x1,y1=wire.xMin(),wire.yMin(),wire.xMax(),wire.yMax()
            for bucket in groups[layer]:
                if not x0//slab<=bucket<=x1//slab:
                    continue
                for name,(a,b,c,d) in index[layer,bucket]:
                    if x0<c and x1>a and y0<d and y1>b:
                        collisions.add((name,net.getName(),layer))
report={"signal_shapes":checked,"overlaps":sorted(collisions),"count":len(collisions),
        "scope":"Same-layer positive-area overlap with PDN wire rectangles. Via and rule spacing are excluded."}
Path(os.environ["RESULT"]).write_text(json.dumps(report,indent=2)+"\n")
