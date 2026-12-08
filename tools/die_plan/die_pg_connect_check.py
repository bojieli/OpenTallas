#!/usr/bin/env python3
"""die_pg_connect_check: independent proof, from the WRITTEN die database, that every block M7 supply pin rectangle
reaches a die M12 stripe that has M12-M13 vias, through die vias and die metal of its own net only.

  PG_ODB=die_pg.odb OUT=check.json openroad -no_init -python -exit die_pg_connect_check.py
  PG_INJECT=N   negative control: first remove one via level (VIA89) of N rectangles' stacks in memory (jogged ones
                first); the check must then report exactly those rectangles and exit 1.
Exit 0 only when every rectangle is connected.  Not checked: connectivity inside the block, IR / EM, DRC."""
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

    def via(self, name, x, y):
        lo = VIA_LAYERS[name][0]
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


def reaches(net, pin):
    """pin = (x0, y0, x1, y1) on M7 -> True when a path of this net's vias and metal ends on a fed M12 stripe"""
    todo = [(8, x, y) for x, y in net.vias_in(7, pin)]
    seen = set()
    while todo:
        layer, x, y = todo.pop()
        if layer == 12:
            if net.stripe_ok(x, y):
                return True
            continue
        for b in net.at(layer, x, y):
            if (layer, b[4]) in seen:
                continue
            seen.add((layer, b[4]))
            todo += [(layer + 1, vx, vy) for vx, vy in net.vias_in(layer, b[:4])]
    return False


def check(nets, pins):
    """nets {name: Net}; pins [(label, net, rect)] -> list of the pins that are not connected"""
    return [(lab, n, r) for lab, n, r in pins if n not in nets or not reaches(nets[n], r)]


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
                        net.via(v.getName(), p[0], p[1])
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
    cut = inject(nets, pins, int(env.get("PG_INJECT", 0)))
    bad = check(nets, pins)
    master = {i.getName(): i.getMaster().getName() for i in block.getInsts() if i.getMaster().isBlock()}
    by = collections.Counter(master[p[0]] for p in bad)
    out = dict(schema="opentallas.die_pg_connect_check.v1", pin_rects=len(pins), unconnected=len(bad), by_master=dict(by),
               injected=len(cut), injected_all_detected=all(c in bad for c in cut), examples=bad[:20],
               verdict="PASS" if pins and not bad else "FAIL")
    json.dump(out, open(env["OUT"], "w"), indent=1)
    print("DIE_PG_CONNECT", json.dumps({k: v for k, v in out.items() if k != "examples"}), flush=True)
    sys.stdout.flush()
    os._exit(0 if out["verdict"] == "PASS" else 1)


if os.environ.get("PG_ODB") and __name__ in ("__main__", "builtins"):
    run()
