"""Place movable data repeaters into available row bins using measured directional congestion."""
import json
import math
import re
import statistics
from collections import defaultdict
from pathlib import Path

root=Path('/work')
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
offsets=[(dx,dy) for dx in (-64,-40,-24,-12,0,12,24,40,64) for dy in (-40,-24,-12,0,12,24,40) if 0<abs(dx)+abs(dy)<=80]
moves=[]; wins=[]
for name,c in sorted(cells.items(),key=lambda it:(-it[1]['weight'],it[0])):
    old=evaluate([costs(n) for n in c['n']]);best=None
    ox=c['x']+c['w']/2; oy=c['y']+c['h']/2; bx=int(ox//10);by=int(oy//10)
    before_density=occupied.get((bx,by),0.)/max(1.,rows.get((bx,by),0.))
    if before_density<.45 and old[1]<3.:continue
    for dx,dy in offsets:
        x=ox+dx;y=oy+dy;col=int(x//10);row=int(y//10);area=rows.get((col,row),0.)
        if area<20. or (occupied.get((col,row),0.)+c['w']*c['h'])/area>.55:continue
        if any(l-1.0<=x<=r+1.0 and b-1.0<=y<=t+1.0 for l,b,r,t in boxes):continue
        arc_costs=[costs(n,name,(dx,dy)) for n in c['n']]
        if any(v[2]>baseline[n][2]+8.0 for n,v in zip(c['n'],arc_costs)):continue
        new=evaluate(arc_costs)
        if new[0]>old[0]+1.0 or new[2]>old[2]+8.0:continue
        gain=old[1]-new[1]; advantage=(old[0]-new[0])+2*gain
        if gain<1.5 or advantage<=4.:continue
        if best is None or advantage>best[0]:best=(advantage,dx,dy,col,row,new,gain)
    if best is None:continue
    adv,dx,dy,col,row,new,gain=best
    deltas[name]=(dx,dy);a=c['w']*c['h'];occupied[col,row]=occupied.get((col,row),0.)+a;occupied[bx,by]=occupied.get((bx,by),0.)-a
    moves.append([name,c['x'],c['y'],round(c['x']+dx,3),round(c['y']+dy,3),c['ori']])
    wins.append([old[0]-new[0],gain])
actual={n:costs(n) for n in nets};after=[sum(q[i] for q in actual.values()) for i in range(2)]
receipt=dict(input='exact FF CTS, congestion-5.rpt (2D iteration 4)',eligible=len(cells),moves=len(moves),nets=len(nets),unchanged_connection_count=True,
    model='sum driver-to-sink Manhattan distances and cheaper-L directional congestion integrals (geometric proxy)',
    before_star_um=total_before[0],after_star_um=after[0],before_congestion_integral=total_before[1],after_congestion_integral=after[1],
    longest_per_net_increase_um=max(actual[n][2]-baseline[n][2] for n in nets),peak_move_manhattan_um=max(abs(r[3]-r[1])+abs(r[4]-r[2]) for r in moves))
(root/'guarded_moves.json').write_text(json.dumps(moves,separators=(',',':')))
(root/'guarded_proposal.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(receipt,flush=True)
