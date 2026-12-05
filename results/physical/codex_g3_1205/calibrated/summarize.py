import collections, re, sys
from pathlib import Path

groups = collections.defaultdict(list)
for p in Path(sys.argv[1]).read_text().split('Startpoint:')[1:]:
    start = p.strip().splitlines()[0]
    end = re.search(r'Endpoint: ([^\n]+)',p)[1]
    m = re.search(r'(-?\d+\.\d+)\s+slack',p)
    if m is None: continue
    s = float(m[1])
    if s >= -42: continue
    def family(t):
        return re.sub(r'\[\d+\]|\d+', '#', t.split('$')[0])
    groups[(family(start), family(end))].append(s)
print('endpoints',sum(map(len, groups.values())))
for k,v in sorted(groups.items(), key=lambda x:min(x[1]))[:24]:
    print(len(v), min(v), *k)
