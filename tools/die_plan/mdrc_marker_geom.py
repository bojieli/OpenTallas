"""mdrc_marker_geom: runs INSIDE the ORFS image (openroad -python).  For every gating merged-DRC marker (all categories) list the parent (router) shapes and the
signed-core shapes within a window, with net names, so each marker can be classified by geometric cause (router wire vs macro metal vs via).
Env: MG_OUT (dir with new_markers.jsonl + net_witness.json), MG_PARENT_ODB, MG_CORES (json {master: core odb}), MG_RAD_NM (default 80)."""
import collections, json, os
from pathlib import Path
import odb

OUT = Path(os.environ["MG_OUT"]); RAD = int(os.environ.get("MG_RAD_NM", "80")) * 4
GRID = 40000
ORIENT = {"R0": "N", "MY": "FN", "MX": "FS", "R180": "S"}
LAYERS_FOR = {"M4": ("M4",), "M5": ("M5",), "V4": ("M4", "V4", "M5")}


def block_of(path):
    db = odb.dbDatabase.create(); r = odb.read_db(db, path)
    blk = (r if r is not None and hasattr(r, "getChip") else db).getChip().getBlock()
    assert blk.getDbUnitsPerMicron() == 1000
    return blk


def owners(block, queries, bterm_shapes):
    """queries [(layers tuple, (a,b,c,d) marker units)] -> per query list of (net, kind, layer, rect_nm)"""
    qi = collections.defaultdict(list)
    for i, (layers, (a, b, c, d)) in enumerate(queries):
        for L in layers:
            for g in range((a - 1) // GRID, (c + 1) // GRID + 1):
                for h in range((b - 1) // GRID, (d + 1) // GRID + 1):
                    qi[L, g, h].append(i)
    got = [[] for _ in queries]; names = {}

    def lname(layer):
        if layer is None: return ""
        k = layer.getId()
        if k not in names: names[k] = layer.getName()
        return names[k]

    def add(net, layer, a, b, c, d, kind):
        a4, b4, c4, d4 = a * 4, b * 4, c * 4, d * 4
        seen = set()
        for g in range(a4 // GRID, c4 // GRID + 1):
            for h in range(b4 // GRID, d4 // GRID + 1):
                for i in qi.get((layer, g, h), ()):
                    if i in seen: continue
                    seen.add(i)
                    x, y, z, t = queries[i][1]
                    if min(z, c4) < max(x, a4) or min(t, d4) < max(y, b4): continue
                    got[i].append((net, kind, layer, [a, b, c, d]))

    vcache = {}
    def via_rects(via, tag):
        if via is None: return []
        key = tag, via.getId()
        if key not in vcache:
            vcache[key] = [(lname(s.getTechLayer()), s.xMin(), s.yMin(), s.xMax(), s.yMax()) for s in via.getBoxes()]
        return vcache[key]

    D = odb.dbWireDecoder
    pitr, path, pshape = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    decoder = D()
    for n in block.getNets():
        net = n.getName()
        if bterm_shapes:
            for bt in n.getBTerms():
                for bp in bt.getBPins():
                    for r in bp.getBoxes():
                        add(net, lname(r.getTechLayer()), r.xMin(), r.yMin(), r.xMax(), r.yMax(), "terminal")
        for sw in n.getSWires():
            for s in sw.getWires():
                if s.isVia():
                    via, tag = s.getTechVia(), "tech"
                    if via is None: via, tag = s.getBlockVia(), "block"
                    x, y = s.getViaXY()
                    for layer, a, b, c, d in via_rects(via, tag): add(net, layer, x + a, y + b, x + c, y + d, "special_via")
                else:
                    add(net, lname(s.getTechLayer()), s.xMin(), s.yMin(), s.xMax(), s.yMax(), "special_wire")
        w = n.getWire()
        if w is None: continue
        pitr.begin(w)
        while pitr.getNextPath(path):
            while pitr.getNextShape(pshape):
                s = pshape.shape
                if s.isVia():
                    via, tag = s.getTechVia(), "tech"
                    if via is None: via, tag = s.getVia(), "block"
                    x, y = s.getViaXY()
                    for layer, a, b, c, d in via_rects(via, tag): add(net, layer, x + a, y + b, x + c, y + d, "via_wire")
                else:
                    add(net, lname(s.getTechLayer()), s.xMin(), s.yMin(), s.xMax(), s.yMax(), "segment")
        decoder.begin(w); pt = None
        while True:
            op = decoder.next()
            if op == D.END_DECODE: break
            if op == D.POINT: pt = decoder.getPoint()
            elif op == D.POINT_EXT: pt = decoder.getPoint_ext()[:2]
            elif op == D.RECT and pt is not None:
                j = decoder.getJunctionId()
                a, b, c, d = (w.getData(j + i) for i in range(4))
                x, y = pt
                add(net, lname(decoder.getLayer()), x + min(a, c), y + min(b, d), x + max(a, c), y + max(b, d), "rect_patch")
    return got


def to_local(rect, pose):
    x, y, orient, w, h = pose
    a, b, c, d = rect
    a, c = a - x, c - x; b, d = b - y, d - y
    if orient in ("FN", "S"): a, c = w - c, w - a
    if orient in ("FS", "S"): b, d = h - d, h - b
    return a, b, c, d


def main():
    wit = json.load(open(OUT / "net_witness.json"))
    wset = {(x["category"], tuple(x["bbox_dbu"])) for x in wit["witnessed"]}
    ms = []
    for ln in (OUT / "new_markers.jsonl").open():
        m = json.loads(ln)
        if m["zone"] != "HARDCORE": continue
        if m["category"].startswith("SHORT") and (m["category"], tuple(m["bbox_dbu"])) in wset: continue
        ms.append(m)
    parent = block_of(os.environ["MG_PARENT_ODB"])
    insts = collections.defaultdict(list)
    for i in parent.getInsts():
        o = ORIENT.get(str(i.getOrient())); mst = i.getMaster()
        insts[mst.getName()].append((i, o, i.getLocation(), mst.getWidth(), mst.getHeight()))
    rows = []
    for m in ms:
        a, b, c, d = m["bbox_dbu"]
        best = None
        for i, o, loc, w, h in insts.get(m["master"], ()):
            if o is None: continue
            x, y = loc[0] * 4, loc[1] * 4
            dist = max(x - c, 0, a - (x + w * 4)) ** 2 + max(y - d, 0, b - (y + h * 4)) ** 2
            if best is None or dist < best[0]: best = (dist, i, o, x, y, w * 4, h * 4)
        key = m["category"].split(".")[1] if m["category"].startswith("SHORT") else m["category"][:2]
        row = dict(category=m["category"], bbox_dbu=m["bbox_dbu"], window=m["window"], master=m["master"], layers=LAYERS_FOR.get(key, ("M4", "M5")),
                   inst=best[1].getName() if best else None)
        if best:
            row["pose"] = (best[3], best[4], best[2], best[5], best[6])
            row["local"] = to_local((a, b, c, d), row["pose"])
            row["inst_box_nm"] = [best[3] // 4, best[4] // 4, (best[3] + best[5]) // 4, (best[4] + best[6]) // 4]
        rows.append(row)
    q = [(tuple(r["layers"]), (r["bbox_dbu"][0] - RAD, r["bbox_dbu"][1] - RAD, r["bbox_dbu"][2] + RAD, r["bbox_dbu"][3] + RAD)) for r in rows]
    for r, got in zip(rows, owners(parent, q, False)): r["parent"] = got
    cores = json.loads(os.environ["MG_CORES"])
    for master, path in sorted(cores.items()):
        sel = [r for r in rows if r["master"] == master and r["inst"]]
        if not sel: continue
        blk = block_of(path)
        qq = [(tuple(r["layers"]), (r["local"][0] - RAD, r["local"][1] - RAD, r["local"][2] + RAD, r["local"][3] + RAD)) for r in sel]
        for r, got in zip(sel, owners(blk, qq, True)): r["core"] = got; r["core_odb"] = path
        bterm = {bt.getName(): (bt.getNet().getName() if bt.getNet() else None) for bt in blk.getBTerms()}
        for r in sel:
            inst = parent.findInst(r["inst"]); r["pin_binding"] = {}
            cn = {x[0] for x in r["core"]}
            for pin, cnet in bterm.items():
                if cnet in cn:
                    it = inst.findITerm(pin)
                    r["pin_binding"][pin] = dict(core_net=cnet, parent_net=it.getNet().getName() if it is not None and it.getNet() is not None else None)
    for r in rows:
        inst = parent.findInst(r["inst"]) if r["inst"] else None
        r["p_nets_pins"] = {}
        if inst is None: continue
        pn = {x[0] for x in r["parent"]}
        for it in inst.getITerms():
            n = it.getNet()
            if n is not None and n.getName() in pn and not n.getSigType() in ("POWER", "GROUND"):
                r["p_nets_pins"].setdefault(n.getName(), []).append(it.getMTerm().getName())
    (OUT / "marker_geom.json").write_text(json.dumps(rows) + "\n")
    print("MARKER_GEOM", len(rows))

main()
