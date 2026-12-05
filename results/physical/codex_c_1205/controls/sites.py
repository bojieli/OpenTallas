"""Plan optional count-strap sites and record their geometric provenance on a D1 parent."""
import json
import os
import re
from pathlib import Path
from openroad import Design, Tech

out = Path(os.environ["OUT"])
tech = Tech()
db = Design(tech)
db.readDb(os.environ["ODB"])
block = db.getBlock()
u = block.getDbUnitsPerMicron()
ports = {}
line_re = re.compile(r"place_pin -pin_name (\S+) -layer (\w+) -location \{([^}]+)\} -pin_size \{([^}]+)\}")
for line in Path(os.environ["IO_TCL"]).read_text().splitlines():
    hit = line_re.match(line)
    if hit:
        name, layer, xy, size = hit.groups()
        ports[name.strip("{}")] = (layer, *map(float, xy.split()), *map(float, size.split()))
def bbox(obj):
    b = obj.getBBox()
    return [v / u for v in (b.xMin(), b.yMin(), b.xMax(), b.yMax())]
def distance(x, y, rect):
    lx, ly, ux, uy = rect
    return max(lx-x, 0, x-ux) + max(ly-y, 0, y-uy)
def snap(v):
    return round(.032 + .064 * round((v-.032)/.064), 3)
macros = [bbox(i) for i in block.getInsts() if i.getMaster().isBlock()]
blocked = [[x-w/2,y-h/2,x+w/2,y+h/2] for layer,x,y,w,h in ports.values() if layer=="M7"]
rows, evidence, tcl = {}, [], []
for term in sorted(block.getBTerms(), key=lambda t:t.getName()):
    name = term.getName()
    if not name.startswith("strap_ca_"):
        continue
    match = re.fullmatch(r"(.*)\[(\d+)\]", name)
    bus, bit = (match[1], int(match[2])) if match else (name, 0)
    anchor = "cland_tstart_in"
    if bus.startswith("strap_ca_k_"):
        anchor = "fclk_in_" + bus.removeprefix("strap_ca_k_")
    _, ax, ay, _, _ = ports[anchor]
    targets = [bbox(t) for t in term.getNet().getITerms() if t.getInst().getMaster().isBlock()]
    if targets:
        ax = sum((r[0]+r[2])/2 for r in targets)/len(targets)
        ay = sum((r[1]+r[3])/2 for r in targets)/len(targets)
    choices=[]
    # Search a 1.28 um lattice around the consumer. A 2 um macro halo also protects the via access.
    for dx in range(-52,53):
        for dy in range(-52,53):
            x,y=snap(ax+1.28*dx),snap(ay+1.28*dy)
            if not 4.32<x<1490.4 or not 4.32<y<1516.32:
                continue
            gap=abs(ax-x)+abs(ay-y)
            choices.append((gap,x,y))
    for gap,x,y in sorted(choices):
        if any(distance(x,y,r)<2.24 for r in macros) or any(distance(x,y,r)<1.08 for r in blocked):
            continue
        blocked.append([x-.016,y-.384,x+.016,y+.384])
        break
    else:
        raise ValueError(name)
    rows.setdefault(bus,{})[bit]=[x,y]
    evidence.append(dict(name=name,reference="hard macro pin rectangle" if targets else anchor,
        anchor_um=[ax,ay],gap_um=round(gap,3),site_um=[x,y],hard_pin_rects_um=targets))
    tcl.append(f"place_pin -pin_name {{{name}}} -layer M7 -location {{{x:.4f} {y:.4f}}} -pin_size {{0.0320 0.7680}}")
assert len(rows)==8 and len(tcl)==38
patch={k:dict(layer="M7",sites_um=[v[i] for i in range(len(v))]) for k,v in rows.items()}
(out/"strap_overlay.json").write_text(json.dumps(patch,indent=2)+"\n")
(out/"strap_sites.tcl").write_text("\n".join(tcl)+"\n")
(out/"strap_sites.json").write_text(json.dumps(evidence,indent=2)+"\n")
print(len(tcl), "sites",sum(bool(row["hard_pin_rects_um"]) for row in evidence),"hard pin anchors")
