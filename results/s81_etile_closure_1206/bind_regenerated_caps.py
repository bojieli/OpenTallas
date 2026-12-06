"""Bind each isolated one-DBU router patch to a same-net inward rectangle."""
import json, os
from pathlib import Path
import odb

out = Path("/out")
source = json.loads(Path("/seam/obs.json").read_text())
targets = {(net, tuple(box)): row["layer"] if "layer" in row else row["category"].split(".")[0]
           for row in source["rows"] for net, box, kind in row["parent"] if kind == "rect_patch"}
assert len(targets)==4, targets
db = odb.dbDatabase.create()
odb.read_db(db, "/input.odb")
block = db.getChip().getBlock()
assert block.getDbUnitsPerMicron()==1000
D = odb.dbWireDecoder

def covers(outer, inner):
    return all(outer[i] <= inner[i] for i in (0,1)) and all(outer[i] >= inner[i] for i in (2,3))

bindings = []
for (name,target),layer in sorted(targets.items()):
    net = block.findNet(name)
    assert net is not None,name
    wire=net.getWire()
    decoder=D()
    decoder.begin(wire)
    patches=[]
    point=None
    while True:
        opcode=decoder.next()
        if opcode==D.END_DECODE:
            break
        if opcode==D.POINT:
            point=decoder.getPoint()
        elif opcode==D.POINT_EXT:
            point=decoder.getPoint_ext()[:2]
        elif opcode==D.RECT:
            assert point is not None
            j=decoder.getJunctionId()
            raw=tuple(wire.getData(j+i) for i in range(4))
            x,y=point
            a,b,c,d=raw
            rect=(x+min(a,c),y+min(b,d),x+max(a,c),y+max(b,d))
            patches.append((decoder.getLayer().getName(),rect,raw))
    matches=[(n,raw) for n,(l,r,raw) in enumerate(patches) if (l,r)==(layer,target)]
    assert len(matches)==1,(name,target,matches)
    n,raw=matches[0]
    assert (target[2]-target[0],target[3]-target[1]) in ((1,24),(24,1)),target
    delta=(-1,0,-1,0) if layer=="M4" else (0,1,0,1)
    new_target=tuple(a+b for a,b in zip(target,delta))
    new_raw=tuple(a+b for a,b in zip(raw,delta))
    witnesses=[r for i,(l,r,old) in enumerate(patches) if i!=n and l==layer and covers(r,new_target)]
    if not witnesses:
        iterator,path,shape=odb.dbWirePathItr(),odb.dbWirePath(),odb.dbWirePathShape()
        iterator.begin(wire)
        while iterator.getNextPath(path):
            while iterator.getNextShape(shape):
                s=shape.shape
                if not s.isVia() and s.getTechLayer().getName()==layer:
                    rect=(s.xMin(),s.yMin(),s.xMax(),s.yMax())
                    if covers(rect,new_target):
                        witnesses.append(rect)
    assert witnesses,(name,target,new_target,patches)
    bindings.append(dict(net=name,index=n,layer=layer,old=raw,new=new_raw,old_box=target,new_box=new_target,covered_by=witnesses))
(out/"cap_bindings.json").write_text(json.dumps(bindings,indent=2)+"\n")
with (out/"cap_bindings.tcl").open("w") as handle:
    handle.write("set ::seam_trim {}\n")
    for row in bindings:
        old,new=[" ".join(map(str,row[key])) for key in ("old","new")]
        handle.write("lappend ::seam_trim [list {%s} %d {%s} {%s}]\n"%(row["net"],row["index"],old,new))
print("ETILE_REGENERATED_CAPS_BOUND",len(bindings))
