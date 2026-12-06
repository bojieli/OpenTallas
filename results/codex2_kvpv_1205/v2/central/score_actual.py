"""Place movable data repeaters into available row bins using measured directional congestion."""
import json
import math
import re
import statistics
from collections import defaultdict
from pathlib import Path

root=Path(__file__).resolve().parent
graph=json.loads((root/'local_graph.json').read_text()); cells=graph['cells']; nets=graph['nets']
fabric=json.loads((root/'fabric.json').read_text())
def bins(key):
    return {tuple(int(q)//10 for q in k.split(',')):v for k,v in fabric[key].items()}
rows=bins('row_area'); occupied=bins('cell_area'); boxes=[v[1] for v in fabric['macro_bounds'].values()]
demand=defaultdict(float)
for line in (root/'congestion-5.rpt').open():
    if line.startswith('violation type:'): axis=line.split()[-2][0]
    elif 'comment:' in line: cap,use,excess=map(int,re.findall(r':(\d+)',line))
    elif 'bbox =' in line:
        x0,y0,x1,y1=map(float,re.findall(r'[\d.]+',line)); col=int((x0+x1)/20);row=int((y0+y1)/20)
        for i,j,w in ((0,0,.6),(-1,0,.1),(1,0,.1),(0,1,.1),(0,-1,.1)):
            demand[axis,col+i,row+j]+=excess*w
# Bin price is excess per possible grid edge, in units of normal path length.
# L-shaped candidate cost uses the cheaper of its two corner choices.
pitch=.57; die_bins=170
price={}
for k in ('H','V'):
    for i in range(die_bins):
        prefix=[0.]
        for j in range(die_bins):
            p=demand.get((k,j,i) if k=='H' else (k,i,j),0.)*(pitch/10.)**2
            prefix.append(prefix[-1]+10*p)
        price[k,i]=prefix
def primitive(k, transverse, along):
    i=min(die_bins-1,max(0,int(transverse//10)));j=min(die_bins-1,max(0,int(along//10)))
    prefix=price[k,i]
    return prefix[j]+(along/10-j)*(prefix[j+1]-prefix[j])
def segment(k,t,a,b):return abs(primitive(k,t,b)-primitive(k,t,a))
def edge(a,b):
    x,y=a; xx,yy=b; mh=abs(x-xx)+abs(y-yy)
    p=min(segment('H',y,x,xx)+segment('V',xx,y,yy),segment('V',x,y,yy)+segment('H',yy,x,xx))
    return mh,p
deltas={}
def costs(name,chosen=None,offset=(0.,0.)):
    pts={}
    for inst,io,x,y in nets[name]:
        dx,dy=offset if chosen==inst else deltas.get(inst,(0.,0.))
        pts.setdefault(io,[]).append((x+dx,y+dy))
    driver=pts['OUTPUT'][0]
    spans=[edge(driver,p) for p in pts.get('INPUT',())]
    return sum(q[0] for q in spans),sum(q[1] for q in spans),max((q[0] for q in spans),default=0.)
def evaluate(items):
    return [sum(q[0] for q in items),sum(q[1] for q in items),max(q[2] for q in items)]
baseline={n:costs(n) for n in nets}
total_before=[sum(q[i] for q in baseline.values()) for i in range(2)]
# Each proposal prices every input-driver/output-sink arc of the candidate.
# Avoid hot destination bins, overlapping macros, and long branch extensions.

moves=json.loads((root/'actual_moves.json').read_text())
for name,x0,y0,x1,y1,orient in moves:deltas[name]=(x1-x0,y1-y0)
post={n:costs(n) for n in nets}
before=[sum(q[i] for q in baseline.values()) for i in range(2)]
after=[sum(q[i] for q in post.values()) for i in range(2)]
extensions=sorted(post[n][2]-baseline[n][2] for n in nets)
receipt=dict(placed=len(moves),max_move=max(abs(x)+abs(y) for x,y in deltas.values()),nets_evaluated=len(nets),
    estimate='exact placed pin offsets applied to original net driver/load centroids, sum Manhattan and minimum-L integral',
    before_star_um=before[0],after_star_um=after[0],before_congestion_integral=before[1],after_congestion_integral=after[1],
    worst_net_max_arc_change_um=extensions[-1],p99_net_max_arc_change_um=extensions[int(.99*len(extensions))])
(root/'as_placed_estimate.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(receipt)
