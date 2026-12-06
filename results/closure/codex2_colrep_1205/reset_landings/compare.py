import collections
import json
from pathlib import Path
import odb

def geometry(filename):
    db=odb.dbDatabase.create()
    odb.read_db(db,filename)
    block=db.getChip().getBlock()
    ans={}
    for name in ("net63129","net66599"):
        raw=collections.Counter()
        wire=block.findNet(name).getWire()
        wi=odb.dbWirePathItr();p=odb.dbWirePath();s=odb.dbWirePathShape();wi.begin(wire)
        while wi.getNextPath(p):
            while wi.getNextShape(s):
                shape=s.shape
                if shape.isVia():
                    via=shape.getTechVia() or shape.getVia()
                    raw["VIA",via.getName(),*shape.getViaXY()]+=1
                else:
                    raw[shape.getTechLayer().getName(),shape.xMin(),shape.yMin(),shape.xMax(),shape.yMax()]+=1
        ans[name]=raw
    return ans

before=geometry("/seed.odb")
after=geometry("/work/clean.odb")
results={}
for name in before:
    left=list((before[name]-after[name]).elements())
    right=list((after[name]-before[name]).elements())
    assert left and right and all(r[0]=="M2" for r in left+right), (name,left,right)
    xs=sorted({v for r in left+right for v in [r[1],r[3]]})
    ys=sorted({v for r in left+right for v in [r[2],r[4]]})
    def covered(rs,x,y):
        return any(2*r[1]<x<2*r[3] and 2*r[2]<y<2*r[4] for r in rs)
    xor=0
    for x1,x2 in zip(xs,xs[1:]):
        for y1,y2 in zip(ys,ys[1:]):
            if covered(left,x1+x2,y1+y2) != covered(right,x1+x2,y1+y2):
                xor+=(x2-x1)*(y2-y1)
    assert xor==0,(name,xor)
    results[name]=dict(original_shapes=sorted(left),coalesced_shapes=sorted(right),xor_nm2=xor)
Path("/work/native_shape_xor.json").write_text(json.dumps(results,indent=2)+"\n")
print("NATIVE_RECT_XOR", results, flush=True)
