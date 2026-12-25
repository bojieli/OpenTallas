"""pg_fast (FLEET 12-07): the fast PASS path of pg_connectivity.  Run by `openroad -python` before pg_connectivity.tcl.

Several nets of one type are allowed when every pin of that type is bound (its ITerm names the net).
For every supply net: all special wires, via boxes and block-terminal boxes plus every instance supply-pin box are dumped as
rectangles and joined by pg_uf.cpp.  A net whose every instance supply pin has a box on the main component, and whose other pieces carry no pin and no block terminal, is written to
<out>/fast_ok.txt, and the tcl then skips PSM check_power_grid for that net only.  Anything else (more than one component, an
untouched pin, an unbound pin of a type with several nets, any error here) leaves the net to PSM, so every FAIL is still PSM's own finding.
Cells with open supply ITerms take the net of their pin's signal type (what global_connect does; the tcl census judges the binding)."""
import array
import json
import os
import subprocess
import sys
import time

import odb

OUT = os.environ["PG_OUT"]
HERE = os.path.dirname(os.path.abspath(OUT + "/pg_fast.py"))


def orient_rect(o, w, h, x0, y0, x1, y1):
    f = {"R0": lambda x, y: (x, y), "R180": lambda x, y: (w - x, h - y), "MX": lambda x, y: (x, h - y), "MY": lambda x, y: (w - x, y),
         "R90": lambda x, y: (h - y, x), "R270": lambda x, y: (y, w - x), "MXR90": lambda x, y: (y, x),
         "MYR90": lambda x, y: (h - y, w - x)}[o]
    a, b = f(x0, y0), f(x1, y1)
    return min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])


