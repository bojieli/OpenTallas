"""pin_gap_odb.py: database part of pin_gap_repair (runs under `openroad -python -no_init -exit pin_gap_odb.py`, orfs image).

env: ODB (input, read only), OUT_ODB (new database, must not exist; written to OUT_ODB.tmp and renamed only after a clean comparison), REPORT (json), LAYER (default M7), NETS "netA,netB",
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


LOGGER = utl.Logger()   # kept alive for the whole run: a temporary was garbage-collected and write_db of a 1.7 GB database then segfaulted (pushScope)


def load(path):
    db = odb.dbDatabase.create()
    db.setLogger(LOGGER)
    odb.read_db(db, path)
    return db, db.getChip().getBlock()


def net_shapes(blk, tech, net, layer):
    """(metal rects on layer, via pads on layer) of a net: wire paths (layer default width), vias, special wires"""
    metal, pads = [], []
    lw = tech.findLayer(layer).getWidth()
    ndr = net.getNonDefaultRule()          # actual width: the net's non-default rule on this layer, else the layer default
    if ndr:
        lr = ndr.getLayerRule(tech.findLayer(layer))
        if lr and lr.getWidth():
            lw = lr.getWidth()
    w = net.getWire()
    if w:
        dec = odb.dbWireDecoder()
        dec.begin(w)
        cur, prev, lw_path = None, None, lw
        while True:
            op = dec.next()
            if op == odb.dbWireDecoder.END_DECODE:
                break
            if op == odb.dbWireDecoder.PATH:
                cur, prev = dec.getLayer().getName(), None
                lw_path = lw
            elif op == odb.dbWireDecoder.RULE:
                r = dec.getRule()               # per-path rule (wire-level NDR)
                lw_path = r.getWidth() if r and r.getWidth() else lw
            elif op == odb.dbWireDecoder.JUNCTION:
                cur = dec.getLayer().getName()
            elif op in (odb.dbWireDecoder.POINT, odb.dbWireDecoder.POINT_EXT):
                p = dec.getPoint()
                if prev is not None and cur == layer and prev != (p[0], p[1]):
                    h = lw_path // 2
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


def pin_groups(blk):
    """per bterm: the BPins as sorted tuples of boxes (grouping of boxes into BPins; order of BPins is not kept)"""
    out = []
    for bt in blk.getBTerms():
        g = sorted(tuple(sorted((b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()) for b in bp.getBoxes()))
                   for bp in bt.getBPins())
        out.append((bt.getName(), tuple(g)))
    return sorted(out)


def access_points(blk):
    n = 0
    for bt in blk.getBTerms():
        for bp in bt.getBPins():
            try:
                n += len(bp.getAccessPoints())
            except Exception:    # noqa: BLE001  (API absent in this build: counted as unknown below)
                return None
    return n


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
    put("bpin_status", [f"{t.getName()} {sorted(str(p.getPlacementStatus()) for p in t.getBPins())}" for t in blk.getBTerms()])
    put("obstructions", [f"{o.getBBox().getTechLayer().getName() if o.getBBox().getTechLayer() else '-'} {o.getBBox().xMin()} {o.getBBox().yMin()} "
                         f"{o.getBBox().xMax()} {o.getBBox().yMax()}" for o in blk.getObstructions()])
    return cats


def main():
    layer = os.environ.get("LAYER", "M7")
    pairs = [tuple(x.split(",")) for x in os.environ["NETS"].split(";") if x.strip()]    # "a,b" or "a,b;c,d": several pairs of ONE database
    opts = json.loads(os.environ.get("OPTS", "{}"))
    db, blk = load(os.environ["ODB"])
    tech = db.getTech()
    if blk.getDbUnitsPerMicron() != 1000:
        print("STOP: dbu per um is", blk.getDbUnitsPerMicron(), "(tool works in nm = dbu 1000)")
        return 2
    L = tech.findLayer(layer)
    rows = pin_rows(blk)
    cur, metal, pads = {}, {}, {}
    for nn in sorted({n for pr in pairs for n in pr}):
        cand = [r for r in rows if r[0] == layer and r[1] == nn]
        if len(cand) != 1:
            print(f"STOP: {nn} has {len(cand)} pin boxes on {layer}, need exactly 1")
            return 2
        cur[nn] = list(cand[0][2:])
        metal[nn], pads[nn] = net_shapes(blk, tech, blk.findNet(nn), layer)
    ctx = {"min_width": L.getMinWidth() or L.getWidth(), "min_area": L.getArea(), "metal": metal, "pads": pads}
    rep = {"schema": "ot_pin_gap_repair/2", "odb": os.environ["ODB"], "layer": layer, "pairs": [list(x) for x in pairs],
           "pins_before": dict(cur), "ctx": ctx,
           "shape_note": "wire width = net NDR width on the layer, a per-path rule, else the layer default; via pads = via boxes on the layer at the via point"}
    edits = []
    for na, nb in pairs:             # pairs are planned one after the other on the CURRENT pin rectangles (a pin in two pairs is trimmed twice, not twice from the original)
        try:
            e = R.plan_trim({"net": na, "rect": cur[na]}, {"net": nb, "rect": cur[nb]}, layer, ctx, grid=opts.get("grid", 1), max_shift=opts.get("max_shift"))
        except R.RefuseError as ex:
            rep["refused"] = f"pair {na} / {nb}: {ex}"
            rep["edits_planned_before_refusal"] = edits
            json.dump(rep, open(os.environ["REPORT"], "w"), indent=1)
            print("REFUSE:", rep["refused"])
            return 3
        cur[e["net"]] = e["new"]
        edits.append(e)
    rep["edits"], rep["edit"] = edits, edits[0]
    if os.environ.get("DRY") == "1":
        json.dump(rep, open(os.environ["REPORT"], "w"), indent=1)
        print("DRY:", json.dumps(edits))
        return 0
    before_fp, before_pins, before_groups, ap_before = fingerprint(blk), pin_rows(blk), pin_groups(blk), access_points(blk)
    rep["access_points_before"] = ap_before
    allow_drop = os.environ.get("ALLOW_AP_DROP") == "1"
    if ap_before is None:
        rep["access_points_note"] = "NOT COVERED: this OpenROAD build has no dbBPin.getAccessPoints; the rebuilt BPin carries none"
    drop = []                                   # access points OF THE EDITED BPINS: rebuilding them drops them
    for e in edits:
        for bt in blk.getBTerms():
            if bt.getNet() and bt.getNet().getName() == e["net"]:
                for bp in bt.getBPins():
                    if any(b.getTechLayer().getName() == layer and [b.xMin(), b.yMin(), b.xMax(), b.yMax()] == e["old"] for b in bp.getBoxes()):
                        for ap in bp.getAccessPoints():
                            drop.append({"net": e["net"], "point": list(ap.getPoint()), "layer": ap.getLayer().getName() if ap.getLayer() else None})
    rep["access_points_of_edited_bpins_dropped"] = drop
    if drop and not allow_drop:
        rep["refused"] = (f"the edited BPins carry {len(drop)} access point(s); rebuilding them drops them (this tool cannot copy them). "
                          "Re-run with ALLOW_AP_DROP=1 only if COORD accepts the loss (derived router data; the list is in the report). "
                          "A database trimmed this way is not routed again without a new pin access step")
        json.dump(rep, open(os.environ["REPORT"], "w"), indent=1)
        print("REFUSE:", rep["refused"])
        return 3
    # edits of one pin are chained (old of the second = new of the first): apply in order on the live database
    for e in edits:
        done = 0
        for bt in blk.getBTerms():
            if not bt.getNet() or bt.getNet().getName() != e["net"]:
                continue
            for bp in list(bt.getBPins()):
                boxes = [(b.getTechLayer(), [b.xMin(), b.yMin(), b.xMax(), b.yMax()]) for b in bp.getBoxes()]
                hit = [i for i, (ly, r) in enumerate(boxes) if ly.getName() == layer and r == e["old"]]
                if not hit:
                    continue
                status = bp.getPlacementStatus()
                odb.dbBPin.destroy(bp)                  # dbBox has no destroy in the python API: rebuild this ONE bpin with its boxes
                nbp = odb.dbBPin.create(bt)
                for i, (ly, r) in enumerate(boxes):
                    odb.dbBox.create(nbp, ly, *(e["new"] if i in hit else r))
                nbp.setPlacementStatus(status)
                done += len(hit)
        if done != 1:
            print("STOP: matched", done, "boxes to replace for", e["net"])
            return 2
    out = os.environ["OUT_ODB"]
    tmp = out + ".tmp"
    if os.path.exists(out) or os.path.exists(tmp):
        print("STOP: OUT_ODB or its .tmp exists")
        return 2
    odb.write_db(db, tmp)
    odb.dbDatabase.destroy(db)           # free the edited database before the reload: halves the peak memory
    db2, blk2 = load(tmp)
    after_fp, after_pins, after_groups = fingerprint(blk2), pin_rows(blk2), pin_groups(blk2)
    if os.environ.get("FORCE_BAD_COMPARE") == "1":      # test hook: pretend the reloaded database differs
        after_fp["insts"] = [0, "forced"]
    rem, add = R.pin_diff(before_pins, after_pins)
    exp_pins, exp_groups = list(before_pins), before_groups
    for e in edits:                  # the expected state: the edits applied one by one to the BEFORE state
        ob, nb_ = (layer, *e["old"]), (layer, *e["new"])
        exp_pins = [(r[0], r[1], *e["new"]) if (r[0], *r[2:]) == ob and r[1] == e["net"] else r for r in exp_pins]
        exp_groups = [(n, tuple(sorted(tuple(sorted(nb_ if (n == e["net"] and b == ob) else b for b in grp)) for grp in groups))) for n, groups in exp_groups]
    if os.environ.get("FORCE_BAD_PINS") == "1" and exp_pins:      # test hook: one expected pin box is wrong
        exp_pins[0] = (*exp_pins[0][:2], exp_pins[0][2] + 1, *exp_pins[0][3:])
    got = [(n, tuple(sorted(g))) for n, g in after_groups]
    exp = [(n, tuple(sorted(g))) for n, g in exp_groups]
    rep.update(fingerprint_before=before_fp, fingerprint_after=after_fp, pins_removed=rem, pins_added=add,
               other_categories_equal=before_fp == after_fp, n_pin_boxes=[len(before_pins), len(after_pins)],
               bpin_grouping_as_expected=sorted(exp) == sorted(got), access_points_after=access_points(blk2),
               pins_as_expected=sorted(map(tuple, exp_pins)) == sorted(map(tuple, after_pins)))
    ok = (before_fp == after_fp and rep["pins_as_expected"] and rep["bpin_grouping_as_expected"]
          and (ap_before is None or rep["access_points_after"] == ap_before - len(drop)))
    n = len(edits)
    rep["verdict"] = ((f"ONLY_{n}_BPIN_BOX{'ES' if n > 1 else ''}_CHANGED" if n > 1 else "ONLY_ONE_BPIN_BOX_CHANGED")
                      + (f"_APS_DROPPED:{len(drop)}" if drop else "")) if ok else "DIFF_NOT_CLEAN"
    if ok:
        os.rename(tmp, out)             # the new database appears under its name only after a clean comparison
    else:
        os.remove(tmp)
        rep["new_database"] = "NOT WRITTEN (comparison not clean)"
    json.dump(rep, open(os.environ["REPORT"], "w"), indent=1)
    print(rep["verdict"], json.dumps(edits))
    return 0 if ok else 4


if __name__ == "__main__":
    rc = main()
    sys.stdout.flush()
    os._exit(rc)
