"""Trace each received east ASTK bit through its input buffer and physical capture FF."""
import json
import os
from pathlib import Path
import odb
out=Path("/work")
db=odb.dbDatabase.create()
odb.read_db(db,str(out/os.environ.get("EAST_DB","source.odb")))
blk=db.getChip().getBlock()
prefix="i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_p_2["
def box(obj):
    r=obj.getBBox()
    return [r.xMin(),r.yMin(),r.xMax(),r.yMax()]
def cell(i):
    return [i.getName(),i.getMaster().getName(),box(i),str(i.getPlacementStatus())]
def terminals(net,io):
    return [a for a in net.getITerms() if str(a.getIoType())==io and str(a.getSigType())=="SIGNAL"]
def outputs(inst):
    return [a.getNet() for a in inst.getITerms() if str(a.getIoType())=="OUTPUT" and str(a.getSigType())=="SIGNAL" and a.getNet()]
rows=[]
for port in blk.getBTerms():
    if not port.getName().startswith(prefix):continue
    captures=[]
    pending=[(port.getNet(),[])]
    while pending:
        net,chain=pending.pop()
        assert len(chain)<10
        for t in terminals(net,"INPUT"):
            inst=t.getInst()
            name=inst.getMaster().getName()
            if name.startswith(("BUF","INV","HB")):
                pending.extend((n,chain+[cell(inst)]) for n in outputs(inst))
                continue
            downstream=[cell(x.getInst()) for n in outputs(inst) for x in terminals(n,"INPUT")]
            captures.append({"cells":chain+[cell(inst)],"loads":downstream})
    rows.append({"bit":int(port.getName().split("[")[-1][:-1]),"pin":box(port),"captures":captures})
assert len(rows)==1025 and all(len(r["captures"])==1 for r in rows)
rows.sort(key=lambda r:r["bit"])
(out/os.environ.get("EAST_OUT","east_paths.json")).write_text(json.dumps(rows,separators=(",",":")))
print("traced",len(rows),"capture paths; immediate Q loads",sum(len(r["captures"][0]["loads"]) for r in rows),flush=True)
