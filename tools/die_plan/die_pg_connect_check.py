#!/usr/bin/env python3
"""die_pg_connect_check: independent proof, from the WRITTEN die database, that every block M7 supply pin rectangle
reaches a die M12 stripe that has M12-M13 vias, through die vias and die metal of its own net only.

  PG_ODB=die_pg.odb OUT=check.json openroad -no_init -python -exit die_pg_connect_check.py
  PG_INJECT=N   negative control: first remove one via level (VIA89) of N rectangles' stacks in memory (jogged ones
                first); the check must then report exactly those rectangles and exit 1.
  PG_BLOCK_PINS=json  {die master: {net: [[x0, y0, x1, y1] nm, master frame]}}: M7 supply pin metal of the ROUTED block
                database.  An abstract may list one block strap as several pieces: a piece with no die path of its own counts
                as connected when it lies on one such database rectangle together with a piece that has one (reported
                separately as via_block_pin_metal).  Dump it with die_pg_connect_check.py in BLOCK_DB mode:
  BLOCK_DB=a.odb,b.odb BLOCK_MASTERS=m1,m2 OUT=pins.json openroad -no_init -python -exit die_pg_connect_check.py
Exit 0 only when every rectangle is connected.  Not checked: connectivity through the block's lower layers, IR / EM, DRC."""
import bisect
import collections
import json
import os
import sys

VIA_LAYERS = {"VIA78": (7, 8), "VIA89": (8, 9), "VIAM9_M10": (9, 10), "VIAM10_M11": (10, 11), "VIAM11_M12": (11, 12),
              "VIAM12_M13": (12, 13)}
BIN = 2000


