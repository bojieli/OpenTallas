"""Replace the east-side FT0 down-and-back run with two wide monotone stations."""
import re
from openroad import Design, Tech
tech = Tech()
design = Design(tech)
design.evalTclString("read_db starting.odb")
block = design.getBlock()
pattern = re.compile(r"^u_bound\.u_ft_ft0_o_([1-4])/(?:q\[(\d+)\]|eq)\$_DFF")
groups = {}
for inst in block.getInsts():
    match = pattern.match(inst.getName().replace(chr(92), ""))
    if match and inst.getMaster().getName().startswith("DFF"):
        stage, bit = match.groups()
        groups.setdefault(int(bit) if bit is not None else -1, {})[int(stage)] = inst
assert len(groups) == 1369
with open("reposition.tcl","w") as out:
    for bit, cells in groups.items():
        assert set(cells) == {1,2,3,4}
        x1,y1 = cells[1].getLocation()
        x4,y4 = cells[4].getLocation()
        for stage in (2,3):
            frac=(stage-1)/3
            x=round(x1+frac*(x4-x1))+(bit%32)*2400
            y=round(y1+frac*(y4-y1))
            assert 1267000<x<1438000 and y4<y<y1
            print("set i [$block findInst {"+cells[stage].getName()+"}]",file=out)
            print("$i setPlacementStatus PLACED",file=out)
            print("$i setLocation",x,y,file=out)
