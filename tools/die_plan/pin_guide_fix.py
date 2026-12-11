# Guide fix for DRT-0255 "Maze Route cannot find path of net <ck>": a block pin (bterm) on a high layer (M10/M11 on tile edges) whose gcell has guides ONLY on layers
# above it (M12/M13): the pin-access stack has no guide on the pin layer(s), so the guided detail router cannot reach it.  For every net, every bterm pin shape on layer L
# whose gcell (GCELL_NM, default 2700) has no guide on L gets a guide box on L and on every layer between L and the lowest layer that has a guide on that gcell.
# t10_23 test (12-10): plain pin guides still die with DRT-0255; VARIANT a (default: + the 4 neighbour gcells), b (copy of the whole M12 path down to M10/M11) and c (die +1 gcell) all pass it.
# Env: IN OUT [VARIANT=a|b|c|none] [GCELL_NM=2700] [NETS=comma list or ck_ prefix match via NET_PREFIX]
import os, sys


def lnum(name):
    return int(name[1:])


def plan(pin_layer, pin_rect, guides_at, g):
    """pin_rect (x0, y0, x1, y1); guides_at {layer name: True} for guides over the pin's gcell.  Returns [(layer, gcell box)] to add: the pin layer and every layer up to
    (not including) the lowest guided layer above it; [] when the pin layer already has a guide here or nothing is guided above."""
    L = lnum(pin_layer)
    if pin_layer in guides_at: return []
    above = sorted(lnum(n) for n in guides_at if lnum(n) > L)
    if not above: return []
    cx, cy = (pin_rect[0] + pin_rect[2]) // 2, (pin_rect[1] + pin_rect[3]) // 2
    box = ((cx // g) * g, (cy // g) * g, (cx // g) * g + g, (cy // g) * g + g)
    return [("M%d" % n, box) for n in range(L, above[0])]


def neighbours(new, g):
    """the four gcells around every planned guide box on the same layer (variant a: DRT needs the pin gcell's neighbours guided too)."""
    return [(ln, (bx[0] + dx, bx[1] + dy, bx[2] + dx, bx[3] + dy)) for ln, bx in new for dx, dy in ((g, 0), (-g, 0), (0, g), (0, -g))]


def main():
    import odb
    db = odb.dbDatabase.create(); odb.read_db(db, os.environ["IN"]); tech = db.getTech(); blk = db.getChip().getBlock()
    g = int(os.environ.get("GCELL_NM", "2700")); pre = os.environ.get("NET_PREFIX", "")
    added = nets = 0
    for net in blk.getNets():
        if pre and not net.getName().startswith(pre): continue
        gs = [(x.getLayer().getName(), x.getBox()) for x in net.getGuides()]
        new = []
        for bt in net.getBTerms():
            for bp in bt.getBPins():
                for b in bp.getBoxes():
                    if b.getTechLayer() is None: continue
                    cx, cy = (b.xMin() + b.xMax()) // 2, (b.yMin() + b.yMax()) // 2
                    at = {n: True for n, r in gs if r.xMin() <= cx < r.xMax() and r.yMin() <= cy < r.yMax()}
                    new += plan(b.getTechLayer().getName(), (b.xMin(), b.yMin(), b.xMax(), b.yMax()), at, g)
        var = os.environ.get("VARIANT", "a")
        if var == "a":                  # also the gcell one step inward (toward the tile) on the same layers
            ext = neighbours(new, g)
            new = new + ext
        if var == "b" and new:          # copy every guide box of the net's top layers down to the pin layers: a full M10/M11 guide path under the M12 path
            lows = sorted({int(ln[1:]) for ln, _ in new})
            top = [x for x in gs if int(x[0][1:]) > max(lows)]
            ltop = min(int(x[0][1:]) for x in top) if top else None
            for n, r in gs:
                if ltop and int(n[1:]) == ltop:
                    for L in range(min(lows), ltop): new.append(("M%d" % L, (r.xMin(), r.yMin(), r.xMax(), r.yMax())))
        for ln, bx in sorted(set(new)):
            lay = tech.findLayer(ln); odb.dbGuide.create(net, lay, lay, odb.Rect(*bx), False); added += 1
        nets += bool(new)
    if os.environ.get("VARIANT") == "c":     # the die area grows by one gcell on every side: the pin is then not on the routing boundary
        d = blk.getDieArea(); blk.setDieArea(odb.Rect(d.xMin() - g, d.yMin() - g, d.xMax() + g, d.yMax() + g))
    print("PINGUIDE nets", nets, "guides added", added, flush=True)
    odb.write_db(db, os.environ["OUT"]); sys.stdout.flush(); os._exit(0)


if __name__ == "__main__":
    main()
