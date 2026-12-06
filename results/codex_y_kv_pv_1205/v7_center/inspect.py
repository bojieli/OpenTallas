"""Match central M2 markers to their source-net terminals in the exact pre-DRT database."""
from collections import Counter,defaultdict
from pathlib import Path
import json, math, re
import odb

r=Path('/seed/run/results/asap7/dp_kv3_pv_v7/base')
reports=Path('/seed/run/reports/asap7/dp_kv3_pv_v7/base')
db=odb.dbDatabase.create()
odb.read_db(db,str(r/'5_1_grt.odb'))
block=db.getChip().getBlock()
units=block.getDbUnitsPerMicron()
rect=re.compile(r'bbox = \(([-\d.]+), ([-\d.]+)\) - \(([-\d.]+), ([-\d.]+)\) on Layer M2\b')
cores=[]
for i in block.getInsts():
    if i.getMaster().isBlock():
        b=i.getBBox()
        cores.append((i.getName(),b.xMin()/units,b.yMin()/units,b.xMax()/units,b.yMax()/units))
heat=Counter()
points={}
def terminals(name):
    if name in points:return points[name]
    n=block.findNet(name)
    signals=[]
    if n:
        for t in n.getITerms():
            ok,x,y=t.getAvgXY()
            if ok:signals.append((x/units,y/units,t.getInst().getName(),t.getInst().getMaster().getName()))
        for t in n.getBTerms():
            b=t.getBBox()
            signals.append(((b.xMin()+b.xMax())/2/units,(b.yMin()+b.yMax())/2/units,t.getName(),'TOP_PORT'))
    points[name]=signals
    return signals
counts=Counter(); rules=Counter(); inside=Counter(); nearby=Counter(); distbins=Counter(); affected=Counter(); sourcehits=Counter()
by_rule=defaultdict(Counter)
for section in (reports/'5_route_drc.rpt-5.rpt').read_text().split('violation type:')[1:]:
    m=rect.search(section)
    if not m:continue
    x1,y1,x2,y2=map(float,m.groups());x=(x1+x2)/2;y=(y1+y2)/2
    if 620<=x<930 and 720<=y<830:heat[int(x//5),int(y//5)]+=1
    if not (650<=x<900 and 750<=y<800):continue
    rule=section.splitlines()[0].strip();rules[rule]+=1
    names=set(re.findall(r'net:(\S+)',section.splitlines()[1]))
    best=(float('inf'),'','','')
    for name in names:
        pins=terminals(name)
        if not pins:counts['unresolved net mentions']+=1;continue
        a=min(((abs(px-x)+abs(py-y),inst,master,name) for px,py,inst,master in pins))
        best=min(best,a);sourcehits[name]+=1
    d,inst,master,name=best
    bucket=next((f'<= {lim} um' for lim in (1,2,5,10,25,50) if d<=lim),'over 50 um' if math.isfinite(d) else 'unresolved')
    distbins[bucket]+=1;by_rule[rule][bucket]+=1
    if d<=5:nearby[master]+=1;affected[inst]+=1
    ix=next((n for n,l,b,r,t in cores if l<=x<=r and b<=y<=t),'outside')
    inside[ix]+=1
out=dict(scope='Archived iteration-5 report capped per rule. Minimum Manhattan distance to the source nets’ terminal centers in the same 5_1_grt.odb.',region_um=[650,750,900,800],markers=sum(rules.values()),rules=dict(rules),distances=dict(distbins),by_rule=by_rule,inside_macros=dict(inside),nearby_masters=nearby.most_common(16),distinct_instances_within_5um=len(affected),top_instances=affected.most_common(12),net_mentions=counts,unique_source_nets=len(points),unmatched_source_nets=sum(not p for p in points.values()))
out['distances_are_disjoint_bins']=True
out['cumulative_markers_within_um']={str(n):sum(distbins[f'<= {v} um'] for v in (1,2,5,10,25,50) if v<=n) for n in (1,2,5,10,25,50)}
Path('/out/central_m2.json').write_text(json.dumps(out,indent=2)+'\n')
print('CODEX_Y_CENTER_M2',json.dumps(out)[:2600],flush=True)

with Path('/out/instances.tsv').open('w') as f:
    print('inst','status','master','x','y','w','h','weight',sep='\t',file=f)
    for name,weight in affected.most_common():
        i=block.findInst(name)
        if not i:continue
        b=i.getBBox();m=i.getMaster()
        print(name,i.getPlacementStatus(),m.getName(),b.xMin(),b.yMin(),b.getDX(),b.getDY(),weight,sep='\t',file=f)
Path('/out/heat.json').write_text(json.dumps([[x,y,n] for (x,y),n in sorted(heat.items())])+'\n')
