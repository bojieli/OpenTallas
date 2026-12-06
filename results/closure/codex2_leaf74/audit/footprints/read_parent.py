import json
from pathlib import Path
import odb
db = odb.dbDatabase.create()
odb.read_db(db,"/db.odb")
block = db.getChip().getBlock()
selected = json.loads(Path("/kit/bound_macro_paths.json").read_text())["rows"]
boxes={}
for r in selected:
    inst=block.findInst(r["physical_inst"])
    if not inst or inst.getMaster().getName()!=r["physical_master"]:
        raise ValueError(r)
    b=inst.getBBox()
    boxes[r["physical_inst"]]=[b.xMin(), b.yMin(), b.xMax(), b.yMax()]
Path("/out/odb-reference.json").write_text(json.dumps(dict(boxes=boxes,dbu_um=block.getDbUnitsPerMicron()), indent=2)+"\n")
