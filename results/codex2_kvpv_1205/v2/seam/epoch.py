import odb,json
from pathlib import Path
d=Path('/out');db=odb.dbDatabase.create();odb.read_db(db,str(d/'legal.odb'));b=db.getChip().getBlock()
def xy(t):
    if hasattr(t,'getInst'):
        ok,x,y=t.getAvgXY()
        assert ok
    else:
        bb=t.getBPins()[0].getBoxes()[0];x=(bb.xMin()+bb.xMax())/2;y=(bb.yMin()+bb.yMax())/2
    return [x/1000,y/1000]
def drivers(net):
    seen=set();todo=[net];ds={}
    while todo:
        n=todo.pop()
        if n.getId() in seen:continue
        seen.add(n.getId())
        for t in n.getBTerms():
            if str(t.getIoType())=='INPUT':ds[t.getName()]=xy(t)
        for t in n.getITerms():
            if str(t.getIoType())!='OUTPUT':continue
            i=t.getInst();m=i.getMaster()
            if m.isBlock() or m.getName().startswith(('DFF','SDFF','DLL','DHL','TIE')):
                ds[i.getName()+'/'+t.getMTerm().getName()]=xy(t)
            else:todo.extend(p.getNet() for p in i.getITerms() if str(p.getIoType())=='INPUT' and str(p.getSigType())=='SIGNAL' and p.getNet())
    return ds
stats={}
for dr in 'EW':
    i=b.findInst(f'u_bound.u_ist_o_vport_{dr}_N_vo_0/eq$_DFF_PN0_');t=i.findITerm('D');p=xy(t);ds=drivers(t.getNet())
    stats[dr]=dict(target=p,drivers=[dict(name=n,xy=q,dist_um=abs(p[0]-q[0])+abs(p[1]-q[1])) for n,q in ds.items()])
print(stats,flush=True);(d/'epoch.json').write_text(json.dumps(stats,indent=2))
