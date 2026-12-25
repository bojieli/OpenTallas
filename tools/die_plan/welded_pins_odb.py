"""welded_pins_odb.py: database part of the welded-pin check (read only; `openroad -python -no_init -exit welded_pins_odb.py`).

env: ODB (routed database), PLAN (hold ECO plan: capture_pin TAB n, `out:` rows and # lines skipped), REPORT (json out), TOOLDIR (this folder)
Every shape of every dbMPin of the candidate pins' instances and of the instances near them (bucket grid over the candidates' shapes,
one pass over the instances), transformed to the die frame; die ports from their dbBPin boxes.  Judgement: welded_pins.judge.
"""
import json
import os
import sys
import time

sys.path.insert(0, os.environ["TOOLDIR"])
import odb  # noqa: E402
import utl  # noqa: E402
import pin_gap_rules as PR  # noqa: E402
import welded_pins as W  # noqa: E402

LOGGER = utl.Logger()
BUCKET = 20000            # nm
MARGIN = 200              # nm: above the largest minimum gap (72 nm)


def nm(v, dbu):
    return PR.to_nm(v, dbu)


def inst_pin_shapes(inst, mterm, dbu):
    xf = inst.getTransform()
    out = []
    for mp in mterm.getMPins():
        for b in mp.getGeometry():
            lay = b.getTechLayer()
            if lay is None:
                continue                      # via boxes of a pin carry no routing layer
            p0, p1 = odb.Point(b.xMin(), b.yMin()), odb.Point(b.xMax(), b.yMax())
            xf.apply(p0)                      # dbTransform.apply takes a Point in this build (Rect overload does not accept the python Rect)
            xf.apply(p1)
            out.append((lay.getName(), (nm(min(p0.x(), p1.x()), dbu), nm(min(p0.y(), p1.y()), dbu),
                                        nm(max(p0.x(), p1.x()), dbu), nm(max(p0.y(), p1.y()), dbu))))
    return out


def find_pin(blk, name):
    """inst/pin with a '/' in either part: try every split from the right"""
    for i in range(len(name) - 1, 0, -1):
        if name[i] == "/":
            inst = blk.findInst(name[:i])
            if inst is not None:
                it = inst.findITerm(name[i + 1:])
                if it is not None:
                    return inst, it
    return None, None


def main():
    t0 = time.time()
    db = odb.dbDatabase.create()
    db.setLogger(LOGGER)
    odb.read_db(db, os.environ["ODB"])
    blk = db.getChip().getBlock()
    dbu = blk.getDbUnitsPerMicron()
    rows = [ln.split("\t")[0] for ln in open(os.environ["PLAN"]).read().splitlines() if ln and not ln.startswith("#")]
    cands, unresolved, cinsts = [], [], set()
    for name in rows:
        if name.startswith("out:"):
            continue
        inst, it = find_pin(blk, name)
        if inst is None:
            unresolved.append(name)
            continue
        net = it.getNet()
        cands.append({"inst": inst.getName(), "pin": it.getMTerm().getName(), "net": net.getName() if net else None,
                      "shapes": inst_pin_shapes(inst, it.getMTerm(), dbu)})
        cinsts.add(inst.getName())
    grid = {}
    for c in cands:
        for _l, r in c["shapes"]:
            for gx in range((r[0] - MARGIN) // BUCKET, (r[2] + MARGIN) // BUCKET + 1):
                for gy in range((r[1] - MARGIN) // BUCKET, (r[3] + MARGIN) // BUCKET + 1):
                    grid.setdefault((gx, gy), []).append(r)
    near = []
    ninst = 0
    for inst in blk.getInsts():
        ninst += 1
        bb = inst.getBBox()
        x0, y0, x1, y1 = nm(bb.xMin(), dbu), nm(bb.yMin(), dbu), nm(bb.xMax(), dbu), nm(bb.yMax(), dbu)
        hit = False
        for gx in range((x0 - MARGIN) // BUCKET, (x1 + MARGIN) // BUCKET + 1):
            for gy in range((y0 - MARGIN) // BUCKET, (y1 + MARGIN) // BUCKET + 1):
                for r in grid.get((gx, gy), ()):
                    if r[0] - MARGIN <= x1 and r[2] + MARGIN >= x0 and r[1] - MARGIN <= y1 and r[3] + MARGIN >= y0:
                        hit = True
                        break
                if hit:
                    break
            if hit:
                break
        if hit:
            near.append(inst)
    others = []
    for inst in near:
        for it in inst.getITerms():
            mt = it.getMTerm()
            if mt.getSigType() in ("POWER", "GROUND") and not mt.getMPins():
                continue
            sh = inst_pin_shapes(inst, mt, dbu)
            if sh:
                net = it.getNet()
                others.append({"inst": inst.getName(), "pin": mt.getName(), "net": net.getName() if net else None, "shapes": sh})
    for bt in blk.getBTerms():
        sh = [(b.getTechLayer().getName(), (nm(b.xMin(), dbu), nm(b.yMin(), dbu), nm(b.xMax(), dbu), nm(b.yMax(), dbu)))
              for bp in bt.getBPins() for b in bp.getBoxes() if b.getTechLayer() is not None]
        if sh:
            net = bt.getNet()
            others.append({"inst": None, "pin": bt.getName(), "net": net.getName() if net else bt.getName(), "shapes": sh})
    rep = W.judge(cands, others)
    rep.update(schema="ot_welded_pins/1", candidates=len(cands), unresolved=unresolved, instances=ninst, near_instances=len(near),
               neighbour_pins=len(others), seconds=round(time.time() - t0, 1), odb=os.environ["ODB"])
    json.dump(rep, open(os.environ["REPORT"], "w"), indent=1)
    print("OT_WELDED welded %d too_close %d candidates %d unresolved %d" % (rep["welded_pins"], rep["too_close_pairs"], len(cands), len(unresolved)))
    return 0


sys.exit(main())
