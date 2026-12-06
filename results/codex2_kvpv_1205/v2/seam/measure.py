"""Measure native Q/D coordinates for west/east data and epoch in a legalized ODB."""
import json, math, re
from pathlib import Path
import odb
out=Path('/out')
db=odb.dbDatabase.create()
odb.read_db(db,str(out/'legal.odb'))
b=db.getChip().getBlock()
rx=re.compile(r'u_bound\.(u_(?:bin_i_vport_[EW]_N_vo_d3_p|ist_o_vport_[EW]_N_vo_\d+|bout_o_vport_[EW]_N_vo))/(?:q\\?\[(\d+)\\?\]\$_DFF_P_|eq\$_DFF_PN0_)$')
flops={}
for inst in b.getInsts():
    mat=rx.fullmatch(inst.getName())
    if mat:
        bank,idx=mat.groups()
        flops[bank,int(idx) if idx else 671]=inst
def coord(t):
    ok,x,y=t.getAvgXY()
    assert ok,t.getInst().getName()
    return [x,y]
def pin(inst,dr):
    if dr=='D':return inst.findITerm('D')
    q=[t for t in inst.getITerms() if str(t.getIoType())=='OUTPUT' and t.getNet()]
    assert len(q)==1,inst.getName()
    return q[0]
def dist(a,z):
    return sum(abs(x-y) for x,y in zip(a,z))/1000
def reaches(q,z):
    todo=[q.getNet()];seen=set()
    while todo:
        n=todo.pop()
        if n.getId() in seen:continue
        seen.add(n.getId())
        if n.getId()==z.getNet().getId():return True
        for t in n.getITerms():
            if str(t.getIoType())!='INPUT':continue
            inst=t.getInst()
            if inst.getMaster().isBlock() or inst.getMaster().getName().startswith(('DFF','SDFF','DHL','DLL')):continue
            todo.extend(v.getNet() for v in inst.getITerms() if str(v.getIoType())=='OUTPUT' and v.getNet())
    return False
stats={};raw={}
for dr,n in [('E',1),('W',3)]:
    bus=f'o_vport_{dr}_N_vo'
    arcs=[[] for _ in range(n+2)];good=[0]*len(arcs)
    for bit in range(672):
        chain=[flops[f'u_bin_i_vport_{dr}_N_vo_d3_p',bit]]+[flops[f'u_ist_{bus}_{k}',bit] for k in range(n)]+[flops['u_bout_'+bus,bit]]
        end=b.findBTerm(f'{bus}[{bit}]')
        box=end.getBPins()[0].getBoxes()[0]
        bxy=[(box.xMin()+box.xMax())/2,(box.yMin()+box.yMax())/2]
        for j,inst in enumerate(chain):
            q=pin(inst,'Q')
            target=pin(chain[j+1],'D') if j+1<len(chain) else end
            targetxy=coord(target) if j+1<len(chain) else bxy
            arcs[j].append(dist(coord(q),targetxy))
            good[j]+=reaches(q,target)
    stats[dr]=[dict(bits=len(a),reachable=k,over405=sum(x>405 for x in a),maximum=max(a),p90=sorted(a)[math.ceil(.9*len(a))-1]) for a,k in zip(arcs,good)]
    raw[dr]=arcs
(out/'measured-hops.json').write_text(json.dumps(stats,indent=2))
(out/'per-bit-hops.json').write_text(json.dumps(raw))
print(stats,flush=True)
