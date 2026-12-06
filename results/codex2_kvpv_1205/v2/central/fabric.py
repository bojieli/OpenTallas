from pathlib import Path
from collections import Counter,defaultdict
import json
import re
import odb
out=Path('/work')
db=odb.dbDatabase.create(); odb.read_db(db,str(out/'seed.odb'))
block=db.getChip().getBlock(); u=block.getDbUnitsPerMicron()
def rect(b):return tuple(round(f/u,3) for f in (b.xMin(),b.yMin(),b.xMax(),b.yMax()))
def hit(a,b):return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
focus=(280.,560.,710.,810.)
ram=(429.04,666.636,523.864,707.700)
macros={}; occ=Counter(); firm=Counter(); rows=Counter(); pg=Counter(); pg_inter=Counter(); obs=Counter()
for i in block.getInsts():
    m=i.getMaster(); bb=rect(i.getBBox())
    if m.isBlock():
        macros[i.getName()]=[m.getName(),bb,str(i.getOrient())]
    elif hit(bb,focus):
        ix=int((bb[0]+bb[2])/20)*10;iy=int((bb[1]+bb[3])/20)*10
        occ[f'{ix},{iy}']+=(bb[2]-bb[0])*(bb[3]-bb[1])
        if str(i.getPlacementStatus())!='PLACED':firm[f'{ix},{iy}']+=(bb[2]-bb[0])*(bb[3]-bb[1])
for r in block.getRows():
    b=rect(r.getBBox())
    if not hit(b,focus):continue
    for ix in range(max(280,int(b[0]//10)*10),min(710,int(b[2]//10)*10+10),10):
        iy=int(b[1]//10)*10
        area=hit(b,(ix,iy,ix+10,iy+10))
        rows[f'{ix},{iy}']+=area
for n in block.getNets():
    if not n.isSpecial() or str(n.getSigType()) not in ('POWER','GROUND'):continue
    for sw in n.getSWires():
        for w in sw.getWires():
            bb=rect(w)
            if not hit(bb,focus):continue
            if w.isVia():
                pg['via']+=1
                if hit(bb,ram): pg_inter['via']+=1
            else:
                ly=w.getTechLayer().getName(); pg[ly]+=1
                if hit(bb,ram): pg_inter[ly]+=1
for oo in block.getObstructions():
    bb=oo.getBBox()
    if hit(rect(bb),focus):obs[bb.getTechLayer().getName()]+=1
markers={}
for line in (out/'congestion-5.rpt').open():
    if line.startswith('violation type:'): orient=line.split()[-2][0]
    elif 'bbox =' in line:
        x,y=map(float,re.findall(r'\d+\.\d+',line)[:2])
        if 350<=x<500 and 650<=y<700:markers[(orient, round(x/.57), round(y/.57))]=1
lcounts=Counter(); nets_by_layer=defaultdict(set)
xls,xhs=round(350/.57)-1, round(500/.57)+1
yls,yhs=round(650/.57)-1, round(700/.57)+1
for line in (out/'original_signal.seg').open():
    q=line.split()
    if len(q)==1 and q[0] not in ('(',')'):
        net=q[0]; continue
    if len(q)!=6:continue
    x0,y0,l0,x1,y1,l1=q
    if l0!=l1:continue
    x0,y0,x1,y1=(int(v)//570 for v in (x0,y0,x1,y1))
    if y0==y1 and yls<=y0<=yhs:
        lo,hi=sorted((x0,x1)); z=sum(markers.get(('H',i,y0),0) for i in range(max(xls,lo),min(xhs+1,hi)))
    elif x0==x1 and xls<=x0<=xhs:
        lo,hi=sorted((y0,y1)); z=sum(markers.get(('V',x0,j),0) for j in range(max(yls,lo),min(yhs+1,hi)))
    else:continue
    if z: lcounts[l0]+=z; nets_by_layer[l0].add(net)
summary=dict(window=focus,ram=ram,macro_bounds=macros,PG_special_shapes=pg,PG_shapes_at_ram0=pg_inter,block_obs=obs,exact_iter4_edges=len(markers),stock_signal_edge_crossings=lcounts,stock_nets_by_layer={k:len(v) for k,v in nets_by_layer.items()},row_area=rows,cell_area=occ,immovable_area=firm)
(out/'fabric.json').write_text(json.dumps(summary)+'\n')
print('CENTRAL_FABRIC', {k:summary[k] for k in ('PG_special_shapes','PG_shapes_at_ram0','block_obs','exact_iter4_edges','stock_signal_edge_crossings','stock_nets_by_layer')},flush=True)
