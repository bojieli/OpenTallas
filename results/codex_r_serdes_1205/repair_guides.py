"""Regenerate guide corridors only for nets the router identified as disconnected."""
from pathlib import Path
import sys
import re
import odb

src,out,log=map(Path,sys.argv[1:])
db=odb.dbDatabase.create()
odb.read_db(db,str(src))
block=db.getChip().getBlock()
names=set(re.findall(r"\[ERROR DRT-0218\] Guide is not connected to design for net (\S+)",log.read_text()))
if not names: raise ValueError("missing failed net names")
grid=block.getGCellGrid()
xs=grid.getGridX(); ys=grid.getGridY()
dx=xs[1]-xs[0];dy=ys[1]-ys[0]
layers=[db.getTech().findLayer(f"M{n}") for n in range(1,9)]
for name in sorted(names):
    net=block.findNet(name)
    assert net and not net.getWire() and not net.getBTerms()
    pins=[(it.getBBox(),it.getInst().getName(),it.getMTerm().getName()) for it in net.getITerms()]
    assert len(pins)>=2
    for guide in list(net.getGuides()): odb.dbGuide.destroy(guide)
    boxes=[b for b,_,_ in pins]
    px=min(b.xMin() for b in boxes);py=min(b.yMin() for b in boxes)
    qx=max(b.xMax() for b in boxes);qy=max(b.yMax() for b in boxes)
    def snap(b):
        return odb.Rect(max(xs[0],xs[0]+((b.xMin()-xs[0])//dx-2)*dx),
                        max(ys[0],ys[0]+((b.yMin()-ys[0])//dy-2)*dy),
                        min(xs[-1],xs[0]+((b.xMax()-xs[0])//dx+3)*dx),
                        min(ys[-1],ys[0]+((b.yMax()-ys[0])//dy+3)*dy))
    # On one continuous M2-M5 corridor, all pins have local M1/M2 access
    # and adjacent-layer guides overlap through the full initial search box.
    main=snap(odb.Rect(px,py,qx,qy))
    for idx in range(1,5):
        odb.dbGuide_create(net,layers[idx],layers[idx+1] if idx<4 else layers[idx-1],main,False)
    for b,inst,term in pins:
        for x in range(xs[0]+((b.xMin()-xs[0])//dx)*dx,b.xMax(),dx):
            for y in range(ys[0]+((b.yMin()-ys[0])//dy)*dy,b.yMax(),dy):
                r=odb.Rect(x,y,x+dx,y+dy)
                g=odb.dbGuide_create(net,layers[0],layers[1],r,False)
                g.setIsConnectedToTerm(True)
                odb.dbGuide_create(net,layers[1],layers[0],r,False)
    print("GUIDE_REPAIR",name,len(pins),main.xMin(),main.yMin(),main.xMax(),main.yMax(),flush=True)
odb.write_db(db,str(out))
