"""Quantify the distance that a legalizer must move cells out of fixed macro interiors."""
import collections
import json
import sys

def cells(path):
    with open(path) as records:
        for line in records:
            name, status, kind, *coords = line.rstrip().split('\t')
            yield name, status, kind, tuple(map(int, coords))

data_file = sys.argv[1]
macros = [(name, rect) for name, status, kind, rect in cells(data_file) if kind.startswith('BLOCK')]
by_y = collections.defaultdict(list)
for name, rect in macros:
    for row in range(rect[1] // 10000, 1 + rect[3] // 10000):
        by_y[row].append((name, rect))

stats = collections.Counter()
distances = []
per_macro = collections.Counter()
origins = collections.Counter()
worst = []
for name, status, kind, (x, y, right, top) in cells(data_file):
    if kind.startswith('BLOCK') or status in ('FIRM','LOCKED','FIXED','COVER'):
        continue
    stats['movable'] += 1
    origins[x,y] += 1
    for macro, (l,b,r,t) in by_y[y // 10000]:
        if x >= r or y >= t or right <= l or top <= b:
            continue
        d = min(r-x, right-l, t-y, top-b) / 1000
        distances.append(d)
        per_macro[macro] += 1
        if d >= 20:
            worst.append((d,name,macro))
        break

result = dict(stats)
result.update(macros=len(macros), overlapping_macro=len(distances),
              macro_depth_ge_um={n:sum(d>=n for d in distances) for n in (1,5,10,20,50,80)},
              max_depth_um=max(distances,default=0),
              excess_same_origin=sum(count-1 for count in origins.values()),
              maximum_at_one_origin=max(origins.values()), by_macro=per_macro,
              deepest=sorted(worst,reverse=True)[:10])
print(json.dumps(result, indent=2))
