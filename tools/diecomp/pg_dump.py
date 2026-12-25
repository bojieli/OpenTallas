#!/usr/bin/env python3
"""openroad -python: supply geometry of a pdngen database as binary records for pg_cc.cpp (whole die: the in-Python
union-find of 12-04 ran out of 192 GB).  env PGX_ODB, PGX_PLAN (plan_pg.json: die.pg.bump_sites), PGX_OUT (dir),
PGX_NETS (default VDD,VSS,VDDPHY).  Record: x0 y0 x1 y1 node (int32), layer kind net pad (uint8); layer = metal number;
kind 0 wire, 1 via enclosure, 2 macro pin rect, 3 bump site.  A via is one node on both its metals."""
import json, os, struct, time
import odb

REC = struct.Struct("<iiiiiBBBB")


def metal(name):
    return int(name[1:]) if name[0] == "M" and name[1:].isdigit() else 0


def main():
    t0 = time.time()
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ["PGX_ODB"])
    b = db.getChip().getBlock()
    out = os.environ["PGX_OUT"]
    nets = os.environ.get("PGX_NETS", "VDD,VSS,VDDPHY").split(",")
    dbu = b.getDbUnitsPerMicron()
    bumps = json.load(open(os.environ["PGX_PLAN"]))["die"]["pg"]["bump_sites"]
    f = open(out + "/geom.bin", "wb", 1 << 24)
    pins = open(out + "/pins.tsv", "w")
    node = 0
    vcache = {}
    for ni, name in enumerate(nets):
        n = b.findNet(name)
        if n is None:
            print("PGX", name, "absent", flush=True)
            continue
        cnt = [0, 0, 0, 0]
        for sw in n.getSWires():
            for s in sw.getWires():
                if s.isVia():
                    v = s.getTechVia() or s.getBlockVia()
                    k = v.getName()
                    if k not in vcache:
                        bx = [(metal(x.getTechLayer().getName()), x.xMin(), x.yMin(), x.xMax(), x.yMax()) for x in v.getBoxes()]
                        vcache[k] = ([q for q in bx if q[0]], min(q[1] for q in bx), min(q[2] for q in bx))
                    bx, ox, oy = vcache[k]
                    dx, dy = s.xMin() - ox, s.yMin() - oy
                    for ly, x0, y0, x1, y1 in bx:
                        f.write(REC.pack(x0 + dx, y0 + dy, x1 + dx, y1 + dy, node, ly, 1, ni, 0))
                    cnt[1] += 1
                else:
                    f.write(REC.pack(s.xMin(), s.yMin(), s.xMax(), s.yMax(), node, metal(s.getTechLayer().getName()), 0, ni, 0))
                    cnt[0] += 1
                node += 1
        for it in n.getITerms():
            i = it.getInst()
            m = i.getMaster()
            if not m.isBlock():
                continue
            o = str(i.getOrient())
            W, H = m.getWidth(), m.getHeight()
            bb = i.getBBox()
            if o not in ("R0", "MY", "R180", "MX"):
                raise SystemExit("orient " + o)
            for mp in it.getMTerm().getMPins():
                for g in mp.getGeometry():
                    if g.isVia():
                        continue
                    a, c, d, e = g.xMin(), g.yMin(), g.xMax(), g.yMax()
                    if o in ("MY", "R180"):
                        a, d = W - d, W - a
                    if o in ("MX", "R180"):
                        c, e = H - e, H - c
                    ly = metal(g.getTechLayer().getName())
                    f.write(REC.pack(bb.xMin() + a, bb.yMin() + c, bb.xMin() + d, bb.yMin() + e, node, ly, 2, ni, 0))
                    pins.write(f"{node}\t{i.getName()}\t{m.getName()}\t{it.getMTerm().getName()}\t{name}\tM{ly}\n")
                    cnt[2] += 1
                    node += 1
        for bn, x, y in bumps:
            if bn == name:
                X, Y = round(x * dbu), round(y * dbu)
                f.write(REC.pack(X, Y, X, Y, node, 9, 3, ni, 0))
                node += 1
                cnt[3] += 1
        print("PGX", name, "wires %d vias %d macro_pin_rects %d bumps %d" % tuple(cnt), "t", int(time.time() - t0), flush=True)
    # every macro supply pin that no supply net holds
    open_pins = []
    for i in b.getInsts():
        if not i.getMaster().isBlock():
            continue
        for it in i.getITerms():
            mt = it.getMTerm()
            if mt.getSigType() in ("POWER", "GROUND") and it.getNet() is None:
                open_pins.append(i.getName() + "/" + mt.getName())
    print("PGX open_supply_iterms", len(open_pins), open_pins[:8], flush=True)
    open(out + "/nets.txt", "w").write("\n".join(nets) + "\n")
    f.close()
    pins.close()
    print("PGX_DONE nodes", node, flush=True)


main()
