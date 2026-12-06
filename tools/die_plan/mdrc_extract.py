# openroad -python -exit mdrc_extract.py ; env MDRC_ODB, MDRC_OUT (dir)
# Dumps every block-macro master of a routed ODB (the view the router saw) as geometry JSON + minimal LEF, and the block's own
# PG metal / BTerm shapes (its geometry as a hard core).
import json, os
import odb, openroad
db = openroad.Tech().getDB() if False else odb.dbDatabase.create()
db = odb.read_db(db, os.environ["MDRC_ODB"]) or db
chip = db.getChip(); blk = chip.getBlock(); u = blk.getDbUnitsPerMicron()
out = os.environ["MDRC_OUT"]; os.makedirs(out + "/lef", exist_ok=True)
um = lambda v: round(v / u, 4)
def box(b): return [b.getTechLayer().getName(), um(b.xMin()), um(b.yMin()), um(b.xMax()), um(b.yMax())]
def boxes(geos): return [box(g) for g in geos if not g.isVia() and g.getTechLayer() is not None]
used = {}
for i in blk.getInsts():
    m = i.getMaster()
    if m.isBlock():
        used.setdefault(m.getName(), [m, 0]); used[m.getName()][1] += 1
views = {}
for name, (m, n) in used.items():
    pins = {}
    for t in m.getMTerms():
        rs = []
        for p in t.getMPins(): rs += boxes(p.getGeometry())
        pins[t.getName()] = dict(use=t.getSigType(), dir=t.getIoType(), rects=sorted(rs))
    ox, oy = m.getOrigin()
    v = dict(size=[um(m.getWidth()), um(m.getHeight())], origin=[um(ox), um(oy)], pins=pins, obs=sorted(boxes(m.getObstructions())))
    views[name] = dict(v, insts=n)
    with open("%s/lef/%s.lef" % (out, name), "w") as f:
        f.write('VERSION 5.8 ;\nBUSBITCHARS "[]" ;\nDIVIDERCHAR "/" ;\nMACRO %s\n  CLASS BLOCK ;\n  FOREIGN %s 0 0 ;\n  ORIGIN %.12g %.12g ;\n  SIZE %.12g BY %.12g ;\n' % (name, name, v["origin"][0], v["origin"][1], *v["size"]))
        def geo(rs, ind):
            last = None
            for l, a, b, c, d in rs:
                if l != last: f.write("%sLAYER %s ;\n" % (ind, l)); last = l
                # Six significant digits round away track-width differences past 1000 um.
                f.write("%s  RECT %.12g %.12g %.12g %.12g ;\n" % (ind, a, b, c, d))
        for pn, p in sorted(pins.items()):
            use = p["use"] if p["use"] in ("POWER", "GROUND", "CLOCK") else "SIGNAL"
            f.write("  PIN %s\n    DIRECTION %s ;\n    USE %s ;\n    PORT\n" % (pn, {"INPUT": "INPUT", "OUTPUT": "OUTPUT"}.get(p["dir"], "INOUT"), use))
            geo(p["rects"], "      ")
            f.write("    END\n  END %s\n" % pn)
        if v["obs"]:
            f.write("  OBS\n"); geo(v["obs"], "    "); f.write("  END\n")
        f.write("END %s\nEND LIBRARY\n" % name)
d = blk.getDieArea()
json.dump(dict(design=blk.getName(), die=[um(d.xMin()), um(d.yMin()), um(d.xMax()), um(d.yMax())], views=views), open(out + "/views.json", "w"))

# The parent scan needs only the block masters above. Core matching still needs every own PG shape.
if os.environ.get("MDRC_VIEWS_ONLY") == "1":
    print("MDRC_EXTRACT_DONE", blk.getName(), len(views), "views-only")
else:
    # the block's own metal, by net class
    pg = {}
    for net in blk.getNets():
        st = net.getSigType()
        if st not in ("POWER", "GROUND"): continue
        sh = pg.setdefault(st, [])
        for w in net.getSWires():
            for s in w.getWires():
                if s.isVia():
                    x, y = s.getViaXY()
                    via = s.getTechVia() or s.getBlockVia()
                    for b in via.getBoxes():
                        sh.append([b.getTechLayer().getName(), um(x + b.xMin()), um(y + b.yMin()), um(x + b.xMax()), um(y + b.yMax())])
                else:
                    sh.append(box(s))
    bterms = {}
    for t in blk.getBTerms():
        rs = []
        for p in t.getBPins():
            rs += [box(b) for b in p.getBoxes()]
        bterms[t.getName()] = dict(use=t.getSigType(), rects=rs)
    json.dump(dict(design=blk.getName(), die=[um(d.xMin()), um(d.yMin()), um(d.xMax()), um(d.yMax())], pg=pg, bterms=bterms), open(out + "/self.json", "w"))
    print("MDRC_EXTRACT_DONE", blk.getName(), len(views), {k: len(v) for k, v in pg.items()}, len(bterms))
