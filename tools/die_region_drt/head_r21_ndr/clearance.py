"""Minimum Euclidean edge-to-edge separation of distinct M8 nets in each window."""
from collections import Counter
from itertools import combinations
from math import hypot
from pathlib import Path
import json

WINDOWS = {"clock": (8977700, 8469800, 9085500, 8480800),
           "reset": (8882000, 8762000, 9015000, 8766500)}


def measure(shapes, bounds):
    selected = []
    for (name, x, y, xx, yy), count in shapes.items():
        if count and x <= bounds[2] and xx >= bounds[0] and y <= bounds[3] and yy >= bounds[1]:
            selected.append((name, max(x,bounds[0]), max(y,bounds[1]), min(xx,bounds[2]), min(yy,bounds[3])))
    distances = [hypot(max(0, a-u, p-c), max(0, b-v, q-d))
                 for (first,a,b,c,d), (second,p,q,u,v) in combinations(selected, 2) if first != second]
    return min(distances)


shapes = Counter()
for line in Path("shapes.txt.tag").open():
    layer, *coords, kind, ndr, name = line.split()
    if layer == "M8":
        shapes[(name.split(":")[0], *map(int, coords))] += 1
for version in ("baseline", "patch.json", "reset/patch.json"):
    if version != "baseline":
        delta = json.load(open(version))
        for key, sign in (("removed", -1), ("added", 1)):
            for name, layer, *box in delta[key]:
                if layer == "M8":
                    shapes[name, *box] += sign
                    assert shapes[name, *box] >= 0
    print(version, {name: measure(shapes, box) for name, box in WINDOWS.items()})
