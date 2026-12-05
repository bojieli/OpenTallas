"""Dump macro rectangles, tech routing layers and net terminals from an ODB for chan_cap.py.

Run inside OpenROAD (read-only):  openroad -python chan_dump.py <in.odb> <out_dir>
Writes <out_dir>/chan_dump.json (die, macros, io pins, layers) and <out_dir>/chan_nets.tsv
(one row per signal net: name, n_terms, then x,y,kind triples; kind M<macro index> | C | P).
Nets with more than MAXT terminals (clock / reset / scan trees) are written with n_terms only
and no triples, so the consumer can count them as excluded.
"""
import json
import os
import sys

import odb

MAXT = int(os.environ.get("CHAN_MAXT", "64"))


def main(odb_path, out_dir):
    db = odb.dbDatabase.create()
    odb.read_db(db, odb_path)
    blk = db.getChip().getBlock()
    D = float(blk.getDbUnitsPerMicron())
    die = blk.getDieArea()
    tech = db.getTech()
    layers = []
    for lay in tech.getLayers():
        if lay.getType() != "ROUTING":
            continue
        layers.append({"name": lay.getName(), "dir": str(lay.getDirection()),
                       "pitch": lay.getPitch() / D, "width": lay.getWidth() / D,
                       "level": lay.getRoutingLevel()})
    macros = []
    midx = {}
    for inst in blk.getInsts():
        if inst.getMaster().isBlock():
            bb = inst.getBBox()
            midx[inst.getName()] = len(macros)
            macros.append({"name": inst.getName(), "master": inst.getMaster().getName(),
                           "x0": bb.xMin() / D, "y0": bb.yMin() / D,
                           "x1": bb.xMax() / D, "y1": bb.yMax() / D})
    io = []
    for bt in blk.getBTerms():
        bb = bt.getBBox()
        if bb is None:
            continue
        io.append({"name": bt.getName(), "x": (bb.xMin() + bb.xMax()) / 2 / D,
                   "y": (bb.yMin() + bb.yMax()) / 2 / D})
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "chan_nets.tsv"), "w") as f:
        for net in blk.getNets():
            if net.getSigType() != "SIGNAL":
                continue
            its = net.getITerms()
            bts = net.getBTerms()
            n = len(its) + len(bts)
            if n < 2:
                continue
            if n > MAXT:
                f.write("%s\t%d\n" % (net.getName(), n))
                continue
            row = [net.getName(), str(n)]
            for it in its:
                inst = it.getInst()
                ok, x, y = it.getAvgXY()
                if not ok:
                    bb = inst.getBBox()
                    x, y = (bb.xMin() + bb.xMax()) / 2, (bb.yMin() + bb.yMax()) / 2
                kind = "M%d" % midx[inst.getName()] if inst.getName() in midx else "C"
                row += ["%.3f" % (x / D), "%.3f" % (y / D), kind]
            for bt in bts:
                bb = bt.getBBox()
                row += ["%.3f" % ((bb.xMin() + bb.xMax()) / 2 / D),
                        "%.3f" % ((bb.yMin() + bb.yMax()) / 2 / D), "P"]
            f.write("\t".join(row) + "\n")
    with open(os.path.join(out_dir, "chan_dump.json"), "w") as f:
        json.dump({"odb": odb_path, "die": [die.xMin() / D, die.yMin() / D, die.xMax() / D, die.yMax() / D],
                   "macros": macros, "io": io, "layers": layers}, f)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
