#!/usr/bin/env python3
"""die_reserve: write die_real_block_check's RESERVE_DIR: for every block master, reserve_<master>.tsv = the block's
FILLER / DECAP instances that lie under a die standard cell (union over every placement of the master).  Those are the
only block instances a die cell may displace; any other overlap still fails the check.

  DIE_ODB=die.odb MANIFEST=manifest.json OUT_DIR=reserve openroad -no_init -python -exit die_reserve.py
manifest.json is die_real_block_check's.  Needs die_real_block_check.py beside it."""
import json
import os
import sys

sys.path.insert(0, os.environ.get("RESERVE_TOOLS") or os.path.dirname(os.path.abspath(globals().get("__file__", sys.argv[0]))))
import die_real_block_check as C


def under_cells(blocks, cells):
    """blocks [(master, inst bbox, orient, w, h)], cells [die rect] -> {master: [rect in the master frame]}"""
    ix = C.Index(2000)
    for r in cells:
        ix.add(r)
    out = {}
    for master, box, orient, w, h in blocks:
        got = out.setdefault(master, [])
        for k in ix.query(box):
            got.append(C.to_master(box, orient, w, h, ix.rects[k]))
    return out


def main(env=os.environ):
    import odb
    man = json.load(open(env["MANIFEST"]))["masters"]
    out = env["OUT_DIR"]
    os.makedirs(out, exist_ok=True)
    db = odb.dbDatabase.create()
    odb.read_db(db, env["DIE_ODB"])
    blocks, cells = [], []
    for i in db.getChip().getBlock().getInsts():
        m, b = i.getMaster(), C.box(i.getBBox())
        if m.isBlock():
            blocks.append((m.getName(), b, str(i.getOrient()), m.getWidth(), m.getHeight()))
        else:
            cells.append(b)
    want = under_cells(blocks, cells)
    odb.dbDatabase.destroy(db)
    total = 0
    for master, rects in sorted(want.items()):
        if master not in man or not rects:
            continue
        bdb = odb.dbDatabase.create()
        odb.read_db(bdb, man[master]["odb"])
        ix = C.Index(2000)
        for r in rects:
            ix.add(r)
        names = [i.getName() for i in bdb.getChip().getBlock().getInsts()
                 if C.is_fill(i.getMaster().getName()) and ix.query(C.box(i.getBBox()))]
        odb.dbDatabase.destroy(bdb)
        with open(os.path.join(out, "reserve_%s.tsv" % master), "w") as f:
            f.write("instance\n" + "".join(n + "\n" for n in names))
        total += len(names)
        print("RESERVE", master, "die cells", len(rects), "fillers", len(names), flush=True)
    print("RESERVE_END masters", len(want), "fillers", total, flush=True)


if os.environ.get("DIE_ODB") and __name__ in ("__main__", "builtins"):
    main()
