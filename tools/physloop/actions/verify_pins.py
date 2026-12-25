#!/usr/bin/env python3
"""verify_pins.py -- are the pins of the named instances connected by routed metal?   (eco_reroute --verify-pins)

Why: an ECO route reported 0 open nets and 0 DRVs while the 16 clone flops' clock pins were not connected: the leaf clock nets were FIXED
with their pre-ECO wire and the router never saw the new pin.  A pin is CONNECTED when its net has a wire and some wire / via shape of that
net touches the pin's geometry (closed boxes, any layer); a net with fewer than 2 terminals needs no wire.

    openroad -python -exit verify_pins.py     env VP_DB=<odb> VP_INSTS=<file: one instance name per line> VP_OUT=<json>
                                              [VP_LEN_NETS=<file of net names> VP_BEFORE_DB=<odb>]  wire length before / after of those nets
Prints `VERIFY_PINS clones connected C/N pins P/T` and, per net, `VERIFY_LEN net before after changed`.  Exit 0 = measured (the caller judges), 2 = could not."""
import json
import os
import sys


def touches(shapes, box):
    """shapes [(x0, y0, x1, y1)], box (x0, y0, x1, y1): any closed-box contact"""
    bx0, by0, bx1, by1 = box
    return any(s[0] <= bx1 and s[2] >= bx0 and s[1] <= by1 and s[3] >= by0 for s in shapes)


def judge(pins):
    """pins [dict(inst, pin, net, terms, shapes (list), box)] -> (records, clones_ok, clones_total, pins_ok, pins_total)"""
    recs, by = [], {}
    for p in pins:
        if p["terms"] < 2:
            ok, why = True, "single-terminal net"
        elif not p["shapes"]:
            ok, why = False, "net has no wire"
        elif not touches(p["shapes"], p["box"]):
            ok, why = False, "no wire / via shape of the net touches the pin"
        else:
            ok, why = True, ""
        recs.append(dict(inst=p["inst"], pin=p["pin"], net=p["net"], ok=ok, why=why))
        by.setdefault(p["inst"], []).append(ok)
    return recs, sum(all(v) for v in by.values()), len(by), sum(r["ok"] for r in recs), len(recs)


def net_shapes(odb, net, pin=None):
    out, wlen = [], 0
    w = net.getWire()
    if not w:
        return out, 0
    path, ps, itr = odb.dbWirePath(), odb.dbWirePathShape(), odb.dbWirePathItr()
    itr.begin(w)
    while itr.getNextPath(path):
        while itr.getNextShape(ps):
            s = ps.shape
            out.append((s.xMin(), s.yMin(), s.xMax(), s.yMax()))
            if not s.isVia():
                wlen += max(s.xMax() - s.xMin(), s.yMax() - s.yMin())
    # A patch can complete a pin landing without adding a centre-line length.
    # Check against actual port metal so a patch on another layer cannot connect it.
    if pin is not None:
        ports = list(pin.getGeometries())
        dec = odb.dbWireDecoder()
        dec.begin(w)
        for _op_index in range(w.length() + 1):
            op = dec.next()
            if op == dec.END_DECODE:
                break
            if op == dec.RECT:
                j = dec.getJunctionId()
                x, y = dec.getPoint()
                dx0, dy0, dx1, dy1 = (w.getData(j + i) for i in range(4))
                patch = (x + min(dx0, dx1), y + min(dy0, dy1), x + max(dx0, dx1), y + max(dy0, dy1))
                if any(layer.getName() == dec.getLayer().getName()
                       and touches([patch], (r.xMin(), r.yMin(), r.xMax(), r.yMax())) for layer, r in ports):
                    out.append(patch)
        else:
            raise RuntimeError("wire decoder exceeded opcode count")
    return out, wlen


def main():
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ["VP_DB"])
    blk = db.getChip().getBlock()
    insts = [l.strip() for l in open(os.environ["VP_INSTS"]) if l.strip() and not l.startswith("#")]
    pins = []
    for nm in insts:
        i = blk.findInst(nm)
        if i is None:
            pins.append(dict(inst=nm, pin="*", net="", terms=2, shapes=[], box=(0, 0, 0, 0)))
            continue
        for it in i.getITerms():
            if it.getSigType() in ("POWER", "GROUND") or it.isSpecial():
                continue
            n = it.getNet()
            b = it.getBBox()
            if n is None:
                pins.append(dict(inst=nm, pin=it.getMTerm().getName(), net="", terms=2, shapes=[], box=(0, 0, 0, 0)))
                continue
            sh, _ = net_shapes(odb, n, it)
            pins.append(dict(inst=nm, pin=it.getMTerm().getName(), net=n.getName(), terms=len(n.getITerms()) + len(n.getBTerms()), shapes=sh,
                             box=(b.xMin(), b.yMin(), b.xMax(), b.yMax())))
    recs, cok, ctot, pok, ptot = judge(pins)
    lens = []
    if os.environ.get("VP_LEN_NETS"):
        names = [l.strip() for l in open(os.environ["VP_LEN_NETS"]) if l.strip()]
        before = {}
        if os.environ.get("VP_BEFORE_DB"):
            d2 = odb.dbDatabase.create()
            odb.read_db(d2, os.environ["VP_BEFORE_DB"])
            b2 = d2.getChip().getBlock()
            for nm in names:
                n = b2.findNet(nm)
                before[nm] = net_shapes(odb, n)[1] if n else None
        for nm in names:
            n = blk.findNet(nm)
            a = net_shapes(odb, n)[1] if n else None
            lens.append(dict(net=nm, before=before.get(nm), after=a, changed=(before.get(nm) != a) if before else None))
            print("VERIFY_LEN", nm, before.get(nm), a, lens[-1]["changed"], flush=True)
    for r in recs:
        if not r["ok"]:
            print("VERIFY_OPEN", r["inst"], r["pin"], r["net"], r["why"], flush=True)
    print("VERIFY_PINS clones connected %d/%d pins %d/%d" % (cok, ctot, pok, ptot), flush=True)
    json.dump(dict(clones_ok=cok, clones=ctot, pins_ok=pok, pins=ptot, open=[r for r in recs if not r["ok"]], lens=lens), open(os.environ["VP_OUT"], "w"), indent=1)
    sys.stdout.flush()
    os._exit(0)


if __name__ == "__main__":
    main()
