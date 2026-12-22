"""pin_gap_odb.py: database part of pin_gap_repair (runs under `openroad -python -no_init -exit pin_gap_odb.py`, orfs image).

env: ODB (input, read only), OUT_ODB (new database, must not exist), REPORT (json), LAYER (default M7), NETS "netA,netB",
     TOOLDIR (folder with pin_gap_repair.py / pin_gap_rules.py), OPTS (json: grid, max_shift), DRY=1 (plan only, write no database)
Steps: read -> collect both pins and the same-net metal (wire paths, via pads, special wires, other pin boxes) -> plan_trim ->
fingerprint everything but the BPin boxes -> replace ONE BPin box -> write -> reload the written file -> fingerprint again ->
report: edit, per-category before/after sha, pin diff (must be exactly one box removed, one added).  Any mismatch -> exit 4.
"""
import hashlib
import json
import os
import sys

sys.path.insert(0, os.environ["TOOLDIR"])
import odb  # noqa: E402
import utl  # noqa: E402
import pin_gap_repair as R  # noqa: E402
import pin_gap_rules as PR  # noqa: E402


def load(path):
    db = odb.dbDatabase.create()
    db.setLogger(utl.Logger())
    odb.read_db(db, path)
    return db, db.getChip().getBlock()


def net_shapes(blk, tech, net, layer):
    """(metal rects on layer, via pads on layer) of a net: wire paths (layer default width), vias, special wires"""
    metal, pads = [], []
    lw = tech.findLayer(layer).getWidth()
    w = net.getWire()
    if w:
        dec = odb.dbWireDecoder()
        dec.begin(w)
        cur, prev = None, None
        while True:
            op = dec.next()
            if op == odb.dbWireDecoder.END_DECODE:
                break
            if op == odb.dbWireDecoder.PATH:
                cur, prev = dec.getLayer().getName(), None
            elif op == odb.dbWireDecoder.JUNCTION:
                cur = dec.getLayer().getName()
            elif op in (odb.dbWireDecoder.POINT, odb.dbWireDecoder.POINT_EXT):
                p = dec.getPoint()
                if prev is not None and cur == layer and prev != (p[0], p[1]):
                    h = lw // 2
                    metal.append([min(prev[0], p[0]) - h, min(prev[1], p[1]) - h, max(prev[0], p[0]) + h, max(prev[1], p[1]) + h])
                prev = (p[0], p[1])
            elif op in (odb.dbWireDecoder.TECH_VIA, odb.dbWireDecoder.VIA):
                v = dec.getTechVia() if op == odb.dbWireDecoder.TECH_VIA else dec.getVia()
                for b in v.getBoxes():
                    if b.getTechLayer() and b.getTechLayer().getName() == layer and prev is not None:
                        pads.append([prev[0] + b.xMin(), prev[1] + b.yMin(), prev[0] + b.xMax(), prev[1] + b.yMax()])
                cur = dec.getLayer().getName()
    for sw in net.getSWires():
        for b in sw.getWires():
            if b.getTechLayer() and b.getTechLayer().getName() == layer:
                (pads if b.isVia() else metal).append([b.xMin(), b.yMin(), b.xMax(), b.yMax()])
    return metal, pads


def pin_rows(blk):
    rows = []
    for bt in blk.getBTerms():
        n = bt.getNet()
        for bp in bt.getBPins():
            for b in bp.getBoxes():
                rows.append((b.getTechLayer().getName(), n.getName() if n else bt.getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()))
    return rows


def fingerprint(blk):
    """sha256 per category over everything except BPin boxes"""
    cats = {}

    def put(k, lines):
        h = hashlib.sha256("\n".join(sorted(lines)).encode()).hexdigest()
        cats[k] = [len(lines), h]
    put("insts", [f"{i.getName()} {i.getMaster().getName()} {i.getLocation()} {i.getOrient()} {i.getPlacementStatus()}" for i in blk.getInsts()])
    nl, sl = [], []
    for n in blk.getNets():
        its = sorted(f"{t.getInst().getName()}/{t.getMTerm().getName()}" for t in n.getITerms())
        ops = []
        w = n.getWire()
        if w:
            dec = odb.dbWireDecoder()
            dec.begin(w)
            while True:
                op = dec.next()
                if op == odb.dbWireDecoder.END_DECODE:
                    break
                d = ""
                if op in (odb.dbWireDecoder.POINT, odb.dbWireDecoder.POINT_EXT):
                    d = str(tuple(dec.getPoint()))
                elif op == odb.dbWireDecoder.TECH_VIA:
                    d = dec.getTechVia().getName()
                elif op == odb.dbWireDecoder.VIA:
                    d = dec.getVia().getName()
                elif op == odb.dbWireDecoder.PATH:
                    d = dec.getLayer().getName()
                ops.append(f"{op}:{d}")
        nl.append(f"{n.getName()}|{n.getSigType()}|{its}|{'/'.join(ops)}")
        for sw in n.getSWires():
            for b in sw.getWires():
                sl.append(f"{n.getName()} {b.getTechLayer().getName() if b.getTechLayer() else '-'} {b.xMin()} {b.yMin()} {b.xMax()} {b.yMax()} {b.isVia()}")
    put("nets_and_wires", nl)
    put("special_wires", sl)
    put("bterms", [f"{t.getName()} {t.getNet().getName() if t.getNet() else '-'} {t.getIoType()} {t.getSigType()} "
                   f"{[p.getPlacementStatus() for p in t.getBPins()]}" for t in blk.getBTerms()])
    put("obstructions", [f"{o.getTechLayer().getName() if o.getTechLayer() else '-'} {o.xMin()} {o.yMin()} {o.xMax()} {o.yMax()}"
                         for o in blk.getObstructions()])
    return cats