class Net:
    def __init__(self):
        self.boxes = collections.defaultdict(list)       # (layer, xbin) -> [(x0, y0, x1, y1, id)]
        self.vias = collections.defaultdict(list)        # (low layer, xbin) -> [(x, y)]
        self.rows = {}                                   # M12 stripes: y0 -> [(x0, y0, x1, y1)]
        self.top = collections.defaultdict(list)         # y centre of M12-M13 vias -> [x]
        self.enc = {}                                    # (low layer, x, y) -> {layer: (half x, half y)} metal of that via (tech via boxes)
        self.n = 0
        self.centres = None

    def box(self, layer, x0, y0, x1, y1):
        if layer == 12:
            self.rows.setdefault((y0 + y1) // 2, []).append((x0, y0, x1, y1))
            return
        if layer > 12:
            return
        self.n += 1
        for b in range(x0 // BIN, x1 // BIN + 1):
            self.boxes[layer, b].append((x0, y0, x1, y1, self.n))

    def via(self, name, x, y, enc=None):
        lo = VIA_LAYERS[name][0]
        if enc:
            self.enc[lo, x, y] = enc
        if lo == 12:
            self.top[y].append(x)
        else:
            self.vias[lo, x // BIN].append((x, y))

    def at(self, layer, x, y):
        return [b for b in self.boxes.get((layer, x // BIN), ()) if b[0] <= x <= b[2] and b[1] <= y <= b[3]]

    def vias_in(self, lo, r):
        for b in range(r[0] // BIN, r[2] // BIN + 1):
            for x, y in self.vias.get((lo, b), ()):
                if r[0] <= x <= r[2] and r[1] <= y <= r[3]:
                    yield x, y

    def stripe_ok(self, x, y):
        """(x, y) lies on an M12 stripe that has M12-M13 vias (a slid pad's via is off the stripe centre)"""
        if self.centres is None:
            self.centres = sorted(self.rows)
        k = bisect.bisect_left(self.centres, y)
        for yc in self.centres[max(k - 1, 0):k + 1]:
            for x0, y0, x1, y1 in self.rows[yc]:
                if x0 <= x <= x1 and y0 <= y <= y1 and any(x0 <= v <= x1 for v in self.top.get(yc, ())):
                    return True
        return False


def lands(net, lo, x, y, layer):
    """the same-net rectangles of `layer` that the via at (lo, x, y) connects to.  The cut (its centre) must lie in the union of this
    net's metal on the layer; the via's own pad on that layer (tech via box, centred on the cut) is metal too, so it joins every
    same-net rectangle it overlaps with positive area.  Whether the pad overhangs the wire legally is the DRC's question, not this
    connectivity check's.  Not connected: a cut outside all the metal, a pad that only touches a rectangle at an edge or a corner,
    another net's metal (the rectangles are per net).  A via without recorded metal (enc) is the point rule, as before."""
    here = net.at(layer, x, y)
    if not here:
        return []
    e = net.enc.get((lo, x, y))
    if not e or layer not in e:
        return here
    hx, hy = e[layer]
    px0, py0, px1, py1 = x - hx, y - hy, x + hx, y + hy
    out, ids = [], set()
    for bn in range(px0 // BIN, px1 // BIN + 1):
        for r in net.boxes.get((layer, bn), ()):
            if r[4] not in ids and min(r[2], px1) > max(r[0], px0) and min(r[3], py1) > max(r[1], py0):
                ids.add(r[4])
                out.append(r)
    return out


def walk(net, pin):
    """pin = (x0, y0, x1, y1) on M7 -> (True, None) when a path of this net's vias and metal ends on a fed M12 stripe: each via's cut
    lies in this net's metal on both layers it joins and its pad overlaps that metal (see lands).  Otherwise (False, step): the
    first failing step of the walk that got furthest, e.g. 'VIAM11_M12 (5000, 2160): no M12 stripe with M12-M13 vias' """
    start = list(net.vias_in(7, pin))
    if not start:
        return False, "VIA78: no via of this net inside the pin rectangle"
    todo = [(8, x, y, 7, 0) for x, y in start]
    seen = set()
    best = (-1, "")
    while todo:
        layer, x, y, lo, depth = todo.pop()
        name = "VIA%d%d" % (lo, layer) if lo < 9 else "VIAM%d_M%d" % (lo, layer)
        if layer == 12:
            if net.stripe_ok(x, y):
                return True, None
            best = max(best, (depth, "%s (%d, %d): no fed M12 stripe under the cut" % (name, x, y)), key=lambda t: t[0])
            continue
        rects = lands(net, lo, x, y, layer)
        if not rects:
            best = max(best, (depth, "%s (%d, %d): cut not in this net's M%d metal (or its pad overlaps none)" % (name, x, y, layer)), key=lambda t: t[0])
            continue
        up = False
        for b in rects:
            if (layer, b[4]) in seen:
                continue
            seen.add((layer, b[4]))
            vs = list(net.vias_in(layer, b[:4]))
            up = up or bool(vs)
            todo += [(layer + 1, vx, vy, layer, depth + 1) for vx, vy in vs]
        if not up:
            best = max(best, (depth, "M%d metal at %s (%d, %d): no via of this net up from it" % (layer, name, x, y)), key=lambda t: t[0])
    return False, best[1]


def reaches(net, pin):
    return walk(net, pin)[0]


def check(nets, pins):
    """nets {name: Net}; pins [(label, net, rect)] -> list of the pins that are not connected"""
    return [(lab, n, r) for lab, n, r in pins if n not in nets or not reaches(nets[n], r)]


def joined(pins, bad, block_pins, frame):
    """the pins of `bad` that share a block database pin rectangle with a pin outside `bad`.  frame {inst: (master, fn)}
    where fn maps a die rect into the master frame"""
    bad_set = set(bad)                                   # once, not per pin (572,051 pins x set(bad) was the 94 minutes of the real kit2h run)
    ok = [p for p in pins if p not in bad_set]
    by = collections.defaultdict(list)
    for lab, n, r in ok:
        by[lab, n].append(r)
    out = []
    for lab, n, r in bad:
        master, fn = frame.get(lab, (None, None))
        for b in (block_pins.get(master) or {}).get(n, ()):
            def inside(q, b=b, fn=fn):
                q = fn(q)
                return b[0] <= q[0] and b[1] <= q[1] and q[2] <= b[2] and q[3] <= b[3]
            if inside(r) and any(inside(q) for q in by[lab, n]):
                out.append((lab, n, r))
                break
    return out


def inject(nets, pins, n):
    """remove the VIA89 vias inside n connected rectangles' columns (smallest rects first: the jogged ones) -> their keys"""
    cut = []
    for lab, name, r in sorted(pins, key=lambda p: (p[2][3] - p[2][1], p[0], p[2])):
        if len(cut) >= n:
            break
        net = nets.get(name)
        if net is None or not reaches(net, r):
            continue
        gone = list(net.vias_in(8, (r[0] - 200, r[1] - 100, r[2] + 200, r[3] + 100)))
        for x, y in gone:
            net.vias[8, x // BIN].remove((x, y))
        cut.append((lab, name, r))
    return cut


def classify(nets, pins, block_pins, frame, cut):
    """-> (bad, via_block): the pins with no die path of their own that no database pin rectangle excuses, and the ones it excuses.  `cut` = the injected
    disconnects (never excused).  Every membership test is against a set built ONCE (cost len(pins) + len(bad), not their product)"""
    bad = check(nets, pins)
    cut_set = set(cut)
    via_block = [p for p in joined(pins, bad, block_pins, frame) if p not in cut_set]          # an injected disconnect is never excused
    via_set = set(via_block)
    return [p for p in bad if p not in via_set], via_block


def dump_block_pins(env=os.environ):
    import odb
    out = {}
    for path, master in zip(env["BLOCK_DB"].split(","), env["BLOCK_MASTERS"].split(",")):
        db = odb.dbDatabase.create()
        odb.read_db(db, path)
        blk = db.getChip().getBlock()
        u = blk.getDbUnitsPerMicron()
        rec = out[master] = {}
        for t in blk.getBTerms():
            if t.getName() not in ("VDD", "VSS", "VDDPHY"):
                continue
            rec[t.getName()] = [[b.xMin() * 1000 // u, b.yMin() * 1000 // u, b.xMax() * 1000 // u, b.yMax() * 1000 // u]
                                for p in t.getBPins() for b in p.getBoxes() if b.getTechLayer().getName() == "M7"]
    json.dump(out, open(env["OUT"], "w"))
    print("DIE_PG_BLOCK_PINS", {m: {n: len(v) for n, v in r.items()} for m, r in out.items()}, flush=True)
    sys.stdout.flush()
    os._exit(0)


def run(env=os.environ):
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, env["PG_ODB"])
    block = db.getChip().getBlock()
    nets, pins = {}, []
    names = ("VDD", "VSS", "VDDPHY")
    for name in names:
        dbn = block.findNet(name)
        if dbn is None:
            continue
        net = nets[name] = Net()
        for sw in dbn.getSWires():
            for s in sw.getWires():
                if s.isVia():
                    v = s.getTechVia() or s.getBlockVia()
                    if v.getName() in VIA_LAYERS:
                        p = s.getViaXY()
                        enc = {}
                        for bx in (v.getBoxes() if hasattr(v, "getBoxes") else ()):
                            ly = bx.getTechLayer()
                            if ly is not None and ly.getName()[0] == "M":
                                enc[int(ly.getName()[1:])] = (max(-bx.xMin(), bx.xMax()), max(-bx.yMin(), bx.yMax()))
                        net.via(v.getName(), p[0], p[1], enc)
                else:
                    lay = s.getTechLayer().getName()
                    if lay[0] == "M":
                        net.box(int(lay[1:]), s.xMin(), s.yMin(), s.xMax(), s.yMax())
    for inst in block.getInsts():
        if not inst.getMaster().isBlock():
            continue
        for it in inst.getITerms():
            name = it.getMTerm().getName()
            if name not in names:
                continue
            xf = inst.getTransform()
            for mpin in it.getMTerm().getMPins():
                for g in mpin.getGeometry():
                    if g.getTechLayer() is None or g.getTechLayer().getName() != "M7":
                        continue
                    w, h = inst.getMaster().getWidth(), inst.getMaster().getHeight()
                    ox, oy = inst.getLocation()
                    o = inst.getOrient()
                    a, b, c, d = g.xMin(), g.yMin(), g.xMax(), g.yMax()
                    if o in ("MY", "R180"):
                        a, c = w - c, w - a
                    if o in ("MX", "R180"):
                        b, d = h - d, h - b
                    pins.append((inst.getName(), name, (ox + a, oy + b, ox + c, oy + d)))
    block_pins = json.load(open(env["PG_BLOCK_PINS"])) if env.get("PG_BLOCK_PINS") else {}
    frame = {}
    for i in block.getInsts():
        m = i.getMaster()
        if not m.isBlock():
            continue
        (ox, oy), w, h, o = i.getLocation(), m.getWidth(), m.getHeight(), i.getOrient()

        def fn(r, ox=ox, oy=oy, w=w, h=h, o=o):
            a, b, c, d = r[0] - ox, r[1] - oy, r[2] - ox, r[3] - oy
            if o in ("MY", "R180"):
                a, c = w - c, w - a
            if o in ("MX", "R180"):
                b, d = h - d, h - b
            return a, b, c, d
        frame[i.getName()] = (m.getName(), fn)
    cut = inject(nets, pins, int(env.get("PG_INJECT", 0)))
    bad, via_block = classify(nets, pins, block_pins, frame, cut)
    bad_set = set(bad)
    steps = {p: (walk(nets[p[1]], p[2])[1] if p[1] in nets else "net not in the database") for p in bad}          # one walk per failing pin
    first = collections.Counter((st or "").split(" (")[0] for st in steps.values())
    master = {i.getName(): i.getMaster().getName() for i in block.getInsts() if i.getMaster().isBlock()}
    by = collections.Counter(master[p[0]] for p in bad)
    out = dict(schema="opentallas.die_pg_connect_check.v1", pin_rects=len(pins), unconnected=len(bad), by_master=dict(by),
               via_block_pin_metal=len(via_block), injected=len(cut), injected_all_detected=all(c in bad_set for c in cut), examples=[list(p) + [steps[p]] for p in bad[:20]], first_failing_step=dict(first),
               verdict="PASS" if pins and not bad else "FAIL")
    json.dump(out, open(env["OUT"], "w"), indent=1)
    print("DIE_PG_CONNECT", json.dumps({k: v for k, v in out.items() if k != "examples"}), flush=True)
    sys.stdout.flush()
    os._exit(0 if out["verdict"] == "PASS" else 1)


if os.environ.get("BLOCK_DB") and __name__ in ("__main__", "builtins"):
    dump_block_pins()

if os.environ.get("PG_ODB") and __name__ in ("__main__", "builtins"):
    run()
