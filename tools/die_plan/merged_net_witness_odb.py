"""merged_net_witness_odb: runs INSIDE the ORFS image (openroad -python).  Net ownership at SHORT.M4 / SHORT.M5 markers of merged_gds_drc.

A geometric SHORT marker (parent shape overlapping core metal outside the core's pin-purpose shapes) is a legal landing when the PARENT shape and the CORE
metal at the overlap belong to the SAME pin: the parent net there equals the net the instance's pin is bound to, and the core's own net there is the net
of that BTerm in the signed core DB.  Anything else (foreign / mixed / unresolved owner on either side) stays a gating marker.
Env: NW_OUT (dir holding new_markers.jsonl), NW_PARENT_ODB, NW_CORES (json {master: signed core odb}).  Writes NW_OUT/net_ownership.json."""
import collections
import json
import os
from pathlib import Path

import odb

GRID = 40000                      # 10 um in 0.25 nm units
LAYERS = {"SHORT.M4": "M4", "SHORT.M5": "M5", "SHORT.M6": "M6", "SHORT.M7": "M7"}
ORIENT = {"R0": "N", "MY": "FN", "MX": "FS", "R180": "S"}


def block_of(path):
    db = odb.dbDatabase.create()
    r = odb.read_db(db, path)
    blk = (r if r is not None and hasattr(r, "getChip") else db).getChip().getBlock()
    assert blk.getDbUnitsPerMicron() == 1000, blk.getDbUnitsPerMicron()
    return blk


