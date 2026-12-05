from pathlib import Path
from math import ceil,floor
from collections import Counter
p=Path('../postcts_budget')
def worst(c):
    values={}
    for row in (p/f'paths_{c}.tsv').read_text().splitlines():
        src,dst,slack=row.split('\t')
        values[dst]=min(values.get(dst,float('inf')),float(slack))
    return values
tt=worst('TT')
ff=worst('FF')
counts=Counter()
rows=[]
for dst,hold in sorted(ff.items(),key=lambda t:t[1]):
    if dst not in tt or (dst.count('/') and not (dst.endswith('/D') or '.u_kvpc' in dst or '.u_rows/' in dst)):
        counts['interface or non-D or missing setup']+=1
        continue
    setup=tt[dst]
    requested=ceil((4-hold)/12)
    allowed=max(0,floor((setup+42)/28))
    chosen=min(requested,allowed)
    counts['eligible' if chosen else 'setup limited']+=1
    if chosen:
        rows.append(f'{dst}\t{hold}\t{setup}\t{chosen}')
        counts['cells']+=chosen
        if chosen<requested: counts['partially padded']+=1
Path('pads.tsv').write_text('\n'.join(rows)+'\n')
print('FF violations',len(ff),'TT matched',len(tt),dict(counts),flush=True)
assert rows
