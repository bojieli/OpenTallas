"""Extract data-only fan-in/fan-out and legal-row geometry for congestion-guided v2 movement."""
from pathlib import Path
import json
import re
from collections import Counter
import odb
out=Path('/work'); d=odb.dbDatabase.create(); odb.read_db(d,str(out/'seed.odb'))
b=d.getChip().getBlock();u=b.getDbUnitsPerMicron()
counts=Counter()
for name,weight,ts in json.loads((out/'central_nets.json').read_text()):
    for i,m,mt,io,status,x,y in ts:
        if 320<=x<=555 and 610<=y<=770 and status=='PLACED' and re.match(r'^(?:BUF|INV|HB)',m):
            counts[i]+=weight
cells={}; nets={}
def pins(n):
    na=n.getName()
    if na in nets:return bool(nets[na])
    if n.isSpecial() or n.getNonDefaultRule() or str(n.getSigType()) not in ('SIGNAL',) or n.isDoNotTouch():
        nets[na]=None;return False
    terms=list(n.getITerms());bt=list(n.getBTerms())
    if len(terms)+len(bt)>16 or len(terms)+len(bt)<2 or bt:
        nets[na]=None;return False
    pts=[];drivers=0
    for t in terms:
        inst=t.getInst(); z=t.getAvgXY()
        if not z[0]:nets[na]=None;return False
        p=t.getMTerm()
        if str(p.getSigType()) in ('CLOCK','POWER','GROUND'):nets[na]=None;return False
        io=str(p.getIoType());drivers+=io=='OUTPUT'
        pts.append((inst.getName(),io,round(z[-2]/u,3),round(z[-1]/u,3)))
    if drivers!=1:nets[na]=None;return False
    nets[na]=pts
    return True
for name,weight in counts.items():
    i=b.findInst(name);m=i.getMaster()
    if i.isDoNotTouch() or m.isBlock() or str(i.getPlacementStatus())!='PLACED':continue
    if re.search(r'clk|reset|rst|cland_writer_start|spine|tap_|clock',name,re.I):continue
    nn=[it.getNet() for it in i.getITerms() if str(it.getMTerm().getSigType()) not in ('POWER','GROUND')]
    if len(nn)!=2 or any(n is None or not pins(n) for n in nn):continue
    box=i.getBBox()
    cells[name]=dict(x=round(box.xMin()/u,3),y=round(box.yMin()/u,3),ori=str(i.getOrient()),w=m.getWidth()/u,h=m.getHeight()/u,n=[n.getName() for n in nn],weight=weight)
nn={na for c in cells.values() for na in c['n']}
data=dict(cells=cells,nets={n:nets[n] for n in nn},dbu=u)
(out/'local_graph.json').write_text(json.dumps(data,separators=(',',':')))
print('CENTRAL_GRAPH',len(cells),len(nn),sum(len(nets[n]) for n in nn),flush=True)
