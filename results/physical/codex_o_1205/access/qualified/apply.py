import sys,os
from pathlib import Path
import odb
db=odb.dbDatabase.create()
odb.read_db(db,'/old.odb')
b=db.getChip().getBlock()
assert b.getDbUnitsPerMicron()==1000
m=db.findMaster('ot_s81_bfwing__t1')
ml=db.getTech().findLayer('M5')
def observed(master):
    return [(z.xMin(),z.yMin(),z.xMax(),z.yMax()) for z in master.getObstructions() if z.getTechLayer() and z.getTechLayer().getName()=='M5']
refs=[(i.getName(),i.getOrient(),i.getLocation()) for i in b.getInsts() if i.getMaster().getName()==m.getName()]
assert len(refs)==2
assert observed(m)==[(0,0,502200,211980)],observed(m)
obs,=[z for z in m.getObstructions() if z.getTechLayer() and z.getTechLayer().getName()=='M5']
import re
body=Path('/out/armC_corridors.lef').read_text().split('  OBS\n',1)[1]
layer=re.search(r'(?ms)^    LAYER M5 ;\n(.*?)(?=^    LAYER|\Z)',body)[1]
new=[tuple(round(float(x)*1000) for x in rect.split()) for rect in re.findall(r'RECT\s+([\d. -]+)\s*;',layer)]
assert len(new)>1
print('M5_CHANGE',len(new),'two existing armC instances',refs,'frozen',m.isFrozen(),flush=True)
def signature(inst):
    return (inst.getOrient(), inst.getLocation(), inst.getPlacementStatus(),
            {it.getMTerm().getName():it.getNet().getId() if it.getNet() else None for it in inst.getITerms()})

insts=[b.findInst(x[0]) for x in refs]
original={i.getName():signature(i) for i in insts}
original_access=[(i.getPinAccessIdx(),sum(len(list(it.getPrefAccessPoints())) for it in i.getITerms())) for i in insts]
print("ACCESS_BEFORE",original_access,flush=True)
assert all(n==0 for _,n in original_access), "this operation requires a pre-global-route checkpoint"
odb.read_lef(db,"/out/armC_corridors.lef")
masters=[x for lib in db.getLibs() for x in lib.getMasters() if x.getName()==m.getName()]
print("LOADED",[(x.getLib().getName(),len(observed(x))) for x in masters],flush=True)
alt,=[x for x in masters if sorted(observed(x))==sorted(new)]
for i in insts:
    lock=i.isDoNotTouch()
    if lock:i.setDoNotTouch(False)
    assert i.swapMaster(alt)
    if lock:i.setDoNotTouch(True)
    assert signature(i)==original[i.getName()]
assert not any(i.getMaster()==m for i in b.getInsts())
odb.dbMaster.destroy(m)
m=alt
assert sorted(observed(m))==sorted(new)
odb.write_db(db,'/out/parent_corrected.odb')
print('WROTE_CORRIDOR_ODB',len(new),flush=True)
