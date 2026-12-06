"""Alternate clock polarity along each wire path. Every original tap retains root polarity."""
import argparse
from collections import Counter
from pathlib import Path
import re
import os

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("tree", type=Path)
p.add_argument("out", type=Path)
a=p.parse_args()
v = a.tree / "ctree.v"
rx = re.compile(r"  (\w+) (\w+) \(\.A\((\w+)\)(?:, \.Y\((\w+)\))?\);\n")
parent = {}
with v.open() as f:
    for line in f:
        m = rx.fullmatch(line)
        if m:
            if m[1] != "BUFx24_ASAP7_75t_R":
                raise ValueError(f"Non-buffer tree device {m[1]}")
            if m[4]:
                if m[4] in parent:
                    raise ValueError(f"Multiple drivers {m[4]}")
                parent[m[4]] = m[3]

depth = {"root": 0}
def net_depth(net):
    if net not in depth:
        depth[net] = 1 + net_depth(parent[net])
    return depth[net]

count=Counter()
with v.open() as src, (a.out/"ctree.v").open("x") as dest:
    for line in src:
        m=rx.fullmatch(line)
        if m:
            src_depth=net_depth(m[3])
            output=m[4] or ""
            final=output.startswith("t_")
            invert=not final or src_depth % 2 == 1
            if invert:
                line=line.replace("BUFx24_ASAP7_75t_R","CKINVDCx20_ASAP7_75t_R",1)
            count["inverters" if invert else "buffers"]+=1
            if final:
                count["taps"] += 1
                if (src_depth+invert)%2:
                    raise ValueError(f"inverted tap {output}")
        dest.write(line)
os.link(a.tree/"ctree.spef", a.out/"ctree.spef")
print(count)
