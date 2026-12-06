from pathlib import Path
from collections import Counter
import json
root=Path('.')
wanted={l.split('\t')[1] for l in (root/'target_receipt.tsv').read_text().splitlines()[1:]}
def selected(path):
    out={}; cur=None
    with path.open() as f:
        for line in f:
            v=line.strip()
            if v=='(':continue
            if v==')':cur=None;continue
            if ' ' not in v:
                cur=v if v in wanted else None
                if cur:out[cur]=[]
            elif cur:out[cur].append(tuple(v.split()))
    return {n:frozenset(b) for n,b in out.items()}
a=selected(root/'input/route.guide')
b=selected(root/'kit/run/results/asap7/dp_kv3_pv_v7/base/route.guide')
assert set(a)==wanted and set(b)==wanted
def totals(g):
    return dict(Counter(x[-1] for boxes in g.values() for x in boxes))
print('matched nets',len(a),'different guide geometry',sum(a[k]!=b[k] for k in a),'before',totals(a),'after',totals(b))
Path('matched.json').write_text(json.dumps({'matched':len(a),'changed':sum(a[k]!=b[k] for k in a),'before':totals(a),'after':totals(b)},indent=2)+'\n')
