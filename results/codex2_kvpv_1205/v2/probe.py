import collections
import json
import re
from pathlib import Path
import odb

out = Path('/work')
windows = {'NE': (950,1500,1050,1521), 'E': (1000,200,1050,250)}
netnames = {w:collections.Counter() for w in windows}
orientation = {w:collections.Counter() for w in windows}
excess = {w:0 for w in windows}
for line in (out/'congestion.rpt').open():
    if line.startswith('violation type:'):
        direction = line.split()[-2]
    elif 'srcs:' in line:
        nets = re.findall(r'\bnet:(\S+)', line)
    elif 'comment:' in line:
        cost = int(re.search(r'congestion:(\d+)',line)[1])
    elif 'bbox =' in line:
        x,y = map(float,re.search(r'bbox = \(([\d.]+), ([\d.]+)\)',line).groups())
        for w,(xl,yl,xh,yh) in windows.items():
            if xl<=x<xh and yl<=y<yh:
                netnames[w].update(nets)
                orientation[w][direction]+=cost
                excess[w]+=cost

db=odb.dbDatabase.create()
odb.read_db(db,str(out/'seed.odb'))
b=db.getChip().getBlock()
u=b.getDbUnitsPerMicron()
result={}
for w,(xl,yl,xh,yh) in windows.items():
    classes=collections.Counter()
    placement=collections.Counter()
    hist=collections.Counter()
    points=[]
    insidecells=set()
    miss=[]
    for name, weight in netnames[w].items():
        n=b.findNet(name)
        if not n:
            miss.append(name)
            continue
        pins=[]
        for t in n.getITerms():
            i=t.getInst()
            if i.getMaster().isBlock():
                continue
            box=i.getBBox()
            x=(box.xMin()+box.xMax())/(2*u)
            y=(box.yMin()+box.yMax())/(2*u)
            if xl<=x<xh and yl<=y<yh:
                insidecells.add(i.getName())
                classes[i.getMaster().getName().split('_ASAP7')[0]]+=1
                placement[str(i.getPlacementStatus())]+=1
                hist[(int(x//5)*5,int(y//5)*5)]+=1
            pins.append([i.getName(),t.getMTerm().getName(),round(x,3),round(y,3)])
        if len(n.getBTerms()) or weight>=15:
            points.append([name,weight,[t.getName() for t in n.getBTerms()],pins])
    result[w]={'window':windows[w],'excess':excess[w],'orientation':orientation[w],
               'nets':len(netnames[w]),'unmatched':len(miss),'cell_count':len(insidecells),
               'inside_term_classes':classes.most_common(20),'status':placement,
               'densest_5um_tiles':hist.most_common(10),'sampled_nets':len(points)}
    (out/(w+'-nets.json')).write_text(json.dumps(points))
    print(w,result[w],flush=True)
(out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
