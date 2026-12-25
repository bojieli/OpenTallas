"""Install original signal-terminal boxes on a copy of the placed candidate."""
import json
import os
from pathlib import Path
import odb

db = odb.dbDatabase.create()
odb.read_db(db, os.environ["PLACED_DB"])
block = db.getChip().getBlock()
dbu = block.getDbUnitsPerMicron()
reference = json.load(open("/views/views.json"))["views"][block.getName()]["pins"]
for name, info in reference.items():
    if info["use"] in ("POWER","GROUND"):
        continue
    term = block.findBTerm(name)
    assert term is not None
    for old_pin in list(term.getBPins()):
        odb.dbBPin.destroy(old_pin)
    pin = odb.dbBPin.create(term)
    for layer, *xy in info["rects"]:
        odb.dbBox.create(pin,db.getTech().findLayer(layer),*[round(v*dbu) for v in xy])
    pin.setPlacementStatus("FIRM")
odb.write_db(db, "/lane/fixed.odb")