def main():
    t0 = time.time()
    uf = os.path.join(HERE, "pg_uf")
    subprocess.check_call(["g++", "-O3", "-o", "/tmp/pg_uf", os.path.join(HERE, "pg_uf.cpp")])
    uf = "/tmp/pg_uf"
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ["PG_ODB"])
    block = db.getChip().getBlock()
    t_read = time.time() - t0
    supplies = [n for n in block.getNets() if n.getSigType() in ("POWER", "GROUND")]
    kinds = {}
    for n in supplies:
        kinds.setdefault(n.getSigType(), []).append(n.getName())
    # S81-SERDES 12-07: more than one net of a type (VDD + VDDPHY of the SerDes PHY region): each instance pin goes to the net its
    # ITerm is bound to; an unbound ITerm of such a type has no unique net and leaves every net to PSM.
    layers = {}

    def lid(name):
        return layers.setdefault(name, len(layers))

    via_cache = {}

    def via_boxes(v):
        key = v.getName()
        r = via_cache.get(key)
        if r is None:
            bs = [(b.getTechLayer(), b.xMin(), b.yMin(), b.xMax(), b.yMax()) for b in v.getBoxes() if b.getTechLayer() is not None]
            ox, oy = min(b[1] for b in bs), min(b[2] for b in bs)
            r = via_cache[key] = [(lid(l.getName()), x0 - ox, y0 - oy, x1 - ox, y1 - oy) for (l, x0, y0, x1, y1) in bs
                                  if l.getType() == "ROUTING"]
        return r

    files, data = {}, {}
    for n in supplies:
        a = array.array("i")
        group = 0
        for sw in n.getSWires():
            for b in sw.getWires():
                if b.isVia():
                    v = b.getTechVia()
                    if v is None:
                        v = b.getBlockVia()
                    x, y = b.xMin(), b.yMin()
                    for ln, x0, y0, x1, y1 in via_boxes(v):
                        a.extend((x + x0, y + y0, x + x1, y + y1, ln, 0, group))
                    group += 1
                else:
                    tl = b.getTechLayer()
                    if tl is not None:
                        a.extend((b.xMin(), b.yMin(), b.xMax(), b.yMax(), lid(tl.getName()), 0, -1))
        for bt in n.getBTerms():
            for bp in bt.getBPins():
                for b in bp.getBoxes():
                    if b.getTechLayer() is not None:
                        a.extend((b.xMin(), b.yMin(), b.xMax(), b.yMax(), lid(b.getTechLayer().getName()), 2, -1))
        data[n.getName()] = a
    net_of = {k: v[0] for k, v in kinds.items() if len(v) == 1}
    cache, pin_id = {}, 0
    type_of = {n.getName(): n.getSigType() for n in supplies}
    rects, miswired = {}, []                      # R25(5): every supply rectangle counted; a pin on the wrong supply is named
    for inst in block.getInsts():
        m = inst.getMaster()
        o = inst.getOrient()
        key = (m.getName(), o)
        pins = cache.get(key)
        if pins is None:
            w, h, pins = m.getWidth(), m.getHeight(), []
            # offsets of the oriented pin boxes from the oriented cell's lower-left corner
            for mt in m.getMTerms():
                st = mt.getSigType()
                if st not in ("POWER", "GROUND"):
                    continue
                boxes = []
                for mp in mt.getMPins():
                    for b in mp.getGeometry():
                        if b.getTechLayer() is None or b.isVia():
                            continue
                        boxes.append((lid(b.getTechLayer().getName()),) + orient_rect(str(o), w, h, b.xMin(), b.yMin(), b.xMax(), b.yMax()))
                if boxes and st in kinds:
                    pins.append((st, mt.getName(), boxes))
            cache[key] = pins
        if not pins:
            continue
        bb = inst.getBBox()
        x, y = bb.xMin(), bb.yMin()
        for st, term, boxes in pins:
            if inst.getMaster().isBlock():                    # what the database says this macro pin is wired to
                it = inst.findITerm(term)
                b = it.getNet().getName() if it is not None and it.getNet() is not None else None
                # A macro's generic VDD pin can belong to a named voltage domain.
                # A pin explicitly named for PHY power still requires a PHY supply.
                if b is None or type_of.get(b) != st or ("PHY" in term.upper() and "PHY" not in b.upper()):
                    miswired.append(dict(inst=inst.getName(), master=m.getName(), pin=term, use=st, net=b))
            net = net_of.get(st)
            if net is None:
                bound = inst.findITerm(term).getNet()
                if bound is None or bound.getName() not in data:
                    print("PG_FAST off: %s %s has no supply net and the type has several %s" % (inst.getName(), term, kinds[st]))
                    return
                net = bound.getName()
            a = data[net]
            rects[net] = rects.get(net, 0) + len(boxes)
            for ln, x0, y0, x1, y1 in boxes:
                a.extend((x + x0, y + y0, x + x1, y + y1, ln, 1, pin_id))
            pin_id += 1
    t_dump = time.time() - t0 - t_read
    procs = {}
    for name, a in data.items():
        path = "/tmp/pg_%d.bin" % len(procs)
        with open(path, "wb") as f:
            a.tofile(f)
        procs[name] = subprocess.Popen([uf, path], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    res, ok = {}, []
    for name, p in procs.items():
        out, err = p.communicate()
        out = out.strip()
        names = {i: n for n, i in layers.items()}
        for line in err.splitlines()[:8]:                 # a few pins off the grid, for the log
            w = line.split()
            if len(w) == 6 and w[0] == "untouched":
                print("PG_FAST net=%s off-grid pin %s %s" % (name, names.get(int(w[1].split("=")[1])), " ".join(w[2:])))
        if p.returncode:
            print("PG_FAST net=%s union-find failed rc=%d" % (name, p.returncode))
            continue
        d = {k: int(v) for k, v in (x.split("=") for x in out.split())}
        # one network; other pieces are allowed only as floating stubs with no pin and no block terminal (KV 12-07: 3-shape slivers sent
        # a sound net to PSM for 30-60 min to end report-only).  A stub against a signal net is a short and is the short scan's finding.
        d["connected"] = d["untouched"] == 0 and d["bad"] == 0 and d["grid"] > 0
        d["pin_rects"] = rects.get(name, 0)
        res[name] = d
        if d["connected"]:
            ok.append(name)
        print("PG_FAST net=%s %s connected=%d" % (name, out, d["connected"]))
    with open(os.path.join(OUT, "fast.json"), "w") as f:
        json.dump(dict(nets=res, miswired=miswired[:50], miswired_count=len(miswired), read_s=round(t_read, 1), dump_s=round(t_dump, 1), total_s=round(time.time() - t0, 1)), f)
    with open(os.path.join(OUT, "fast_ok.txt"), "w") as f:
        f.write("".join(n + "\n" for n in ok))
    print("PG_FAST done read %.0f s dump %.0f s total %.0f s ok=%s" % (t_read, t_dump, time.time() - t0, ",".join(ok)))
    sys.stdout.flush()


main()