def main():
    layer = os.environ.get("LAYER", "M7")
    na, nb = os.environ["NETS"].split(",")
    opts = json.loads(os.environ.get("OPTS", "{}"))
    db, blk = load(os.environ["ODB"])
    tech = db.getTech()
    if blk.getDbUnitsPerMicron() != 1000:
        print("STOP: dbu per um is", blk.getDbUnitsPerMicron(), "(tool works in nm = dbu 1000)")
        return 2
    L = tech.findLayer(layer)
    rows = pin_rows(blk)
    pins, metal, pads = [], {}, {}
    for nn in (na, nb):
        cand = [r for r in rows if r[0] == layer and r[1] == nn]
        if len(cand) != 1:
            print(f"STOP: {nn} has {len(cand)} pin boxes on {layer}, need exactly 1")
            return 2
        pins.append({"net": nn, "rect": list(cand[0][2:])})
        net = blk.findNet(nn)
        m, p = net_shapes(blk, tech, net, layer)
        metal[nn], pads[nn] = m, p
    ctx = {"min_width": L.getMinWidth() or L.getWidth(), "min_area": L.getArea(), "metal": metal, "pads": pads}
    rep = {"schema": "ot_pin_gap_repair/1", "odb": os.environ["ODB"], "layer": layer, "pins_before": pins, "ctx": ctx,
           "pad_note": "wire widths = layer default width (approximation); via pads = via boxes on the layer at the via point"}
    try:
        edit = R.plan_trim(pins[0], pins[1], layer, ctx, grid=opts.get("grid", 1), max_shift=opts.get("max_shift"))
    except R.RefuseError as e:
        rep["refused"] = str(e)
        json.dump(rep, open(os.environ["REPORT"], "w"), indent=1)
        print("REFUSE:", e)
        return 3
    rep["edit"] = edit
    if os.environ.get("DRY") == "1":
        json.dump(rep, open(os.environ["REPORT"], "w"), indent=1)
        print("DRY:", json.dumps(edit))
        return 0
    before_fp, before_pins = fingerprint(blk), pin_rows(blk)
    done = 0
    for bt in blk.getBTerms():
        if not bt.getNet() or bt.getNet().getName() != edit["net"]:
            continue
        for bp in list(bt.getBPins()):
            boxes = [(b.getTechLayer(), [b.xMin(), b.yMin(), b.xMax(), b.yMax()]) for b in bp.getBoxes()]
            hit = [i for i, (ly, r) in enumerate(boxes) if ly.getName() == layer and r == edit["old"]]
            if not hit:
                continue
            status = bp.getPlacementStatus()
            odb.dbBPin.destroy(bp)                      # dbBox has no destroy in the python API: rebuild this ONE bpin with its boxes
            nbp = odb.dbBPin.create(bt)
            for i, (ly, r) in enumerate(boxes):
                odb.dbBox.create(nbp, ly, *(edit["new"] if i in hit else r))
            nbp.setPlacementStatus(status)
            done += len(hit)
    if done != 1:
        print("STOP: matched", done, "boxes to replace")
        return 2
    if os.path.exists(os.environ["OUT_ODB"]):
        print("STOP: OUT_ODB exists")
        return 2
    odb.write_db(db, os.environ["OUT_ODB"])
    db2, blk2 = load(os.environ["OUT_ODB"])
    after_fp, after_pins = fingerprint(blk2), pin_rows(blk2)
    rem, add = R.pin_diff(before_pins, after_pins)
    rep.update(fingerprint_before=before_fp, fingerprint_after=after_fp, pins_removed=rem, pins_added=add,
               other_categories_equal=before_fp == after_fp, n_pin_boxes=[len(before_pins), len(after_pins)])
    ok = before_fp == after_fp and len(rem) == 1 and len(add) == 1 and list(rem[0][2:]) == edit["old"] and list(add[0][2:]) == edit["new"]
    rep["verdict"] = "ONLY_ONE_BPIN_BOX_CHANGED" if ok else "DIFF_NOT_CLEAN"
    json.dump(rep, open(os.environ["REPORT"], "w"), indent=1)
    print(rep["verdict"], json.dumps(edit))
    return 0 if ok else 4


if __name__ == "__main__":
    rc = main()
    sys.stdout.flush()
    os._exit(rc)
