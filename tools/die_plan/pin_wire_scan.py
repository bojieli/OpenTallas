#!/usr/bin/env python3
"""pin_wire_scan.py -- pin-vs-wire and obstruction-vs-wire scan of a routed ODB on all layers (DIECLK2 12-06).

Why: drt::check_drc reports Short markers against 'obstruction' and instance pins; short_scan.py covers net-vs-net only.  A tile
router that drops abutted nets (region_drt.py) routes blind over their pin shapes; this scan finds those wire/pin overlaps.

    openroad -python -exit pin_wire_scan.py <routed.odb> <out.json> [--bbox x0,y0,x1,y1]   (um; only shapes/instances touching the box)      (writes <out.json> examples, <out.json>.sum counts)

Positive-area overlap only; wire vs pin of a DIFFERENT net, or wire vs master OBS.  Via cuts of regular wires are included.
"""
import collections
import json
import os
import sys

GRID_UM = float(os.environ.get("PWS_GRID_UM", "1.0"))
EXLIM = int(os.environ.get("PWS_EXAMPLES", "8"))     # examples kept per (kind, layer)


def overlaps(a, b):
    """positive-area overlap of two (x0, y0, x1, y1) boxes"""
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def exempt(wire_net, pin_net, own_nets):
    """a wire is not a short against a shape when it is the pin's own net, or (OBS check) a net with an ITerm on that instance"""
    return wire_net == pin_net or wire_net in own_nets


def parse_bbox(argv):
    """['--bbox', 'x0,y0,x1,y1'] anywhere in argv (um) -> (x0, y0, x1, y1) floats, else None; the flag and value are removed from argv"""
    if "--bbox" not in argv:
        return None
    i = argv.index("--bbox")
    v = [float(t) for t in argv[i + 1].split(",")]
    del argv[i:i + 2]
    if len(v) != 4 or v[0] >= v[2] or v[1] >= v[3]:
        raise ValueError("--bbox x0,y0,x1,y1 in um, x0<x1, y0<y1")
    return tuple(v)


def main():
    import odb
    bb = parse_bbox(sys.argv)
    db=odb.dbDatabase.create(); odb.read_db(db,sys.argv[1]); blk=db.getChip().getBlock()
    D = blk.getDbUnitsPerMicron()
    box = tuple(int(round(v * D)) for v in bb) if bb else None
    # Bin size.  Only speed depends on it: every pair that overlaps shares a bin, and `seen` counts it once.  20 um bins held
    # thousands of wires each and one scan took hours; about 1 um keeps the candidate lists short.
    G=max(1,int(round(GRID_UM*D)))
    wires=collections.defaultdict(list)   # (layer,gx,gy) -> [(box,net)]
    def add(layer,b,net):
        if box and not overlaps(b, box):
            return
        t=(b,net)
        for gx in range(b[0]//G,b[2]//G+1):
            for gy in range(b[1]//G,b[3]//G+1): wires[(layer,gx,gy)].append(t)
    for net in blk.getNets():
        w=net.getWire()
        if not w: continue
        it=odb.dbWirePathItr(); it.begin(w); path=odb.dbWirePath(); ps=odb.dbWirePathShape()
        while it.getNextPath(path):
            while it.getNextShape(ps):
                sh=ps.shape
                if sh.isVia():
                    v=sh.getTechVia()
                    if v is None: continue
                    pt=ps.point
                    for bx in v.getBoxes(): add(bx.getTechLayer().getName(),(pt.getX()+bx.xMin(),pt.getY()+bx.yMin(),pt.getX()+bx.xMax(),pt.getY()+bx.yMax()),net.getName())
                else: add(sh.getTechLayer().getName(),(sh.xMin(),sh.yMin(),sh.xMax(),sh.yMax()),net.getName())
        # dbWirePathItr skips RECT. The four signed offsets start at the decoder index.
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
                add(dec.getLayer().getName(), patch, net.getName())
        else:
            raise RuntimeError("wire decoder exceeded opcode count")
    print("wire cells",len(wires),flush=True)
    def TR(tr,b):
        p=odb.Point(b.xMin(),b.yMin()); q=odb.Point(b.xMax(),b.yMax()); tr.apply(p); tr.apply(q)
        return (min(p.getX(),q.getX()),min(p.getY(),q.getY()),max(p.getX(),q.getX()),max(p.getY(),q.getY()))
    res=collections.Counter(); ex=collections.defaultdict(list); seen=set()
    def hits(layer,b):
        """wires that overlap box b with positive area; a wire in several bins of b may come more than once"""
        for gx in range(b[0]//G,b[2]//G+1):
            for gy in range(b[1]//G,b[3]//G+1):
                for w in wires.get((layer,gx,gy),()):
                    if overlaps(w[0],b): yield w
    def shapes(m,inst):
        """[(term name or None for OBS, layer, box relative to the instance offset)] of master m in the orientation of inst"""
        tr=inst.getTransform(); o=tr.getOffset(); ox,oy=o[0],o[1]
        rel=lambda g:(lambda b:(b[0]-ox,b[1]-oy,b[2]-ox,b[3]-oy))(TR(tr,g))
        out=[(None,g.getTechLayer().getName(),rel(g)) for g in m.getObstructions()]
        out+=[(mt.getName(),g.getTechLayer().getName(),rel(g)) for mt in m.getMTerms() for mp in mt.getMPins() for g in mp.getGeometry()]
        return out
    # The shapes of a master are read once per orientation and moved by the instance offset; nets are read only for an instance
    # that has an overlap.  Most instances have none, and reading their terminals was most of the run time.
    cache={}
    for inst in blk.getInsts():
        if box:
            ib = inst.getBBox()
            if not overlaps((ib.xMin(), ib.yMin(), ib.xMax(), ib.yMax()), box):
                continue
        m=inst.getMaster(); key=(m.getName(),str(inst.getOrient()))
        if key not in cache: cache[key]=shapes(m,inst)
        o=inst.getTransform().getOffset(); ox,oy=o[0],o[1]; nets=None
        for term,layer,r in cache[key]:
            b=(r[0]+ox,r[1]+oy,r[2]+ox,r[3]+oy)
            for wb,wn in hits(layer,b):
                if nets is None:
                    nets={it.getMTerm().getName():(it.getNet().getName() if it.getNet() else None) for it in inst.getITerms()}
                    own={n for n in nets.values() if n}
                kind,name,net,o_=("obs",inst.getName(),None,own) if term is None else ("pin",inst.getName()+"/"+term,nets.get(term),())
                if exempt(wn,net,o_): continue
                k=(kind,layer,name,wn,b,wb)
                if k in seen: continue
                seen.add(k); res[(kind,layer)]+=1
                if len(ex[(kind,layer)])<EXLIM: ex[(kind,layer)].append((name,wn,list(b),list(wb)))
    print(dict(res))
    json.dump({"%s|%s"%k:v for k,v in res.items()},open(sys.argv[2]+".sum","w"))
    json.dump({"%s|%s"%k:v for k,v in ex.items()},open(sys.argv[2],"w"))


if __name__ == "__main__":
    main()
