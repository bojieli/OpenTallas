#!/usr/bin/env python3
"""macro_pg_contact: per hard-macro-instance contact of every supply pin shape by SAME-NET special wiring of the parent,
on the instantiated geometry of one OpenDB.  contact = a parent special via enclosure or special wire on the pin's layer
overlaps the placed pin rectangle with positive area.  (Contact, not graph connectivity: PSM check_power_grid is the graph.)
openroad -python macro_pg_contact.py ODB OUT.json"""
import sys, json, hashlib, collections
B = 4000  # bucket, dbu
def place(inst, x0, y0, x1, y1):
    m = inst.getMaster(); W, H = m.getWidth(), m.getHeight(); o = str(inst.getOrient())
    f = {"R0": lambda x, y: (x, y), "R180": lambda x, y: (W - x, H - y), "MX": lambda x, y: (x, H - y), "MY": lambda x, y: (W - x, y),
         "R90": lambda x, y: (H - y, x), "R270": lambda x, y: (y, W - x), "MXR90": lambda x, y: (y, x), "MYR90": lambda x, y: (H - y, W - x)}[o]
    a, b = f(x0, y0), f(x1, y1); bb = inst.getBBox()
    r = (bb.xMin() + min(a[0], b[0]), bb.yMin() + min(a[1], b[1]), bb.xMin() + max(a[0], b[0]), bb.yMin() + max(a[1], b[1]))
    assert bb.xMin() <= r[0] and r[2] <= bb.xMax() and bb.yMin() <= r[1] and r[3] <= bb.yMax(), (inst.getName(), o, r)
    return r


def main():
    import odb  # openroad -python
    db = odb.dbDatabase.create(); odb.read_db(db, sys.argv[1]); block = db.getChip().getBlock()
    macros, shapes, grid, boxes_m = [], [], collections.defaultdict(list), []
    for inst in block.getInsts():
        m = inst.getMaster()
        if not m.isBlock(): continue
        pins = []
        for it in inst.getITerms():
            mt = it.getMTerm()
            if mt.getSigType() not in ("POWER", "GROUND"): continue
            net = it.getNet(); nn = net.getName() if net else None
            for mp in mt.getMPins():
                for g in mp.getGeometry():
                    if g.isVia(): continue
                    r = place(inst, g.xMin(), g.yMin(), g.xMax(), g.yMax())
                    s = [len(macros), mt.getName(), mt.getSigType(), nn, g.getTechLayer().getName(), r[0], r[1], r[2], r[3], 0, 0, 0]
                    shapes.append(s)
                    for bx in range(s[5] // B, s[7] // B + 1):
                        for by in range(s[6] // B, s[8] // B + 1):
                            grid[(s[4], bx, by)].append(len(shapes) - 1)
        bb = inst.getBBox()
        macros.append((inst.getName(), m.getName())); boxes_m.append((bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax()))
    def inside(x0, y0, x1, y1):
        return any(x0 < c and x1 > a and y0 < d and y1 > b for a, b, c, d in boxes_m)
    def hit(layer, x0, y0, x1, y1, net, via):
        seen = set()
        for bx in range(x0 // B, x1 // B + 1):
            for by in range(y0 // B, y1 // B + 1):
                for i in grid.get((layer, bx, by), ()):
                    if i in seen: continue
                    seen.add(i); s = shapes[i]
                    if x0 < s[7] and x1 > s[5] and y0 < s[8] and y1 > s[6]:
                        if s[3] == net: s[9 if via else 10] += 1
                        else: s[11] += 1
    nets = [n for n in block.getNets() if n.getSigType() in ("POWER", "GROUND")]
    for n in nets:
        name = n.getName()
        for sw in n.getSWires():
            for b in sw.getWires():
                x0, y0, x1, y1 = b.xMin(), b.yMin(), b.xMax(), b.yMax()
                if not inside(x0, y0, x1, y1): continue
                if b.isVia():
                    v = b.getBlockVia() or b.getTechVia(); p = b.getViaXY(); px, py = (p[0], p[1]) if isinstance(p, (list, tuple)) else (p.x(), p.y())
                    done = set()
                    for vb in v.getBoxes():
                        l = vb.getTechLayer()
                        if l.getType() != "ROUTING": continue
                        hit(l.getName(), vb.xMin() + px, vb.yMin() + py, vb.xMax() + px, vb.yMax() + py, name, True)
                else:
                    hit(b.getTechLayer().getName(), x0, y0, x1, y1, name, False)
    rows = []
    for i, (iname, master) in enumerate(macros):
        r = dict(inst=iname, master=master, nets={})
        for s in shapes:
            if s[0] != i: continue
            d = r["nets"].setdefault("%s(%s)" % (s[1], s[3]), dict(sig=s[2], shapes=0, via=0, wire_only=0, uncontacted=0, foreign=0, layers=[]))
            d["shapes"] += 1
            if s[9]: d["via"] += 1
            elif s[10]: d["wire_only"] += 1
            else: d["uncontacted"] += 1
            if s[11]: d["foreign"] += 1
            if s[4] not in d["layers"]: d["layers"].append(s[4])
        rows.append(r)
    out = dict(odb=sys.argv[1], sha256=hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest(), macros=len(macros), rows=rows)
    tot = {}
    for sig in ("POWER", "GROUND"):
        t = dict(macros_total=0, macros_all_shapes=0, macros_any_contact=0, shapes=0, contacted=0, foreign=0)
        for r in rows:
            ds = [d for d in r["nets"].values() if d["sig"] == sig]
            if not ds: continue
            sh = sum(d["shapes"] for d in ds); un = sum(d["uncontacted"] for d in ds)
            t["macros_total"] += 1; t["shapes"] += sh; t["contacted"] += sh - un
            t["macros_all_shapes"] += un == 0; t["macros_any_contact"] += un < sh; t["foreign"] += sum(d["foreign"] for d in ds)
        tot[sig] = t
    out["total"] = tot
    json.dump(out, open(sys.argv[2], "w"), indent=1)
    for sig, t in tot.items():
        print("MPGC %s macros_all_shapes=%d/%d macros_any=%d shapes=%d/%d foreign=%d" % (sig, t["macros_all_shapes"], t["macros_total"], t["macros_any_contact"], t["contacted"], t["shapes"], t["foreign"]), flush=True)
    nomac = [r["inst"] for r in rows if not r["nets"]]
    print("MPGC macros=%d without_supply_pins=%d %s" % (len(macros), len(nomac), nomac[:4]))
    for r in rows:
        bad = {k: d["uncontacted"] for k, d in r["nets"].items() if d["uncontacted"]}
        if bad: print("MPGC uncontacted", r["inst"], r["master"], bad)
    print("MPGC DONE", out["sha256"][:12])


if __name__ == "__main__":
    main()
