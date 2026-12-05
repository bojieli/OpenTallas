from pathlib import Path
import re
import sys
from openroad import Design, Tech
sys.path.insert(0, "/work")
import payload_seed as seed

def key(inst):
    m = re.fullmatch(r"u_bound\.u_ft_ft1_o_(\d+)/eq\$_DFF.*", inst.getName().replace(chr(92), ""))
    return int(m[1]) if m and inst.getMaster().getName().startswith("DFF") else None

seed.payload_key = key
tech = Tech()
design = Design(tech)
design.evalTclString("read_db /work/input.odb")
block = design.getBlock()
regs = {key(i): i for i in block.getInsts() if key(i) is not None}
assert sorted(regs) == list(range(8)), sorted(regs)
seen = set()
with open("/work/move.tcl", "w") as out:
    for stage in range(1,8):
        start, cells = seed.trace(regs[stage], stage-1)
        positions = [start.getLocation()] + [block.findInst(n).getLocation() for n in cells] + [regs[stage].getLocation()]
        targets = list(seed.spaced_locations(positions[0], positions[-1], len(cells)))
        length = lambda xy: sum(abs(a[0]-b[0])+abs(a[1]-b[1]) for a,b in zip(xy,xy[1:]))/block.getDbUnitsPerMicron()
        print("EQ_GEOMETRY",stage-1,stage,len(cells),length(positions),length([positions[0],*targets,positions[-1]]))
        for name, (x,y) in zip(cells, targets):
            assert name not in seen, name
            seen.add(name)
            print("[$block findInst {"+name+"}] setLocation",x,y,file=out)
print("EQ_MOVES",len(seen))
