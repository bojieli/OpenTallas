"""ck_move: move the die clock cells that short a block obstruction in one routed tile.
  TILE=<tile dir> [HALO_NM=100] [REACH_UM=40] openroad -no_init -python -exit ck_move.py
Reads TILE/region.odb (unrouted) and TILE/drt_drc.rpt.  For every Short between a die clock net (ck_*) and an
obstruction, the clock cells of that net within NEAR of the marker move to the nearest legal row position whose body,
grown by HALO, has no M1-M3 block obstruction and no other cell.  The old region.odb is kept as region.orig.odb;
moves.tsv records name, old and new location (dbu, die frame).  A cell with no legal position stays and is counted."""
import bisect
import collections
import os
import re
import shutil

NEAR_NM = 1200
LOW = ("M1", "M2", "M3")


def markers(text):
    """[(layer, (x0, y0, x1, y1) um, {clock nets})] of the Short markers between a ck_ net and an obstruction"""
    out = []
    for blk in text.split("violation type: ")[1:]:
        if not blk.startswith("Short"):
            continue
        srcs = re.search(r"srcs:(.*)", blk).group(1).split()
        nets = {s[4:] for s in srcs if s.startswith("net:ck_")}
        m = re.search(r"bbox = \(\s*([\d.-]+), ([\d.-]+)\) - \(\s*([\d.-]+), ([\d.-]+)\) on Layer (\S+)", blk)
        if nets and any(s.startswith(("obstruction", "blockage", "inst:")) for s in srcs) and m:
            out.append((m.group(5), tuple(float(m.group(i)) for i in range(1, 5)), nets))
    return out


def clear(rects, box):
    return not any(r[0] < box[2] and r[2] > box[0] and r[1] < box[3] and r[3] > box[1] for r in rects)


def nearest_site(old, w, h, rows, obstacles, cells, halo, reach):
    """nearest (x, y, orient) in rows [(y, x0, count, step, orient)] where the grown body is free"""
    ox, oy = old
    cand = []
    for y, x0, count, step, orient in rows:
        dy = abs(y - oy)
        if dy > reach:
            continue
        k = max(0, min(count - 1, (ox - x0) // step))
        for d in range(0, reach // step + 1):
            for kk in {k - d, k + d}:
                if 0 <= kk < count:
                    x = x0 + kk * step
                    if abs(x - ox) + dy <= reach:
                        cand.append((abs(x - ox) + dy, x, y, orient))
    for _, x, y, orient in sorted(cand):
        if (x, y) == old:
            continue
        if clear(obstacles, (x - halo, y - halo, x + w + halo, y + h + halo)) and clear(cells, (x, y, x + w, y + h)):
            return x, y, orient
    return None


def main():
    import odb
    tile = os.environ["TILE"]
    halo = int(os.environ.get("HALO_NM", "100"))
    reach = int(float(os.environ.get("REACH_UM", "40")) * 1000)
    marks = markers(open(f"{tile}/drt_drc.rpt").read())
    if not os.path.exists(f"{tile}/region.orig.odb"):
        shutil.copy(f"{tile}/region.odb", f"{tile}/region.orig.odb")
    db = odb.dbDatabase.create()
    odb.read_db(db, f"{tile}/region.orig.odb")
    block = db.getChip().getBlock()
    die = block.getDieArea()
    insts = list(block.getInsts())
    ck = [i for i in insts if not i.getMaster().isBlock() and i.getName().startswith("ck_")]
    move = {}
    for _layer, box, nets in marks:
        b = tuple(int(v * 1000) for v in box)
        near = []
        for i in ck:
            bb = i.getBBox()
            gap = max(bb.xMin() - b[2], b[0] - bb.xMax(), 0) + max(bb.yMin() - b[3], b[1] - bb.yMax(), 0)
            if gap <= NEAR_NM and any(t.getNet() and t.getNet().getName() in nets for t in i.getITerms()):
                near.append((gap, i.getName(), i))
        if near:
            gap, name, inst = min(near, key=lambda v: v[:2])
            move[name] = inst
    rows = [(r.getOrigin()[1], r.getOrigin()[0], r.getSiteCount(), r.getSpacing(), r.getOrient()) for r in block.getRows()]
    # M1-M3 obstructions near the cells to move: die obstructions plus the OBS of the blocks kept in this tile
    wins = []
    for i in move.values():
        bb = i.getBBox()
        wins.append((bb.xMin() - reach - 2000, bb.yMin() - reach - 2000, bb.xMax() + reach + 2000, bb.yMax() + reach + 2000))
    obstacles = [[] for _ in wins]

    def add(r):
        for k, w in enumerate(wins):
            if r[0] < w[2] and r[2] > w[0] and r[1] < w[3] and r[3] > w[1]:
                obstacles[k].append(r)
    for ob in block.getObstructions():
        bb = ob.getBBox()
        if bb.getTechLayer().getName() in LOW:
            add((bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax()))
    for i in insts:
        m = i.getMaster()
        if not m.isBlock():
            continue
        b, w, h, o = i.getBBox(), m.getWidth(), m.getHeight(), str(i.getOrient())
        if not any(b.xMin() < v[2] and b.xMax() > v[0] and b.yMin() < v[3] and b.yMax() > v[1] for v in wins):
            continue                    # a block away from every cell to move: its millions of OBS are not read
        f = {"R0": lambda x, y: (x, y), "MY": lambda x, y: (w - x, y), "MX": lambda x, y: (x, h - y),
             "R180": lambda x, y: (w - x, h - y)}[o]
        for g in m.getObstructions():
            lay = g.getTechLayer()
            if lay is None or lay.getName() not in LOW:
                continue
            ax, ay = f(g.xMin(), g.yMin())
            cx, cy = f(g.xMax(), g.yMax())
            add((b.xMin() + min(ax, cx), b.yMin() + min(ay, cy), b.xMin() + max(ax, cx), b.yMin() + max(ay, cy)))
    stat = collections.Counter(markers=len(marks), cells=len(move))
    lines = ["name\told_x\told_y\tnew_x\tnew_y\torient"]
    for k, (name, inst) in enumerate(move.items()):
        m = inst.getMaster()
        old = tuple(inst.getLocation())
        cells = []
        for j in insts:
            if j.getName() == name or j.getMaster().isBlock():
                continue
            bb = j.getBBox()
            if bb.xMin() < wins[k][2] and bb.xMax() > wins[k][0] and bb.yMin() < wins[k][3] and bb.yMax() > wins[k][1]:
                cells.append((bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax()))
        obs = obstacles[k]
        got = nearest_site(old, m.getWidth(), m.getHeight(), rows, obs, cells, halo, reach)
        if got is None or not (die.xMin() <= got[0] and got[0] + m.getWidth() <= die.xMax()
                              and die.yMin() <= got[1] and got[1] + m.getHeight() <= die.yMax()):
            stat["no_site"] += 1
            continue
        x, y, orient = got
        inst.setPlacementStatus("PLACED")
        inst.setOrient(orient)
        inst.setLocation(x, y)
        inst.setPlacementStatus("FIRM")
        stat["moved"] += 1
        lines.append(f"{name}\t{old[0]}\t{old[1]}\t{x}\t{y}\t{orient}")
    open(f"{tile}/moves.tsv", "w").write("\n".join(lines) + "\n")
    odb.write_db(db, f"{tile}/region.odb")
    print("CK_MOVE", dict(stat), flush=True)


if os.environ.get("TILE"):
    main()
