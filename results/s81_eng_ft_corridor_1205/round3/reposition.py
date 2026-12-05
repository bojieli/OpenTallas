"""Distribute the four intermediate stations on a monotone path below the E macro."""
import re
from openroad import Design, Tech
tech = Tech()
design = Design(tech)
design.evalTclString("read_db starting.odb")
block = design.getBlock()
pattern = re.compile(r"^u_bound\.u_ft_ft0_o_([4-9])/(?:q\[(\d+)\]|eq)\$_DFF")
groups = {}
for inst in block.getInsts():
    match = pattern.match(inst.getName().replace(chr(92), ""))
    if match and inst.getMaster().getName().startswith("DFF"):
        stage, bit = match.groups()
        groups.setdefault(bit, {})[int(stage)] = inst
assert len(groups) == 1369
with open("reposition.tcl", "w") as out:
    for bit, cells in groups.items():
        assert set(cells) == set(range(4, 10))
        x0, y0 = cells[4].getLocation()
        x1, y1 = cells[9].getLocation()
        corner = 840000
        assert x0 > corner > x1 and y1 > y0
        first = x0 - corner
        second = corner - x1 + y1 - y0
        for stage in range(5, 9):
            distance = (stage - 4) * (first + second) / 5
            if distance <= first:
                x, y = x0 - distance, y0
            else:
                frac = (distance - first) / second
                x, y = corner + frac * (x1 - corner), y0 + frac * (y1 - y0)
            inst = cells[stage]
            print("set i [$block findInst {" + inst.getName() + "}]", file=out)
            print("$i setPlacementStatus PLACED", file=out)
            print("$i setLocation", round(x), round(y), file=out)
