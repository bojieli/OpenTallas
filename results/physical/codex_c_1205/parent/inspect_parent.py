import json, odb
from openroad import Tech, Design
t=Tech()
d=Design(t)
d.readDb("/in/5_1_grt.odb")
b=d.getBlock()
def box(bb):
    return [bb.xMin(),bb.yMin(),bb.xMax(),bb.yMax()]
names=[n for n in b.getNets() if "lk_head2_e4_g_front_3_u_front_q_data_in" in n.getName() and "115" in n.getName()]
assert len(names)==1, [n.getName() for n in names]
n=names[0]
def overlap(a,b):
    return a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]
worker=[178410,661200,182400,665190]
data={"units":b.getDbUnitsPerMicron(),"net":n.getName(),"terminals":[[it.getInst().getName(),it.getMTerm().getName(),box(it.getBBox())] for it in n.getITerms()],"guides":[[g.getLayer().getName(),box(g.getBox())] for g in n.getGuides()],"obstacles":[[i.getName(),i.getMaster().getName(),box(i.getBBox())] for i in b.getInsts() if i.getMaster().isBlock() and overlap(box(i.getBBox()),worker)],"worker":worker}
print(json.dumps(data), file=open("/out/inspection.json","w"))
