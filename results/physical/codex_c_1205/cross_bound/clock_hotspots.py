"""Map interim congestion markers and clock net pins to concrete macro footprints."""
import collections
import json
import os
from pathlib import Path
import re
from openroad import Design, Tech
tech = Tech()
design = Design(tech)
design.readDb(os.environ["ODB"])
b = design.getBlock()
dbu = b.getDbUnitsPerMicron()
def bbox(obj):
    bb = obj.getBBox()
    return [round(v/dbu, 3) for v in (bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax())]
macros = {i.getName(): bbox(i) for i in b.getInsts() if i.getMaster().isBlock()}
nets = {}
for item in Path(os.environ["CONG"]).read_text().split("violation type: ")[1:]:
    net = re.search(r"srcs:\s+net:(\S+)", item)[1]
    coords = list(map(float, re.search(r"bbox = \(([\d.]+), ([\d.]+)\) - \(([\d.]+), ([\d.]+)\)", item).groups()))
    cx, cy = (coords[0] + coords[2])/2, (coords[1] + coords[3])/2
    which = [n for n,(x0,y0,x1,y1) in macros.items() if x0 <= cx <= x1 and y0 <= cy <= y1]
    record = nets.setdefault(net, {"markers":0, "inside_macro":collections.Counter(), "endpoints":[]})
    record["markers"] += 1
    record["inside_macro"].update(which or ["no macro"])
for net, record in nets.items():
    for p in b.findNet(net).getITerms():
        i = p.getInst()
        record["endpoints"].append([i.getName(), p.getMTerm().getName(), bbox(i)])
Path(os.environ["OUT"]).write_text(json.dumps(nets, indent=2))
