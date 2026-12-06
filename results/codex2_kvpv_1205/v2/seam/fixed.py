import odb
from pathlib import Path
import collections
db=odb.dbDatabase.create();odb.read_db(db,"/seed/4_cts.odb")
b=db.getChip().getBlock();counts=collections.Counter()
targets=tuple(f"u_bound.u_{n}" for dr,num in [("E",1),("W",3)] for n in [f"bout_o_vport_{dr}_N_vo/"] + [f"ist_o_vport_{dr}_N_vo_{j}/" for j in range(num)])
with Path("/out/fixed.tsv").open("w") as f:
 for i in b.getInsts():
    status=str(i.getPlacementStatus()); counts[status]+=1
    if status not in {"FIRM","LOCKED","COVER","FIXED"}: continue
    name=i.getName()
    if name.startswith(targets) and i.getMaster().getName().startswith("DFF"):continue
    bb=i.getBBox()
    if bb.xMax()<800000:continue
    print(name,bb.xMin(),bb.yMin(),bb.xMax(),bb.yMax(),sep="\t",file=f)
print(dict(counts))
