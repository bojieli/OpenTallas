"""Fold head data guides that run inside the macro back onto its pin-side apron.

Only two-terminal south-face connections to standard cells below that face qualify.
Paths keep their metal layers, via layers, terminal flags, and global-grid adjacency.
"""
import json
from pathlib import Path
import odb
from openroad import Tech, Design

def coords(rect):
    return [rect.xMin(), rect.yMin(), rect.xMax(), rect.yMax()]

def fold(a, b, axis):
    if a < axis < b:
        return min(a, 2*axis-b), axis
    if a >= axis:
        return 2*axis-b, 2*axis-a
    return a,b

tech = Tech()
design = Design(tech)
design.readDb("/in/5_1_grt.odb")
block = design.getBlock()
pitch = 570
critical = r"u_bound.lk_head2_e4_g_front_3_u_front_q_data_in\[115\]"
counts = {}
records = []
macros = [i for i in block.getInsts() if i.getMaster().isBlock()]
macro_boxes = {i.getId(): coords(i.getBBox()) for i in macros}
for inst in macros:
    if not inst.getMaster().getName().startswith("kv3_head_eighth_"):
        continue
    mx0, my0, mx1, my1 = macro_boxes[inst.getId()]
    axis = ((my0 + pitch - 1) // pitch + 1) * pitch
    for pin in inst.getITerms():
        if "data_in" not in pin.getMTerm().getName():
            continue
        pb = coords(pin.getBBox())
        if abs(pb[1]-my0)>pitch or pb[3]>axis:
            continue
        net = pin.getNet()
        if not net or net.getBTerms():
            continue
        terms=list(net.getITerms())
        if len(terms)!=2:
            continue
        peer=next((t for t in terms if t.getId()!=pin.getId()),None)
        if peer is None or peer.getInst().getMaster().isBlock():
            continue
        q=coords(peer.getBBox())
        if q[3]>=my0 or not mx0 < q[0] < mx1:
            continue
        guides=list(net.getGuides())
        before=[coords(g.getBox()) for g in guides]
        if not before or not any(b[1]>=axis+pitch and b[2]-b[0]>pitch for b in before):
            continue
        after=[]
        for x0,y0,x1,y1 in before:
            lo,hi=fold(y0,y1,axis)
            after.append([x0,lo,x1,hi])
        moved=[(j,a) for j,a in enumerate(after) if before[j]!=a]
        if any(a[1]<0 or any(other!=inst.getId() and u<a[2] and a[0]<w and v<a[3] and a[1]<z
                               for other,(u,v,w,z) in macro_boxes.items()) for _,a in moved):
            continue
        for j,a in moved:
            old=guides[j]
            g=odb.dbGuide_create(net,old.getLayer(),old.getViaLayer(),odb.Rect(*a),old.isCongested())
            g.setIsConnectedToTerm(old.isConnectedToTerm())
            g.setIsJumper(old.isJumper())
            odb.dbGuide_destroy(old)
        counts[inst.getName()]=counts.get(inst.getName(),0)+1
        records.append({"net":net.getName(),"changed":len(moved),"shift_max_dbu":max(before[j][3]-a[3] for j,a in moved)})
        if net.getName()==critical:
            witness=dict(pin=pb,peer=q,axis=axis,before=before,after=after)
assert any(r["net"]==critical for r in records), "original DRT-0255 net was not repaired"
out=Path("/out")
(out/"repairs.json").write_text(json.dumps(dict(per_instance=counts,total=len(records),guides=sum(r["changed"] for r in records),witness=witness,nets=records),indent=1)+"\n")
design.writeDb("/out/run/results/asap7/dp_kv3_hgi/base/5_1_grt.odb")
