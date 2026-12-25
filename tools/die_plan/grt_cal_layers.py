# grt_cal_layers.py (openroad -python): per-net per-layer length (um) from (a) the GRT guides of a GRT-stage ODB and (b) the routed wires of a detail-routed ODB.
#   openroad -python grt_cal_layers.py guides|wires ODB OUT.tsv
# row: net <tab> sigtype <tab> L1=um L2=um ... <tab> V@M1=n ...      (guides: box long side; wires: segment length)
import sys, odb
mode, path, out = sys.argv[1], sys.argv[2], sys.argv[3]
db = odb.dbDatabase.create()
odb.read_db(db, path)
blk = db.getChip().getBlock()
dbu = blk.getDbUnitsPerMicron()
o = open(out, "w")
n = 0
for net in blk.getNets():
    st = net.getSigType()
    if st in ("POWER", "GROUND"):
        continue
    acc = {}
    if mode == "guides":
        for g in net.getGuides():
            b = g.getBox()
            dx, dy = b.dx(), b.dy()
            k = g.getLayer().getName()
            acc[k] = acc.get(k, 0.0) + max(dx, dy) / dbu
    else:
        w = net.getWire()
        if w is None:
            continue
        itr = odb.dbWirePathItr(); itr.begin(w); path_ = odb.dbWirePath(); ps = odb.dbWirePathShape()
        while itr.getNextPath(path_):
            while itr.getNextShape(ps):
                s = ps.shape
                if s.isVia():
                    v = s.getTechVia() or s.getVia()
                    bl = v.getBottomLayer().getName() if v else "?"
                    acc["V@" + bl] = acc.get("V@" + bl, 0) + 1
                else:
                    L = (max(s.getDX(), s.getDY()) - min(s.getDX(), s.getDY())) / dbu
                    k = s.getTechLayer().getName()
                    acc[k] = acc.get(k, 0.0) + L
    if acc:
        o.write(net.getName() + "\t" + st + "\t" + " ".join("%s=%.3f" % kv for kv in sorted(acc.items())) + "\n")
        n += 1
o.close()
print("GRT_CAL_LAYERS_DONE", mode, n)
