from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import math

edges = {}
for row in Path('front_edges.tsv').read_text().splitlines():
    name, net, driver, master, a, b, loads = row.split('\t')
    edges[name] = (net, driver, master, tuple(map(int, a.split())), tuple(map(int, b.split())), int(loads))
paths = {}
children = defaultdict(set)
leaves = defaultdict(set)
roots = set()
for row in Path('front_paths.tsv').read_text().splitlines():
    endpoint, *path = row.split('\t')
    assert path[-1] == endpoint and endpoint not in paths
    paths[endpoint] = path
    roots.add(path[0])
    for n in path:
        leaves[n].add(endpoint)
    for a, b in zip(path,path[1:]):
        children[a].add(b)

def length(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])

def cost(a,b):
    # Weight long wires more heavily when selecting a cut. Only STA measures slack.
    d=length(a,b)/1000
    return 12+d*.32+(d/110)**2*22

def legal_sites(a,b):
    for t in (0.03,.25,.5,.75,.97):
        x=round(a[0]+t*(b[0]-a[0]))
        y=round(a[1]+t*(b[1]-a[1]))
        if 73000<x<290000 and any(bottom-1000 < y < bottom+217000 for bottom in (17280,388800,656640,941760)):
            yield 69440,y
            yield 293440,y
        else:
            yield x,y

prefix={}
totals={}
for ep,path in paths.items():
    before=0.
    for n in path:
        assert abs(prefix.setdefault(n,before)-before)<1e-6
        before+=cost(edges[n][3],edges[n][4])
    totals[ep]=before

@lru_cache(None)
def safe(n):
    kids=children[n]
    if not kids:
        return n in paths
    # A cut can cover a shared buffer only when every physical load is in its subtree.
    nets={edges[k][0] for k in kids}
    return (len(nets)==1 and all(edges[k][5]==len(kids) and safe(k) for k in kids))

@lru_cache(None)
def best(n):
    if children[n]:
        sub=[best(k) for k in sorted(children[n])]
        best_cost=sum(s[0] for s in sub)
        solution=[item for s in sub for item in s[1]]
    else:
        best_cost=math.inf
        solution=[]
    if safe(n):
        a,b=edges[n][3:5]
        for site in legal_sites(a,b):
            before=prefix[n]+cost(a,site)
            tail=cost(site,b)-prefix[n]-cost(a,b)
            score=sum(max(before,totals[ep]+tail)**2 for ep in leaves[n])
            if score<best_cost:
                best_cost=score
                solution=[(n,site)]
    assert solution and math.isfinite(best_cost)
    return best_cost,solution

selected={n:site for root in sorted(roots) for n,site in best(root)[1]}
for ep,path in paths.items():
    assert sum(n in selected for n in path)==1, ep
with Path('front_cut.tsv').open('w') as f:
    for n,(x,y) in sorted(selected.items()):
        assert safe(n)
        f.write('\t'.join(map(str,(n,edges[n][0],x,y,sorted(leaves[n])[0],len(leaves[n]))))+'\n')
print('front endpoints',len(paths),'cut registers',len(selected),'max endpoints/register',max(len(leaves[n]) for n in selected))
