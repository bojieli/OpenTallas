# real M8 metal of signed block databases (special wires + via enclosures + signal wires; NOT the routing obstructions/reservations)
# env TYPES=a,b OUTDIR=/o ; block db /db/<type>/6_final.odb ; module die_real_block_check in /w
import json, os, sys, odb
sys.path.insert(0, "/w")
from die_real_block_check import Vias, wire_shapes
for tn in os.environ["TYPES"].split(","):
    LAY = os.environ.get("LAYER", "M8"); NM = "/o/real_m8_%s.json" % tn if LAY == "M8" else "/o/real_%s_%s.json" % (LAY, tn)
    if os.path.exists(NM) and not os.environ.get("REDO"):
        continue                                                   # done by another unit
    db = odb.dbDatabase.create(); odb.read_db(db, "/db/%s/6_final.odb" % tn); blk = db.getChip().getBlock(); u = blk.getDbUnitsPerMicron(); k = 1000.0 / u
    pg, sig, vias = [], [], Vias(); M = LAY
    for net in blk.getNets():
        if net.getSigType() in ("POWER", "GROUND"):
            for sw in net.getSWires():
                for s in sw.getWires():
                    if s.isVia():
                        v = s.getTechVia() or s.getBlockVia()
                        cx, cy = (s.xMin() + s.xMax()) // 2, (s.yMin() + s.yMax()) // 2
                        bx = [b for b in v.getBoxes() if b.getTechLayer()]
                        if bx:
                            ox, oy = (min(b.xMin() for b in bx) + max(b.xMax() for b in bx)) // 2, (min(b.yMin() for b in bx) + max(b.yMax() for b in bx)) // 2
                            for b in bx:
                                if b.getTechLayer().getName() == M:
                                    pg.append([cx + b.xMin() - ox, cy + b.yMin() - oy, cx + b.xMax() - ox, cy + b.yMax() - oy])
                    elif s.getTechLayer().getName() == M:
                        pg.append([s.xMin(), s.yMin(), s.xMax(), s.yMax()])
        else:
            for level, rect in wire_shapes(odb, net, vias):
                if level == int(LAY[1:]): sig.append(list(rect))
    sc = lambda L: [[int(round(v * k)) for v in r] for r in L]
    out = dict(type=tn, w=blk.getDieArea().xMax() * k, h=blk.getDieArea().yMax() * k, pg=sc(pg), sig=sc(sig))
    json.dump(out, open(NM, "w"))
    print("REALM8", tn, "pg", len(pg), "sig", len(sig), "die", out["w"], out["h"], flush=True)
    odb.dbDatabase.destroy(db)
sys.stdout.flush(); os._exit(0)
