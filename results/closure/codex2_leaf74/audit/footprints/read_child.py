import hashlib
import json
import os
from pathlib import Path

import odb

master = os.environ["CHECK_MASTER"]
file = Path("/db.odb")
expected_sha = os.environ["CHECK_SHA"]
h = hashlib.sha256()
with file.open("rb") as f:
    for chunk in iter(lambda: f.read(4 << 20), b""):
        h.update(chunk)
if h.hexdigest() != expected_sha:
    raise RuntimeError("core ODB mismatch")
db = odb.dbDatabase.create()
odb.read_db(db, str(file))
block = db.getChip().getBlock()
def box(rect):
    return [rect.xMin(), rect.yMin(), rect.xMax(), rect.yMax()]
r = dict(master=master, odb_sha256=h.hexdigest(), block=block.getName(), dbu_um=block.getDbUnitsPerMicron(),
         die_dbu=box(block.getDieArea()), memories=[])
for inst in block.getInsts():
    cell = inst.getMaster().getName()
    if cell.startswith("ot_sram_"):
        r["memories"].append(dict(inst=inst.getName(), master=cell, orient=inst.getOrient(),
                                  bbox_dbu=box(inst.getBBox()), xy_dbu=inst.getLocation()))
Path(f"/out/{master}.json").write_text(json.dumps(r, indent=2) + "\n")
