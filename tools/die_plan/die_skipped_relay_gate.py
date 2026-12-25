#!/usr/bin/env python3
"""die_skipped_relay_gate: no die cell may sit in a relay rect a block did NOT reserve.

die_bays.tcl skips a die relay rect it cannot reserve (macro, fixed tap, landing band, feed-through seat) and lists it in
die_bays_skipped.tsv.  The die must move that spot; this gate fails when a die cell is still placed there, on any instance of
the block type, so a skip cannot pass silently once the die relays are instantiated.

  GATE_ODB=die.odb GATE_SKIPPED=a.tsv[,b.tsv] GATE_KIT=kit.json GATE_OUT=gate.json openroad -python -exit die_skipped_relay_gate.py
Skipped lists: type kind x0_um y0_um x1_um y1_um reason (block frame); only kind "relay" rows are checked.
Fails closed: no list, a malformed row, or a listed type that has no instance on the die is a FAIL.
GATE_INJECT=1 (negative control) adds one rect on top of a real die cell: the gate must then FAIL.
"""
import collections
import json
import os
import sys


def read_skipped(paths):
    rows = []
    for p in paths:
        for n, line in enumerate(open(p), 1):
            f = line.rstrip("\n").split("\t")
            if not line.strip() or f[0] == "type":
                continue
            if len(f) < 7:
                raise ValueError("%s line %d: expected type kind x0 y0 x1 y1 reason" % (p, n))
            if f[1] == "relay":
                rows.append((f[0], tuple(int(round(float(v) * 1000)) for v in f[2:6]), f[6]))
    return rows


def to_die(rect, block, orient):
    """block-frame rect (nm) -> die rect on an instance with bounding box `block`"""
    x0, y0, x1, y1 = rect
    bx0, by0, bx1, by1 = block
    if orient not in ("R0", "MX", "MY", "R180"):
        raise ValueError("unsupported orientation " + orient)
    w, h = bx1 - bx0, by1 - by0
    xs = (x0, x1) if orient in ("R0", "MX") else (w - x1, w - x0)
    ys = (y0, y1) if orient in ("R0", "MY") else (h - y1, h - y0)
    return (bx0 + xs[0], by0 + ys[0], bx0 + xs[1], by0 + ys[1])


def check(rows, type_master, blocks, cells, bin_nm=50000):
    """rows from read_skipped; blocks {master: [(name, bbox, orient)]}; cells [(name, bbox)].  -> (violations, problems)"""
    grid = collections.defaultdict(list)
    for name, b in cells:
        for i in range(b[0] // bin_nm, b[2] // bin_nm + 1):
            for j in range(b[1] // bin_nm, b[3] // bin_nm + 1):
                grid[(i, j)].append((name, b))
    bad, problems = [], []
    for t, rect, why in rows:
        insts = blocks.get(type_master.get(t, t), [])
        if not insts:
            problems.append("type %s has no instance on the die" % t)
        for inst, bbox, orient in insts:
            a = to_die(rect, bbox, orient)
            hit = {n for i in range(a[0] // bin_nm, a[2] // bin_nm + 1) for j in range(a[1] // bin_nm, a[3] // bin_nm + 1)
                   for n, b in grid.get((i, j), ()) if b[0] < a[2] and b[2] > a[0] and b[1] < a[3] and b[3] > a[1]}
            if hit:
                bad.append(dict(type=t, instance=inst, rect_um=[v / 1000 for v in rect], reason=why, cells=sorted(hit)[:8],
                                count=len(hit)))
    return bad, problems


def run(env=os.environ):
    import odb
    paths = [p for p in env.get("GATE_SKIPPED", "").split(",") if p]
    if not paths:
        raise ValueError("GATE_SKIPPED names no list")
    rows = read_skipped(paths)
    kit = json.load(open(env["GATE_KIT"]))["abstracts"]
    type_master = {t: v["physical_module"] for t, v in kit.items()}
    db = odb.dbDatabase.create()
    odb.read_db(db, env["GATE_ODB"])
    blocks, cells = collections.defaultdict(list), []
    for i in db.getChip().getBlock().getInsts():
        b = i.getBBox()
        bb = (b.xMin(), b.yMin(), b.xMax(), b.yMax())
        if str(i.getMaster().getType()).startswith("BLOCK"):
            blocks[i.getMaster().getName()].append((i.getName(), bb, str(i.getOrient())))
        else:
            cells.append((i.getName(), bb))
    if int(env.get("GATE_INJECT", 0)):
        master, insts = next((m, v) for m, v in sorted(blocks.items()) if any(
            c[0] >= v[0][1][0] and c[2] <= v[0][1][2] and c[1] >= v[0][1][1] and c[3] <= v[0][1][3] for _, c in cells))
        name, bb, orient = insts[0]
        c = next(c for _, c in cells if c[0] >= bb[0] and c[2] <= bb[2] and c[1] >= bb[1] and c[3] <= bb[3])
        local = (c[0] - bb[0], c[1] - bb[1], c[2] - bb[0], c[3] - bb[1])
        w, h = bb[2] - bb[0], bb[3] - bb[1]
        local = to_die(local, (0, 0, w, h), orient)          # the mirrors are their own inverse
        rows.append((master, local, "injected"))
        type_master[master] = master
    bad, problems = check(rows, type_master, blocks, cells)
    verdict = "PASS" if not bad and not problems else "FAIL"
    json.dump(dict(verdict=verdict, rects=len(rows), occupied=bad, problems=problems), open(env["GATE_OUT"], "w"), indent=1)
    print("DIE_SKIPPED_RELAY_GATE %s rects %d occupied %d problems %d" % (verdict, len(rows), len(bad), len(problems)), flush=True)
    return verdict


if os.environ.get("GATE_ODB") and __name__ in ("__main__", "builtins"):
    sys.exit(0 if run() == "PASS" else 1)