def owners(block, queries, bterm_shapes, layers=("M4", "M5", "M6", "M7"), skip_nets=()):
    """queries: list of (layer, (a, b, c, d) in 0.25 nm); -> [{net: set(kind)}] for every net shape overlapping (+-1 unit) each query"""
    qi = collections.defaultdict(list)
    for i, (layer, (a, b, c, d)) in enumerate(queries):
        for g in range((a - 1) // GRID, (c + 1) // GRID + 1):
            for h in range((b - 1) // GRID, (d + 1) // GRID + 1):
                qi[layer, g, h].append(i)
    got = [{} for _ in queries]
    names = {}

    def lname(layer):
        if layer is None:
            return ""
        k = layer.getId()
        if k not in names:
            names[k] = layer.getName()
        return names[k]

    def add(net, layer, a, b, c, d, kind):
        if layer not in layers:
            return
        a, b, c, d = a * 4, b * 4, c * 4, d * 4
        seen = set()
        for g in range(a // GRID, c // GRID + 1):
            for h in range(b // GRID, d // GRID + 1):
                for i in qi.get((layer, g, h), ()):
                    if i in seen:
                        continue
                    seen.add(i)
                    x, y, z, t = queries[i][1]
                    if min(z, c) < max(x, a) - 1 or min(t, d) < max(y, b) - 1:
                        continue
                    got[i].setdefault(net, set()).add(kind)

    vcache = {}

    def via_rects(via, tag):
        if via is None:
            return []
        key = tag, via.getId()
        if key not in vcache:
            vcache[key] = [(lname(s.getTechLayer()), s.xMin(), s.yMin(), s.xMax(), s.yMax()) for s in via.getBoxes()]
        return vcache[key]

    D = odb.dbWireDecoder
    pitr, path, pshape = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    decoder = D()
    for n in block.getNets():
        net = n.getName()
        if net in skip_nets:
            continue
        if bterm_shapes:
            for bt in n.getBTerms():
                for bp in bt.getBPins():
                    for r in bp.getBoxes():
                        add(net, lname(r.getTechLayer()), r.xMin(), r.yMin(), r.xMax(), r.yMax(), "terminal")
        for sw in n.getSWires():
            for s in sw.getWires():
                if s.isVia():
                    via, tag = s.getTechVia(), "tech"
                    if via is None:
                        via, tag = s.getBlockVia(), "block"
                    x, y = s.getViaXY()
                    for layer, a, b, c, d in via_rects(via, tag):
                        add(net, layer, x + a, y + b, x + c, y + d, "special_via")
                else:
                    add(net, lname(s.getTechLayer()), s.xMin(), s.yMin(), s.xMax(), s.yMax(), "special_wire")
        w = n.getWire()
        if w is None:
            continue
        pitr.begin(w)
        while pitr.getNextPath(path):
            while pitr.getNextShape(pshape):
                s = pshape.shape
                if s.isVia():
                    via, tag = s.getTechVia(), "tech"
                    if via is None:
                        via, tag = s.getVia(), "block"
                    x, y = s.getViaXY()
                    for layer, a, b, c, d in via_rects(via, tag):
                        add(net, layer, x + a, y + b, x + c, y + d, "via_wire")
                else:
                    add(net, lname(s.getTechLayer()), s.xMin(), s.yMin(), s.xMax(), s.yMax(), "segment")
        decoder.begin(w)
        pt = None
        while True:
            op = decoder.next()
            if op == D.END_DECODE:
                break
            if op == D.POINT:
                pt = decoder.getPoint()
            elif op == D.POINT_EXT:
                pt = decoder.getPoint_ext()[:2]
            elif op == D.RECT and pt is not None:
                j = decoder.getJunctionId()
                a, b, c, d = (w.getData(j + i) for i in range(4))
                x, y = pt
                add(net, lname(decoder.getLayer()), x + min(a, c), y + min(b, d), x + max(a, c), y + max(b, d), "rect_patch")
    return [{n: sorted(s) for n, s in g.items()} for g in got]


def to_local(rect, pose):
    x, y, orient, w, h = pose
    a, b, c, d = rect
    a, c = a - x, c - x
    b, d = b - y, d - y
    if orient in ("FN", "S"):
        a, c = w - c, w - a
    if orient in ("FS", "S"):
        b, d = h - d, h - b
    return a, b, c, d


def main():
    out = Path(os.environ["NW_OUT"])
    markers = []
    for ln in (out / "new_markers.jsonl").open():
        m = json.loads(ln)
        if m["zone"] == "HARDCORE" and m["category"] in LAYERS:
            markers.append(m)
    parent = block_of(os.environ["NW_PARENT_ODB"])
    insts = collections.defaultdict(list)
    for i in parent.getInsts():
        o = ORIENT.get(str(i.getOrient()))
        mst = i.getMaster()
        insts[mst.getName()].append((i, o, i.getLocation(), mst.getWidth(), mst.getHeight()))
    rows = []
    for m in markers:
        a, b, c, d = m["bbox_dbu"]
        best = None
        for i, o, loc, w, h in insts.get(m["master"], ()):
            if o is None:
                continue
            x, y = loc[0] * 4, loc[1] * 4
            dist = max(x - c, 0, a - (x + w * 4)) ** 2 + max(y - d, 0, b - (y + h * 4)) ** 2
            if best is None or dist < best[0]:
                best = (dist, i, o, x, y, w * 4, h * 4)
        row = dict(category=m["category"], bbox_dbu=m["bbox_dbu"], window=m["window"], master=m["master"], count=m["count"],
                   layer=LAYERS[m["category"]], inst=best[1].getName() if best else None)
        if best:
            row["pose"] = (best[3], best[4], best[2], best[5], best[6])
            row["local"] = to_local((a, b, c, d), row["pose"])
        rows.append(row)
    pown = owners(parent, [(r["layer"], tuple(r["bbox_dbu"])) for r in rows], False)
    for r, got in zip(rows, pown):
        r["parent_nets"] = got
    cores = json.loads(os.environ["NW_CORES"])
    for master, path in sorted(cores.items()):
        sel = [r for r in rows if r["master"] == master and r["inst"]]
        if not sel:
            continue
        blk = block_of(path)
        cown = owners(blk, [(r["layer"], r["local"]) for r in sel], True)
        for r, got in zip(sel, cown):
            r["child_nets"] = got
            r["core_odb"] = path
        bterm = {bt.getName(): (bt.getNet().getName() if bt.getNet() else None) for bt in blk.getBTerms()}
        for r in sel:
            inst = parent.findInst(r["inst"])
            r["pin_binding"] = {}
            for pin, cnet in bterm.items():
                if cnet in r["child_nets"]:
                    it = inst.findITerm(pin)
                    r["pin_binding"][pin] = dict(core_net=cnet, parent_net=it.getNet().getName() if it is not None and it.getNet() is not None else None)
    (out / "net_ownership.json").write_text(json.dumps(rows, indent=0) + "\n")
    print("NET_OWNERSHIP", len(rows))


if __name__ == "__main__":
    main()
