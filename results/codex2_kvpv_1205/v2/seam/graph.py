"""Find actual face flop and all next capture D pins through the routed connectivity."""
import json
from pathlib import Path
import odb

def xy(t):
    ok,x,y=t.getAvgXY()
    if ok:return [x/1000,y/1000]
    box=t.getInst().getBBox()
    return [(box.xMin()+box.xMax())/2000,(box.yMin()+box.yMax())/2000]

def seq(t):
    i=t.getInst(); m=i.getMaster()
    return m.isBlock() or m.getName().startswith(("DFF","DLL","DHL","SDFF"))

def next_pins(net):
    todo=[net];seen=set(); endpoints={}
    while todo:
        n=todo.pop()
        if n.getId() in seen:continue
        seen.add(n.getId())
        for term in n.getITerms():
            if str(term.getIoType()) not in {"INPUT","INOUT"}:continue
            if str(term.getSigType()) in {"POWER","GROUND","CLOCK"}:continue
            i=term.getInst()
            if seq(term):
                name=i.getName()+"/"+term.getMTerm().getName()
                endpoints[name]=[xy(term),i.getMaster().getName()]
            else:
                for o in i.getITerms():
                    if str(o.getIoType())=="OUTPUT" and o.getNet():
                        todo.append(o.getNet())
        for t in n.getBTerms():
            if str(t.getIoType())=="OUTPUT":
                box=t.getBPins()[0].getBoxes()[0]
                endpoints[t.getName()]=[[(box.xMin()+box.xMax())/2000,(box.yMin()+box.yMax())/2000],"BTERM"]
    return endpoints

db=odb.dbDatabase.create();odb.read_db(db,"/seed/4_cts.odb")
b=db.getChip().getBlock();rows={}
for dr in ["E","W"]:
    for bit in range(672):
        name=f"i_vport_{dr}_N_vo_d2[{bit}]";t=b.findBTerm(name)
        assert t and t.getNet(),name
        first=next_pins(t.getNet()); paths={}
        for pin,(p,m) in first.items():
            i=b.findInst(pin.rsplit("/",1)[0])
            if not i or i.getMaster().isBlock(): continue
            result={}
            for ot in i.getITerms():
                if str(ot.getIoType())=="OUTPUT" and ot.getNet():
                    result.update(next_pins(ot.getNet()))
            paths[pin]=[p,result]
        rows[name]=[first,paths]
    print(dr,len(rows),flush=True)
Path("/out/graph.json").write_text(json.dumps(rows,separators=(",",":")))
