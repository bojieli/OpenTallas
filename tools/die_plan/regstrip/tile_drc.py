#!/usr/bin/env python3
"""tile.py clip GDS OUTDIR | tile.py count OUTDIR DECK : run a flat KLayout deck on 192 tiles of the 900 x 278.64 um
parent.  A marker counts in the one tile whose core holds its first point (tiles carry a 2 um halo)."""
import collections, glob, json, os, re, sys

NX, NY, W, H, HALO = 24, 8, 900.072, 278.64, 2.0
core = lambda i, j: (i * W / NX, j * H / NY, (i + 1) * W / NX, (j + 1) * H / NY)


def count(outdir, deck):
    total, missing = collections.Counter(), []
    for i in range(NX):
        for j in range(NY):
            p = os.path.join(outdir, "t%d_%d.%s.lyrdb" % (i, j, deck))
            if not os.path.exists(p) or "</report-database>" not in open(p).read():
                missing.append("t%d_%d" % (i, j))
                continue
            x0, y0, x1, y1 = core(i, j)
            for it in re.findall(r"<item>(.*?)</item>", open(p).read(), re.S):
                cat = re.search(r"<category>'?([^<']*)'?</category>", it).group(1)
                m = re.search(r"<value>[^:<]*:\s*\(+(-?[\d.]+),(-?[\d.]+)", it)
                x, y = float(m.group(1)), float(m.group(2))
                if x0 <= x < x1 and y0 <= y < y1:
                    total[cat] += 1
    print(json.dumps(dict(deck=deck, dir=outdir, missing_tiles=missing, markers=dict(sorted(total.items())))))


if "gds" in globals() or __name__ == "__main__":
    if "gds" not in globals() and sys.argv[1] == "count":
        count(sys.argv[2], sys.argv[3])
    else:
        import pya
        ly = pya.Layout()
        ly.read(gds)                      # noqa: F821  (-rd gds=, out=)
        top = ly.top_cell()
        for i in range(NX):
            for j in range(NY):
                x0, y0, x1, y1 = core(i, j)
                c = ly.cell(ly.clip(top.cell_index(), pya.DBox(x0 - HALO, y0 - HALO, x1 + HALO, y1 + HALO)))
                c.flatten(True)
                c.name = top.name + "_t"
                o = pya.SaveLayoutOptions()
                o.add_cell(c.cell_index())
                ly.write("%s/t%d_%d.gds" % (out, i, j), o)   # noqa: F821
