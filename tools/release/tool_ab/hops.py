# hops.py -- openroad -python: signal-net length census of one ODB (tool_ab.py measure).  env TAB_ODB, TAB_OUT.
# Per signal net (clock nets and nets with no instance pin excluded) the half perimeter of its pin boxes; after buffering and
# relay insertion one net is one hop.  Same code on both arms.
import json
import os

import odb

LIMIT_UM = 405.0
db = odb.dbDatabase.create()
odb.read_db(db, os.environ["TAB_ODB"])
block = db.getChip().getBlock()
dbu = float(block.getDbUnitsPerMicron())
lens = []
for net in block.getNets():
    if net.getSigType() != "SIGNAL" or net.isSpecial():
        continue
    its = net.getITerms()
    if any(i.getMTerm().getSigType() == "CLOCK" for i in its):
        continue
    xs, ys = [], []
    for it in its:
        b = it.getBBox()
        if it.getInst().isPlaced():
            xs.append((b.xMin() + b.xMax()) / 2)
            ys.append((b.yMin() + b.yMax()) / 2)
    for bt in net.getBTerms():
        b = bt.getBBox()
        xs.append((b.xMin() + b.xMax()) / 2)
        ys.append((b.yMin() + b.yMax()) / 2)
    if len(xs) >= 2:
        lens.append((max(xs) - min(xs) + max(ys) - min(ys)) / dbu)
lens.sort()
out = {"nets": len(lens), "max_net_um": round(lens[-1], 1) if lens else 0.0,
       "nets_over_405um": sum(1 for v in lens if v > LIMIT_UM),
       "p999_net_um": round(lens[int(0.999 * (len(lens) - 1))], 1) if lens else 0.0}
with open(os.environ["TAB_OUT"], "w") as f:
    json.dump(out, f)
