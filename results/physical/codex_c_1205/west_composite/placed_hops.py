"""Read actual Q/D pin centers from a legalized combined-strip ODB."""
import hashlib
import json
import os
from pathlib import Path
from collections import Counter, defaultdict
from openroad import Design, Tech
tech=Tech()
design=Design(tech)
path=Path(os.environ["ODB"])
design.readDb(str(path))
block=design.getBlock()
u=block.getDbUnitsPerMicron()
inst={i.getName().replace("\\",""):i for i in block.getInsts()}
legs=defaultdict(list)
states=Counter()
def xy(t):
    b=t.getBBox()
    assert b.xMax()>b.xMin() and b.yMax()>b.yMin()
    return ((b.xMin()+b.xMax())/(2*u),(b.yMin()+b.yMax())/(2*u))
def pad(s,i,w):
    return f"{s}/q[{i}]$_DFF_P_" if i<w else f"{s}/eq$_DFF_PN0_"
def measure(group, i, source, cells, output):
    pos=xy(source)
    for j,n in enumerate(cells):
        cell=inst[n]
        states[cell.getPlacementStatus()]+=1
        end=xy(cell.findITerm("D"))
        legs[group+"_"+str(j)].append(round(sum(abs(a-b) for a,b in zip(pos,end)),4))
        outputs=[t for t in cell.getITerms() if t.getMTerm().getIoType()=="OUTPUT"]
        assert len(outputs)==1, (n,[t.getMTerm().getName() for t in outputs])
        pos=xy(outputs[0])
    end=xy(block.findBTerm(output))
    legs[group+"_"+str(len(cells))].append(round(sum(abs(a-b) for a,b in zip(pos,end)),4))
for i in range(1057):
    measure("ft6",i,inst["u_cland_ft6_i"].findITerm(f"q[{i}]"),
            [pad(s,i,1056) for s in ("u_ft_ft6_o_0","u_ft6_rank_1","u_ft6_rank_2","u_ft6_rank_3")],f"b_ft6_o[{i}]")
for i in range(1593):
    if i<16: bus,idx="e",i+16
    elif i<1559: bus,idx="t",i-16
    elif i<1575: bus,idx="e",i-1559
    elif i<1591: bus,idx="t",i-1575+1543
    elif i==1591: bus,idx="e",32
    else: bus,idx="t",1559
    if bus=="t":
        src=inst["u_cl"].findITerm(f"q[{idx}]")
        cells=[pad("u_bin",idx,1559),f"u_lpad.q[{idx}]$_DFF_P_"]
    else:
        src=block.findBTerm(f"i_ectl_eN_i[{idx}]")
        cells=[pad("u_e.u_bin",idx,32)]
    cells.append(f"u_cross.q[{i}]$_DFF_P_")
    out=f"a_bt_o[{i}]" if i<1559 else (f"a_be_o[{i-1559}]" if i<1591 else ("e_epoch" if i==1591 else "t_epoch"))
    measure(bus,idx,src,cells,out)
def summary(v):
    v=sorted(v)
    return dict(n=len(v),maximum_um=v[-1],p95_um=v[int(.95*(len(v)-1))],above_405_um=sum(a>405 for a in v))
flat=[v for group in legs.values() for v in group]
assert len(flat)==11624 and sum(states.values())==8974
output=dict(odb=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),states=states,
            note="Q/D pin-box center Manhattan gaps. eN first hop uses external pad proxy. Wire RC excluded.",
            hops={k:summary(v) for k,v in legs.items()},all=summary(flat))
Path(os.environ["OUT"]).write_text(json.dumps(output,indent=2)+"\n")
print(output["all"])
