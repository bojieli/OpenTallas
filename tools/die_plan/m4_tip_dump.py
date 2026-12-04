"""openroad -python: net-tagged M4 routing shapes of a routed DB. env ODB, OUT (json)."""
import os, json, odb
db = odb.dbDatabase.create(); r = odb.read_db(db, os.environ["ODB"])
blk = (r if r is not None and hasattr(r, "getChip") else db).getChip().getBlock()
assert blk.getDbUnitsPerMicron() == 1000
D = odb.dbWireDecoder
pitr, path, ps, dec = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape(), D()
out = []
for n in blk.getNets():
    w = n.getWire()
    if w is None or n.getSigType() in ("POWER", "GROUND"):
        continue
    nm = n.getName()
    pitr.begin(w)
    while pitr.getNextPath(path):
        while pitr.getNextShape(ps):
            s = ps.shape
            if s.isVia():
                v = s.getTechVia() or s.getVia(); x, y = s.getViaXY()
                for b in v.getBoxes():
                    if b.getTechLayer() and b.getTechLayer().getName() == "M4":
                        out.append((x + b.xMin(), y + b.yMin(), x + b.xMax(), y + b.yMax(), nm, "via"))
            elif s.getTechLayer().getName() == "M4":
                out.append((s.xMin(), s.yMin(), s.xMax(), s.yMax(), nm, "seg"))
    dec.begin(w); pt = None
    while True:
        op = dec.next()
        if op == D.END_DECODE:
            break
        if op == D.POINT:
            pt = dec.getPoint()
        elif op == D.POINT_EXT:
            pt = dec.getPoint_ext()[:2]
        elif op == D.RECT:
            j = dec.getJunctionId(); a, b, c, d = (w.getData(j + i) for i in range(4))
            if dec.getLayer().getName() == "M4":
                out.append((pt[0] + min(a, c), pt[1] + min(b, d), pt[0] + max(a, c), pt[1] + max(b, d), nm, "patch"))
json.dump(out, open(os.environ["OUT"], "w"))
print("M4_DUMP", len(out))
