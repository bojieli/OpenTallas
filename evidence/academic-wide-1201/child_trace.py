"""Name the signed hd_tile child shapes within 120 nm of T2 router markers."""

import json
from pathlib import Path
import sys

import odb

from block_metal import orient_xy

db = odb.dbDatabase.create()
odb.read_db(db, sys.argv[1])
block = db.getChip().getBlock()
dbu = block.getDbUnitsPerMicron()
markers = json.loads(Path(sys.argv[2]).read_text())["markers"]
masters = {}

for marker in markers:
    marker["nearby_children"] = []
for inst in block.getInsts():
    master = inst.getMaster()
    if not master.isBlock():
        continue
    name = master.getName()
    if name not in masters:
        tagged = [("OBS", box) for box in master.getObstructions()]
        tagged.extend(
            (term.getName(), box)
            for term in master.getMTerms()
            for pin in term.getMPins()
            for box in pin.getGeometry()
        )
        masters[name] = [
            (label, box) for label, box in tagged if box.getTechLayer() is not None
        ]
    orient = inst.getOrient()
    x, y = inst.getLocation()
    corners = [
        orient_xy(orient, x, y)
        for x in (0, master.getWidth())
        for y in (0, master.getHeight())
    ]
    x -= min(corner[0] for corner in corners)
    y -= min(corner[1] for corner in corners)
    for label, box in masters[name]:
        layer = box.getTechLayer().getName()
        ax, ay = orient_xy(orient, box.xMin(), box.yMin())
        bx, by = orient_xy(orient, box.xMax(), box.yMax())
        shape = x + min(ax, bx), y + min(ay, by), x + max(ax, bx), y + max(ay, by)
        for marker in markers:
            if marker["layer"] != layer:
                continue
            u, v, U, V = (round(p * dbu) for p in marker["local_um"])
            h = round(0.120 * dbu)
            p, q, P, Q = shape
            if min(P, U + h) > max(p, u - h) and min(Q, V + h) > max(q, v - h):
                marker["nearby_children"].append(
                    dict(
                        instance=inst.getName(),
                        master=name,
                        feature=label,
                        exact_overlap=min(P, U) > max(p, u) and min(Q, V) > max(q, v),
                        shape_um=[p / dbu for p in shape],
                    )
                )
print(json.dumps({"markers": markers}, indent=2))
