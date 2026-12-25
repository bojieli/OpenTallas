#!/usr/bin/env python3
"""die_pg_cell_stacks: power die-level standard cells that no block rail feeds, after die_pg_build.py.

HEAD-DIEPG / TOOL-DIEPG 12-06.  For every cell outside every block outline, and every cell named in ST_CELLS, and for each
of its two M1 rails: a via stack M1..M7 on the rail, an M7 strap to the nearest same-net M8 die stripe piece covering the
column, and a VIA78 onto it, added to the VDD / VSS special wires.  The column is searched along the cell (18 dbu step,
first with MARG spacing, then at zero margin) so that no new shape overlaps
  every signal shape of the routed die (physloop/actions/short_scan.collect on the grid-less stitch ST_SIG),
  the signal pins of the cells themselves and of their neighbours,
  the stacks of the other net already added,
  OBS and pin shapes (M1..M7 and their cuts, placed) of every block near a cell: the case of a listed cell inside a block.
The rail height of each net comes from the cell's own supply pin as placed, so flipped rows are handled.  NOT checked:
spacing rules below zero margin, and special wires already in ST_IN (the grid's M7 via pads lie inside block pins).  Run
the short scan on the result.  Cells for which no column is free are listed under "failed" and stay unpowered.

  ST_SIG=merged.odb ST_IN=die_pg.odb ST_OUT=out.odb ST_STATS=stats.json [ST_CELLS=names.txt] \\
      openroad -no_init -python -exit die_pg_cell_stacks.py          (also writes ST_OUT with suffix .def)
ST_CELLS: one instance name per line.  Everything above build() is pure geometry in dbu (test_die_pg_cell_stacks.py).
"""
import bisect
import collections
import importlib.util
import json
import os
import sys

MARG = 18          # preferred spacing to foreign shapes, dbu
STEP = 18          # column search step
INSET = 40         # first / last column from the cell edge
WIN = 4000         # obstacle window around each cell
NSTRIPE = 60       # nearest same-net stripe pieces tried per rail
CELL = 2000        # bin size of the obstacle index
NETS = ("VSS", "VDD")                                   # order of work per cell
OBST_LAYERS = {"M%d" % k for k in range(1, 8)} | {"V%d" % k for k in range(1, 8)}
HERE = os.path.dirname(os.path.abspath(__file__))


