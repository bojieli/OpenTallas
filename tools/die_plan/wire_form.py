#!/usr/bin/env python3
"""wire_form.py -- routed wires that the router's DRC (check_drc, detailed_route) reads differently from what the database holds.

A wire in the database is a chain of pieces (newPath ... points, vias, rectangles).  Measured with real check_drc in openroad/orfs:asap7lock-ot6
(TOOLFIX 12-25, 60 random wires with 212 segments, all predicted right; test_wire_form.py holds the cases):

  wrong_layer   After a via the reader compares the via with the layer at the START of the piece, not with the current one.  It goes on with
                the via's lower layer if the via's upper layer is that start layer, else with the upper layer.  A second via in one piece is
                therefore often read on the wrong layer: false shorts there, and a real short on the true layer stays unseen.
  unread_patch  A patch rectangle that follows the end of a segment inside the piece is not read at all.

A database with such a wire has no provable DRC count, neither 0 nor any other.  Nothing is wrong with the metal itself: the net has to be
written again with a new piece for every segment, via and patch.  The block does not have to be rebuilt.

  openroad -python -exit wire_form.py          ODB= database, OUT= json; only reads
"""
import json
import os
import sys

KINDS = ("wrong_layer", "unread_patch")


def judge_ops(ops):
    """ops of one wire: ("NEW", level) | ("PT", x, y) | ("VIA", lower level, upper level, name) | ("RECT",) -> list of findings, one for each
    point or rectangle that the router's DRC reads differently"""
    out, true, read, start, via, point, seg_end = [], None, None, None, None, None, False
    for o in ops:
        if o[0] == "NEW":
            true = read = start = o[1]
            via, point, seg_end = None, None, False
        elif true is None:
            raise ValueError("wire starts with %s, not with a new piece" % o[0])
        elif o[0] == "VIA":
            lo, hi = o[1], o[2]
            if true not in (lo, hi):
                raise ValueError("via %s does not touch level %d" % (o[3], true))
            true = lo if true == hi else hi
            read = lo if start == hi else hi
            via, seg_end = o[3], False
        elif o[0] == "PT":
            if point is not None and via and read != true:
                out.append(dict(kind="wrong_layer", via=via, true=true, read=read, at=list(point)))
            seg_end, point = point is not None, (o[1], o[2])
        elif o[0] == "RECT":
            if seg_end:
                out.append(dict(kind="unread_patch", via=via, true=true, read=None, at=list(point)))
            elif via and read != true:
                out.append(dict(kind="wrong_layer", via=via, true=true, read=read, at=list(point) if point else None))
        else:
            raise ValueError("unknown wire step %r" % (o[0],))
    return out


def wire_ops(odb, wire):
    """the steps of a dbWire for judge_ops(); a step this function does not know is an error, never skipped"""
    D = odb.dbWireDecoder
    new = {getattr(D, k) for k in ("PATH", "SHORT", "VWIRE", "JUNCTION")}
    skip = {getattr(D, k) for k in ("ITERM", "BTERM", "RULE")}
    d, ops = D(), []
    d.begin(wire)
    while True:
        k = d.next()
        if k == D.END_DECODE:
            return ops
        if k in new:
            ops.append(("NEW", d.getLayer().getRoutingLevel()))
        elif k in (D.POINT, D.POINT_EXT):
            p = d.getPoint()
            ops.append(("PT", p[0], p[1]))
        elif k in (D.VIA, D.TECH_VIA):
            v = d.getTechVia() if k == D.TECH_VIA else d.getVia()
            ops.append(("VIA", v.getBottomLayer().getRoutingLevel(), v.getTopLayer().getRoutingLevel(), v.getName()))
        elif k == D.RECT:
            ops.append(("RECT",))
        elif k not in skip:
            raise ValueError("wire step %r is not known" % (k,))


def scan(odb, block, cap=200):
    """-> {wires, nets: {kind: number}, first: findings with net and layer names, at most cap nets}"""
    tech = block.getDb().getTech()
    name = lambda level: tech.findRoutingLayer(level).getName()     # noqa: E731
    wires, nets, first = 0, dict.fromkeys(KINDS, 0), []
    for net in block.getNets():
        wire = net.getWire()
        if not wire:
            continue
        wires += 1
        try:
            found = judge_ops(wire_ops(odb, wire))
        except ValueError as e:
            raise ValueError("net %s: %s" % (net.getName(), e))
        for kind in {f["kind"] for f in found}:
            nets[kind] += 1
        if found and len(first) < cap:
            f = found[0]
            first.append(dict(net=net.getName(), findings=len(found), kind=f["kind"], after_via=f["via"], layer=name(f["true"]),
                              read_as=name(f["read"]) if f["read"] else None, at=f["at"]))
    return dict(schema="opentallas.wire_form.v1", wires=wires, nets=nets, first=first)


def text(r, limit=5):
    """one line for people"""
    n = r["nets"]
    head = "; ".join("%s after %s on %s%s at %s" % (f["net"], f["after_via"] or "segment", f["layer"],
                                                    " read as " + f["read_as"] if f["read_as"] else " patch not read", f["at"]) for f in r["first"][:limit])
    return ("NOT PROVABLE: %d net(s) read on a wrong layer, %d net(s) with unread patches of %d wires (%s). The metal is not the fault: "
            "write these nets again piece by piece, no rebuild" % (n["wrong_layer"], n["unread_patch"], r["wires"], head))


def main():
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ["ODB"])
    r = scan(odb, db.getChip().getBlock())
    with open(os.environ["OUT"], "w") as f:
        json.dump(r, f, indent=1)
    print("WIRE_FORM", json.dumps(r["nets"]), "wires", r["wires"])
    sys.stdout.flush()


if __name__ == "__main__":
    main()
