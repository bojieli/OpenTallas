#!/usr/bin/env python3
"""odb_dump.py -- read-only dump of an OpenDB database into the diecomp demand-case text format (openroad -python).

    openroad -no_splash -exit -python odb_dump.py      with env OT_IN=<db.odb> OT_OUT=<case.txt.gz>

Records (space separated, um):  DIE x0 y0 x1 y1 | TRK layer H|V n_tracks | PG layer um2 | OBS master layer x0 y0 x1 y1 |
MAS id name w h is_macro | INS master_id llx lly urx ury status(0 unplaced, 1 placed, 2 plan seat) | PIN name x y | NET C|S pin... (pin = i<ins> or p<x>,<y>)
Nothing is written to the database.
"""
import gzip, os
import odb

db = odb.dbDatabase.create()
odb.read_db(db, os.environ["OT_IN"])
blk = db.getChip().getBlock()
tech = db.getTech()
u = float(blk.getDbUnitsPerMicron())
out = gzip.open(os.environ["OT_OUT"], "wt", compresslevel=4)
d = blk.getDieArea()
out.write("DIE %.3f %.3f %.3f %.3f\n" % (d.xMin() / u, d.yMin() / u, d.xMax() / u, d.yMax() / u))
for ly in tech.getLayers():
    if ly.getType() != "ROUTING":
        continue
    g = blk.findTrackGrid(ly)
    if g is None:
        continue
    hor = ly.getDirection() == "HORIZONTAL"
    n = len(g.getGridY() if hor else g.getGridX())
    out.write("TRK %s %s %d\n" % (ly.getName(), "H" if hor else "V", n))
pg = {}
for net in blk.getNets():
    if net.getSigType() in ("POWER", "GROUND"):
        for sw in net.getSWires():
            for b in sw.getWires():
                if b.isVia():
                    continue
                n = b.getTechLayer().getName()
                pg[n] = pg.get(n, 0.0) + (b.xMax() - b.xMin()) * (b.yMax() - b.yMin()) / u / u
for k, v in sorted(pg.items()):
    out.write("PG %s %.1f\n" % (k, v))
seats = {}
if os.environ.get("OT_SEATS"):   # plan-seated cells: FIRM/LOCKED instances of a later database of the same kit (hook placements)
    db2 = odb.dbDatabase.create()
    odb.read_db(db2, os.environ["OT_SEATS"])
    for inst in db2.getChip().getBlock().getInsts():
        if not inst.getMaster().isBlock() and inst.getPlacementStatus() in ("FIRM", "LOCKED"):
            b = inst.getBBox()
            seats[inst.getName()] = (b.xMin() / u, b.yMin() / u, b.xMax() / u, b.yMax() / u)
    print("OT_DUMP seats", len(seats))
mid, insts = {}, {}
for inst in blk.getInsts():
    m = inst.getMaster()
    name = m.getName()
    if name not in mid:
        mid[name] = len(mid)
        out.write("MAS %d %s %.3f %.3f %d\n" % (mid[name], name, m.getWidth() / u, m.getHeight() / u, int(m.isBlock())))
        if m.isBlock():
            bb = {}
            for b in m.getObstructions():
                ly = b.getTechLayer()
                if ly is None:
                    continue
                bb.setdefault(ly.getName(), []).append(b)
            for ln, bs in sorted(bb.items()):
                # union area approximated by the sum, clipped to the master box when written
                a = sum((b.xMax() - b.xMin()) * (b.yMax() - b.yMin()) for b in bs) / u / u
                out.write("OBS %s %s %.1f\n" % (name, ln, min(a, m.getWidth() * m.getHeight() / u / u)))
    bx = inst.getBBox()
    insts[inst.getName()] = len(insts)
    placed = inst.getPlacementStatus() not in ("NONE", "UNPLACED")
    box, code = (bx.xMin() / u, bx.yMin() / u, bx.xMax() / u, bx.yMax() / u), int(placed)
    s = seats.get(inst.getName())
    if s is not None and not m.isBlock():
        box, code = s, 2
    out.write("INS %d %.3f %.3f %.3f %.3f %d\n" % ((mid[name],) + box + (code,)))
macro = {n for n, i in mid.items() if db.findMaster(n) is not None and db.findMaster(n).isBlock()}
for bt in blk.getBTerms():
    if bt.getSigType() in ("POWER", "GROUND"):
        continue
    r = bt.getBBox()
    if r.xMin() > r.xMax():
        continue
    out.write("PIN %s %.3f %.3f\n" % (bt.getName(), (r.xMin() + r.xMax()) / 2 / u, (r.yMin() + r.yMax()) / 2 / u))
for net in blk.getNets():
    st = net.getSigType()
    if st in ("POWER", "GROUND"):
        continue
    pins = []
    for it in net.getITerms():
        inst = it.getInst()
        if inst.getMaster().isBlock():
            r = it.getBBox()
            pins.append("p%.3f,%.3f,%d" % ((r.xMin() + r.xMax()) / 2 / u, (r.yMin() + r.yMax()) / 2 / u, insts[inst.getName()]))
        else:
            pins.append("i%d" % insts[inst.getName()])
    for bt in net.getBTerms():
        r = bt.getBBox()
        if r.xMin() <= r.xMax():
            pins.append("p%.3f,%.3f,-1" % ((r.xMin() + r.xMax()) / 2 / u, (r.yMin() + r.yMax()) / 2 / u))
    if len(pins) < 2:
        continue
    out.write("NET %s %s\n" % ("C" if st == "CLOCK" else "S", " ".join(pins)))
out.close()
print("OT_DUMP done", len(insts))