class Index:
    """binned rectangles per layer"""

    def __init__(self, size=CELL):
        self.size, self.h, self.count = size, {}, collections.Counter()

    def _bins(self, b):
        for gx in range(b[0] // self.size, b[2] // self.size + 1):
            for gy in range(b[1] // self.size, b[3] // self.size + 1):
                yield gx, gy

    def add(self, layer, box, tag=True):
        self.count[layer] += 1
        for g in self._bins(box):
            self.h.setdefault((layer,) + g, []).append((box, tag))

    def clash(self, layer, box, marg=0):
        """tag of a rectangle of the layer closer than marg to box (marg 0: positive-area overlap), else None"""
        grown = (box[0] - marg, box[1] - marg, box[2] + marg, box[3] + marg)
        for g in self._bins(grown):
            for q, tag in self.h.get((layer,) + g, ()):
                if q[0] < grown[2] and grown[0] < q[2] and q[1] < grown[3] and grown[1] < q[3]:
                    return tag
        return None


def nearest_stripes(stripes, y, n=NSTRIPE):
    """stripes sorted [(ylo, yhi, xlo, xhi)] -> the n nearest to y by centre (ties: the lower one first)"""
    i = bisect.bisect_left(stripes, (y,))
    near = stripes[max(0, i - n - 1):i + n + 1]
    return sorted(near, key=lambda s: abs((s[0] + s[1]) // 2 - y))[:n]


def rail_ys(pins):
    """pins [(net, rect)] placed supply pin shapes of one cell -> {net: rail centre y}"""
    out = {}
    for net in NETS:
        ys = [(r[1] + r[3]) // 2 for n, r in pins if n == net]
        if not ys:
            raise ValueError("cell without a %s pin" % net)
        out[net] = min(ys)
    return out


def stack_shapes(x, y_rail, y_stripe, lower, top):
    """lower = [[(layer, rect)] of VIA12 .. VIA67], top = VIA78 boxes -> every new metal / cut rectangle (its M8 pad apart)"""
    m7 = [b for lay, b in top if lay == "M7"][0]
    hx, hy = m7[2], m7[3]
    shapes = [(lay, (x + b[0], y_rail + b[1], x + b[2], y_rail + b[3])) for via in lower for lay, b in via]
    strap = (x - hx, min(y_rail, y_stripe) - hy, x + hx, max(y_rail, y_stripe) + hy)
    shapes.append(("M7", strap))
    shapes += [(lay, (x + b[0], y_stripe + b[1], x + b[2], y_stripe + b[3])) for lay, b in top if lay != "M8"]
    return shapes, strap


def find_stack(cell, y_rail, stripes, lower, top, obstacles, other, margins=(MARG, 0)):
    """first free column of a cell rail -> (x, y_stripe, shapes, strap, margin), else None.

    obstacles / other are Index objects (foreign geometry / the other net's new stacks)."""
    m8_half = max(b[2] for lay, b in top if lay == "M8")
    near = nearest_stripes(stripes, y_rail)
    for marg in margins:
        for x in range(cell[0] + INSET, cell[2] - INSET, STEP):
            st = next((s for s in near if s[2] <= x - m8_half and x + m8_half <= s[3]), None)
            if st is None:
                continue
            yc = (st[0] + st[1]) // 2
            shapes, strap = stack_shapes(x, y_rail, yc, lower, top)
            if all(obstacles.clash(l, b, marg) is None and other.clash(l, b, marg) is None for l, b in shapes):
                return x, yc, shapes, strap, marg
    return None


def overlaps(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def inside(a, b):
    return b[0] <= a[0] and a[2] <= b[2] and b[1] <= a[1] and a[3] <= b[3]


def select_cells(boxes, blocks, listed):
    """boxes {std cell name: rect}, blocks [rect], listed names -> sorted names to power (listed, or outside every block).
    An unlisted cell that straddles a block outline, or a listed name that is no standard cell, is an error."""
    unknown = [n for n in listed if n not in boxes]
    if unknown:
        raise ValueError("ST_CELLS: %d names are not standard cells of the die, first %s" % (len(unknown), unknown[0]))
    big = Index(100000)
    for b in blocks:
        big.add("B", b, b)

    def hits(r):
        return {t for g in big._bins(r) for q, t in big.h.get(("B",) + g, ()) if overlaps(q, r)}

    want = set(listed)
    for name, r in boxes.items():
        h = hits(r)
        if name in want or any(inside(r, b) for b in h):
            continue
        if h:
            raise ValueError("cell %s straddles a block outline and is not listed in ST_CELLS" % name)
        want.add(name)
    return sorted(want)


# ---------------------------------------------------------------------------------------------------- OpenDB side
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def build():
    import odb
    scan = _load("ot_short_scan", os.path.join(HERE, "..", "physloop", "actions", "short_scan.py"))
    pgb = _load("ot_die_pg_build", os.path.join(HERE, "die_pg_build.py"))
    env = os.environ
    out_odb = env["ST_OUT"]
    listed = []
    if env.get("ST_CELLS"):
        with open(env["ST_CELLS"]) as f:
            listed = [l.strip() for l in f if l.strip()]
    db0 = odb.dbDatabase.create()
    odb.read_db(db0, env["ST_SIG"])
    b0 = db0.getChip().getBlock()
    tmp = out_odb + ".sig.def"
    b0.setDefUnits(1000)
    odb.write_def(b0, tmp)
    layers, names = scan.collect(b0, odb, tmp)
    os.remove(tmp)
    print("STK signal shapes", sum(len(v) for v in layers.values()), flush=True)

    db = odb.dbDatabase.create()
    odb.read_db(db, env["ST_IN"])
    blk = db.getChip().getBlock()
    tech = db.getTech()

    def box(o):
        return (o.xMin(), o.yMin(), o.xMax(), o.yMax())

    def placed(inst, g):
        m, bb = inst.getMaster(), inst.getBBox()
        return pgb.place_rect(inst.getOrient(), bb.xMin(), bb.yMin(), m.getWidth(), m.getHeight(), box(g))

    blocks, std = [], {}
    for i in blk.getInsts():
        if i.getMaster().isBlock():
            blocks.append((box(i.getBBox()), i))
        else:
            std[i.getName()] = i
    boxes = {n: box(i.getBBox()) for n, i in std.items()}
    cells = select_cells(boxes, [b for b, _i in blocks], listed)
    print("STK cells to power", len(cells), "listed", len(listed), flush=True)

    windows = Index()
    for n in cells:
        r = boxes[n]
        windows.add("W", (r[0] - WIN, r[1] - WIN, r[2] + WIN, r[3] + WIN))
    near = lambda q: windows.clash("W", q) is not None
    obst = Index()
    for lay, shapes in layers.items():
        for x0, y0, x1, y1, n in shapes:
            if near((x0, y0, x1, y1)):
                obst.add(lay, (x0, y0, x1, y1), names[n])
    for n, i in std.items():
        if not near(boxes[n]):
            continue
        for mt in i.getMaster().getMTerms():
            if mt.getSigType() in ("POWER", "GROUND"):
                continue
            for mp in mt.getMPins():
                for g in mp.getGeometry():
                    obst.add(g.getTechLayer().getName(), placed(i, g), n + "/" + mt.getName())
    nblk = 0
    for bb, i in blocks:
        if not near(bb):
            continue
        nblk += 1
        m = i.getMaster()
        geo = list(m.getObstructions()) + [g for mt in m.getMTerms() for mp in mt.getMPins() for g in mp.getGeometry()]
        for g in geo:
            tl = g.getTechLayer()
            if tl is None or tl.getName() not in OBST_LAYERS:
                continue
            q = placed(i, g)
            if near(q):
                obst.add(tl.getName(), q, i.getName() + "/block")
    print("STK obstacles", dict(obst.count), "blocks near cells", nblk, flush=True)

    vias = {}
    for k in range(1, 8):
        v = tech.findVia("VIA%d%d" % (k, k + 1))
        if v is None:
            raise ValueError("no tech via VIA%d%d" % (k, k + 1))
        vias[k] = (v, [(b.getTechLayer().getName(), box(b)) for b in v.getBoxes()])
    lower, top = [vias[k][1] for k in range(1, 7)], vias[7][1]
    stripes = {n: [] for n in NETS}
    sw = {}
    for n in NETS:
        net = blk.findNet(n)
        if net is None or not net.getSWires():
            raise ValueError("ST_IN has no special wires on %s (run die_pg_build.py first)" % n)
        sw[n] = net.getSWires()[0]
        for w in net.getSWires():
            for s in w.getWires():
                if not s.isVia() and s.getTechLayer().getName() == "M8":
                    stripes[n].append((s.yMin(), s.yMax(), s.xMin(), s.xMax()))
        stripes[n].sort()
    added = {n: Index() for n in NETS}
    M7 = tech.findLayer("M7")
    done, failed = [], []
    for name in cells:
        i = std[name]
        pins = [(mt.getName(), placed(i, g)) for mt in i.getMaster().getMTerms() if mt.getName() in NETS
                for mp in mt.getMPins() for g in mp.getGeometry()]
        rails = rail_ys(pins)
        for net in NETS:
            yr = rails[net]
            hit = find_stack(boxes[name], yr, stripes[net], lower, top, obst, added["VDD" if net == "VSS" else "VSS"])
            if hit is None:
                failed.append((name, net))
                continue
            x, yc, shapes, strap, marg = hit
            for k in range(1, 7):
                odb.dbSBox_create(sw[net], vias[k][0], x, yr, "STRIPE")
            odb.dbSBox_create(sw[net], M7, *strap, "STRIPE")
            odb.dbSBox_create(sw[net], vias[7][0], x, yc, "STRIPE")
            for lay, b in shapes:
                added[net].add(lay, b, net)
            done.append((name, net, x, yr, yc, marg))
    print("STK placed", len(done), "failed", len(failed), failed[:50], flush=True)
    print("STK margin0", sum(1 for p in done if p[5] == 0), "max strap um", max((abs(p[3] - p[4]) for p in done), default=0) / 1000.0)
    with open(env["ST_STATS"], "w") as f:
        json.dump(dict(placed=done, failed=failed), f, indent=1)
    odb.write_db(db, out_odb)
    odb.write_def(blk, os.path.splitext(out_odb)[0] + ".def")
    print("STK_DONE")


if __name__ == "__main__":
    build()
    sys.stdout.flush()
