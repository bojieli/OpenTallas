import json
import os
from pathlib import Path

import odb

db = odb.dbDatabase.create()
odb.read_db(db, os.environ["PLACED_DB"])
block = db.getChip().getBlock()
dbu = block.getDbUnitsPerMicron()
reference = json.load(open("/views/views.json"))["views"][block.getName()]["pins"]
observed = {}
for term in block.getBTerms():
    shapes = []
    for pin in term.getBPins():
        for box in pin.getBoxes():
            shapes.append([box.getTechLayer().getName(), *[round(c/dbu, 5) for c in
                          (box.xMin(), box.yMin(), box.xMax(), box.yMax())]])
    observed[term.getName()] = sorted(shapes)
missing = sorted(set(reference)-set(observed))
signal = {k for k, v in reference.items() if v["use"] not in ("POWER","GROUND")}
bad = sorted(k for k in signal if sorted(reference[k]["rects"]) != observed.get(k))
stats = dict(design=block.getName(), dbu=dbu, database=os.environ["PLACED_DB"], placed_instances=len(block.getInsts()),
             missing_terms=missing, signal_terms=len(signal), signal_rectangles_differ=len(bad),
             examples=[dict(pin=k, expected=reference[k]["rects"], actual=observed.get(k)) for k in bad[:5]],
             supply_shapes={k:dict(expected=len(v["rects"]), actual=len(observed.get(k,[])),
                                    exact=sorted(v["rects"])==observed.get(k)) for k,v in reference.items() if k not in signal})
Path("/lane/probe.json").write_text(json.dumps(stats,indent=1)+"\n")
print(stats)
