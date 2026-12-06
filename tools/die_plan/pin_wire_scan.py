#!/usr/bin/env python3
"""pin_wire_scan.py -- pin-vs-wire and obstruction-vs-wire scan of a routed ODB on all layers (DIECLK2 12-06).

Why: drt::check_drc reports Short markers against 'obstruction' and instance pins; short_scan.py covers net-vs-net only.  A tile
router that drops abutted nets (region_drt.py) routes blind over their pin shapes; this scan finds those wire/pin overlaps.

    openroad -python -exit pin_wire_scan.py <routed.odb> <out.json>      (writes <out.json> examples, <out.json>.sum counts)

Positive-area overlap only; wire vs pin of a DIFFERENT net, or wire vs master OBS.  Via cuts of regular wires are included.
"""
import collections
import json
import sys


def overlaps(a, b):
    """positive-area overlap of two (x0, y0, x1, y1) boxes"""
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def main():
    import odb
    db=odb.dbDatabase.create(); odb.read_db(db,sys.argv[1]); blk=db.getChip().getBlock()
    G=20000
    wires=collections.defaultdict(list)   # (layer,gx,gy) -> [(box,net)]
    def add(layer,b,net):
        for gx in range(b[0]//G,b[2]//G+1):
            for gy in range(b[1]//G,b[3]//G+1): wires[(layer,gx,gy)].append((b,net))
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
    print("wire cells",len(wires),flush=True)
    def TR(tr,b):
        p=odb.Point(b.xMin(),b.yMin()); q=odb.Point(b.xMax(),b.yMax()); tr.apply(p); tr.apply(q)
        return (min(p.getX(),q.getX()),min(p.getY(),q.getY()),max(p.getX(),q.getX()),max(p.getY(),q.getY()))
    res=collections.Counter(); ex=collections.defaultdict(list); seen=set()
    def chk(layer,b,kind,name,net):
        for gx in range(b[0]//G,b[2]//G+1):
            for gy in range(b[1]//G,b[3]//G+1):
                for wb,wn in wires.get((layer,gx,gy),()):
                    if wn==net: continue
                    if overlaps(wb,b):
                        k=(kind,layer,name,wn,b,wb)
                        if k in seen: continue
                        seen.add(k); res[(kind,layer)]+=1
                        if len(ex[(kind,layer)])<8: ex[(kind,layer)].append((name,wn,list(b),list(wb)))
    for inst in blk.getInsts():
        m=inst.getMaster(); tr=inst.getTransform()
        nets={}
        for it in inst.getITerms():
            n=it.getNet(); nets[it.getMTerm().getName()]=n.getName() if n else None
        for ob in m.getObstructions():
            chk(ob.getTechLayer().getName(),TR(tr,ob),"obs",inst.getName(),None)
        for mt in m.getMTerms():
            for mp in mt.getMPins():
                for g in mp.getGeometry():
                    chk(g.getTechLayer().getName(),TR(tr,g),"pin",inst.getName()+"/"+mt.getName(),nets.get(mt.getName()))
    print(dict(res))
    json.dump({"%s|%s"%k:v for k,v in res.items()},open(sys.argv[2]+".sum","w"))
    json.dump({"%s|%s"%k:v for k,v in ex.items()},open(sys.argv[2],"w"))


if __name__ == "__main__":
    main()
