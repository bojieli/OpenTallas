#!/usr/bin/env python3
"""cmap.py KIT congestion.rpt : GRT overflow by direction and 100 um tile, with the macro covering / nearest each hot tile"""
import re, sys, collections
K, rpt = sys.argv[1], sys.argv[2]
exec(open(__file__.rsplit("/", 1)[0] + "/facing.py").read().split("out=[]")[0].replace("float(sys.argv[2]) if len(sys.argv)>2 else 40.0", "40.0"))
txt = open(rpt).read(); tot = collections.Counter(); tile = collections.Counter(); where = collections.Counter(); n = 0
for blk in re.split(r"violation type: ", txt)[1:]:
    d = blk.split()[0]
    b = re.search(r"bbox\s*=\s*\(\s*([\d.]+),\s*([\d.]+)\)\s*-\s*\(\s*([\d.]+),\s*([\d.]+)\)", blk)
    o = re.search(r"overflow:\s*(\d+)", blk); c = re.search(r"capacity:\s*(\d+)\s+usage:\s*(\d+)", blk)
    if not b: continue
    ov = int(o[1]) if o else (int(c[2]) - int(c[1]) if c else 1)
    x = (float(b[1]) + float(b[3])) / 2; y = (float(b[2]) + float(b[4])) / 2
    tot[d] += ov; tile[(d[0], int(x // 100) * 100, int(y // 100) * 100)] += ov; n += 1
    m = [i for i in I if i[2] <= x <= i[4] and i[3] <= y <= i[5]]
    if m: where["over " + m[0][1]] += ov
    else:
        near = [i for i in I if max(i[2] - x, 0, x - i[4]) <= 20 and max(i[3] - y, 0, y - i[5]) <= 20]
        where["channel (2+ macros within 20um)" if len(near) > 1 else "beside one macro" if near else "open area"] += ov
print("edges", n, "overflow", dict(tot))
print("by place", where.most_common(10))
print("hot 100um tiles", tile.most_common(12))
