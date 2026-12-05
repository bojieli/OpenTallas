from pathlib import Path
import json
from collections import Counter
def shapes(path):
    lines=path.read_text().splitlines()
    assert lines[0]=='DBU 1000'
    return Counter(tuple(x.split('\t')) for x in lines if '\t' in x)
children=sorted(Path('kit').glob('qfd*'))
for p in [*Path('kit').glob('slw*'),*Path('siblings').glob('slw*')]:
    if not (p/'geometry.tsv').exists(): continue
    out=[]
    for child in children:
        if not (child/'geometry.tsv').exists():continue
        actual=shapes(child/'geometry.tsv')
        master=Counter({k:v for k,v in shapes(p/'geometry.tsv').items() if k[0]==child.name})
        missing=list((master-actual).elements())
        extra=list((actual-master).elements())
        out.append(dict(master=child.name,pins=len({x[1] for x in master}),
                        rectangles=master.total(), missing=len(missing),extra=len(extra),
                        missing_examples=missing[:4],extra_examples=extra[:4]))
    print(p.name,[(v['pins'],v['missing'],v['extra']) for v in out])
    (p/'geometry.json').write_text(json.dumps(out,indent=2)+'\n')
