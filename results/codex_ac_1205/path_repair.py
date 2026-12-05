"""Recount changed per-net global edges against a complete native congestion grid."""
from collections import Counter
from pathlib import Path
import os
import json
import odb

root = Path('/work')
base, candidate = os.environ['DB'].split(',')
def paths(name):
    result = {}
    with (root / (name + '.segments')).open() as f:
        for header in f:
            net = header.strip()
            if not net:
                continue
            assert next(f).strip() == '(' and net not in result
            parts = []
            for line in f:
                if line.strip() == ')':
                    break
                parts.append(line)
            result[net] = ''.join(parts)
    return result

before = paths(base)
after = paths(candidate)
db = odb.dbDatabase.create()
odb.read_db(db, str(root / (base + '.odb')))
block = db.getChip().getBlock()
grid = block.getGCellGrid()
xs = list(grid.getGridX())
ys = list(grid.getGridY())
pitch = xs[1] - xs[0]
assert pitch == ys[1] - ys[0] == 570
layers = {i: db.getTech().findLayer('M' + str(i)) for i in range(2, 8)}

def edges(segments):
    used = set()
    for line in segments.splitlines():
        x, y, layer, u, v, other = line.split()
        if layer != other or layer == 'M1':
            continue
        level = int(layer[1:])
        ix, jx = [(int(q) - xs[0]) // pitch for q in (x,u)]
        iy, jy = [(int(q) - ys[0]) // pitch for q in (y,v)]
        assert ix == jx or iy == jy
        if ix == jx:
            used.update((level, ix, j) for j in range(min(iy,jy),max(iy,jy)))
        else:
            used.update((level, j, iy) for j in range(min(ix,jx),max(ix,jx)))
    return used

delta = Counter()
changed_routes = {}
changed = 0
ndr = []
for name in before.keys() | after.keys():
    orig = before.get(name, '')
    new = after.get(name, '')
    if orig == new:
        continue
    a, b = edges(orig), edges(new)
    if a == b:
        continue
    changed += 1
    changed_routes[name] = (a,b)
    net = block.findNet(name)
    if net and net.getNonDefaultRule():
        ndr.append(name)
    delta.update(b - a)
    delta.subtract(a - b)

old_excess = new_excess = 0
for (level,x,y),d in delta.items():
    layer = layers[level]
    residual = grid.getUsage(layer,x,y) - grid.getCapacity(layer,x,y)
    old_excess += max(0,residual)
    new_excess += max(0,residual+d)
bad = {e for e,d in delta.items() if grid.getUsage(layers[e[0]],*e[1:])+d > grid.getCapacity(layers[e[0]],*e[1:])}
import heapq
from functools import lru_cache
from collections import defaultdict

def nodes(line):
    x,y,l,u,v,k=line.split()
    return (int(l[1:]),(int(x)-xs[0])//pitch,(int(y)-ys[0])//pitch),(int(k[1:]),(int(u)-xs[0])//pitch,(int(v)-ys[0])//pitch)

def geometry(raw):
    graph=defaultdict(set)
    for line in raw.splitlines():
        p,q=nodes(line)
        graph[p]
        while p!=q:
            i=next(i for i in range(3) if p[i]!=q[i])
            step=list(p)
            step[i]+=1 if p[i]<q[i] else -1
            v=tuple(step)
            graph[p].add(v)
            graph[v].add(p)
            p=v
    return graph

@lru_cache(maxsize=None)
def free(e):
    l,x,y=e
    return grid.getCapacity(layers[l],x,y)-grid.getUsage(layers[l],x,y)

names = sorted((n for n,(a,b) in changed_routes.items() if b & bad),
               key=lambda n:(not n.startswith('clk'),-len(changed_routes[n][1]),n))
if not names: raise SystemExit('no overfull nets')
target_db=odb.dbDatabase.create()
odb.read_db(target_db,str(root/(candidate+'.odb')))
target_block=target_db.getChip().getBlock()
nets={n.getName():n for n in target_block.getNets()}
# Retain the baseline physical obstructions and every unmodified wire.
for n in names: delta.subtract(changed_routes[n][1])
new_paths={}
def planar_key(p,q):
    if p[0]!=q[0]:return None
    return p[0],min(p[1],q[1]),min(p[2],q[2])

def physical(p):
    l,x,y=p
    return f'{xs[x]+pitch//2} {ys[y]+pitch//2} M{l}'

def connect(src,tree,preferred,clock,radius,limit):
    lx=min(p[1] for p in tree);hx=max(p[1] for p in tree)
    ly=min(p[2] for p in tree);hy=max(p[2] for p in tree)
    xlo=max(0,min(lx,src[1])-radius);xhi=min(len(xs)-1,max(hx,src[1])+radius)
    ylo=max(0,min(ly,src[2])-radius);yhi=min(len(ys)-1,max(hy,src[2])+radius)
    def heuristic(p):
        return max(lx-p[1],0,p[1]-hx)+max(ly-p[2],0,p[2]-hy)
    dist={src:0}; parent={}; queue=[(heuristic(src),0,src)]; visits=0
    while queue:
        _,d,p=heapq.heappop(queue)
        if d!=dist[p]:continue
        if p in tree:
            result=[p]
            while p!=src:
                p=parent[p];result.append(p)
            return result
        visits+=1
        if visits>limit:break
        l,x,y=p
        neighbors=[]
        if l>1:neighbors.append((l-1,x,y))
        if l<7:neighbors.append((l+1,x,y))
        if l>=2:
            if l%2:neighbors.extend([(l,x,y-1),(l,x,y+1)])
            else:neighbors.extend([(l,x-1,y),(l,x+1,y)])
        for q in neighbors:
            if not(xlo<=q[1]<=xhi and ylo<=q[2]<=yhi):continue
            e=planar_key(p,q)
            if e:
                if (clock and l<4 and e not in preferred) or free(e)<=delta[e]:continue
                step=1.0 if e in preferred else 1.6
            else:
                if 1 in (p[0],q[0]) and q not in tree and p!=src:continue
                step=3.2
            cost=d+step
            if cost>=dist.get(q,1e16):continue
            dist[q]=cost;parent[q]=p;heapq.heappush(queue,(cost+1.3*heuristic(q),cost,q))
    return None

for n in names:
    obj=nets[n]
    if obj.getNonDefaultRule():raise SystemExit('NDR requires weighted routing: '+n)
    graph=geometry(after[n])
    terminals={p for p,ns in graph.items() if len(ns)<=1 or p[0]==1}
    # Retain all pin connections identified by the original native guide metadata,
    # including pins tapped at internal tree vertices.
    for g in obj.getGuides():
        if not g.isConnectedToTerm():continue
        rect=g.getBox(); l=g.getLayer().getRoutingLevel()
        for p in graph:
            if p[0]!=l:continue
            if rect.xMin()<=xs[p[1]]+pitch//2<=rect.xMax() and rect.yMin()<=ys[p[2]]+pitch//2<=rect.yMax():
                if len(graph[p])!=2 or any(q[0]!=l for q in graph[p]):terminals.add(p)
    pref=set(changed_routes[n][0])|changed_routes[n][1]
    for it in obj.getITerms():
        if not it.isOutputSignal():continue
        ins=it.getInst()
        if not ins.getName().startswith('ac_retfix_'):continue
        for pin in ('A','D'):
            ip=ins.findITerm(pin)
            if ip and ip.getNet():
                ref=ip.getNet().getName()
                if ref in before:pref.update(edges(before[ref]))
    tree={min(terminals)}; todo=terminals-tree; segments=set(); clock=obj.getSigType()=='CLOCK'
    while todo:
        src=min(todo,key=lambda q:min(abs(q[1]-p[1])+abs(q[2]-p[2])+abs(q[0]-p[0]) for p in tree))
        route=connect(src,tree,pref,clock,16,150000) or connect(src,tree,pref,clock,100,500000)
        if not route:raise SystemExit(f'could not route {n} from {src} after {len(segments)} steps')
        for p,q in zip(route,route[1:]):
            segments.add(tuple(sorted((p,q))))
        tree.update(route);todo.difference_update(tree)
    used={planar_key(p,q) for p,q in segments if p[0]==q[0]}
    delta.update(used)
    new_paths[n]=''.join(physical(p)+' '+physical(q)+'\n' for p,q in sorted(segments))
    print('PATCH',n,len(terminals),len(changed_routes[n][1]),len(used),flush=True)
res=sum(max(0,d-free(e)) for e,d in delta.items())
print('AC_REPAIRED',candidate,'overflow',res,'nets',len(names),flush=True)
with (root/(candidate+'-patch.segments')).open('w') as f:
    for n,s in new_paths.items():f.write(n+'\n(\n'+s+')\n')
