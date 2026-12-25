#!/usr/bin/env python3
"""pc_clk_check: KV PC hard cores qkd_kvs_pcc (ft_ck_i_1) / qkd_kvs_pcf (ck[0]) have false blanket clock PORT rectangles in the views
the PC builds consumed (KV-PC 12-08, CFG7 class).  For every instance, the routed wire of the clock pin's net must overlap a REAL
pin rectangle (the pin geometry minus the false ones).  No instance, no net or no real rectangle is never a pass.

    openroad -no_init -python -exit pc_clk_check.py      env PCCLK_DB=<6_final.odb> [PCCLK_OUT=<json>]
Prints one line 'PCCLK {json}'; verdict PASS | OPEN | NOT-RUN."""
import json
import os
import sys

FALSE_RECTS = {"qkd_kvs_pcc": ("ft_ck_i_1", {(90060, 63749, 93036, 63803)}),
               "qkd_kvs_pcf": ("ck[0]", {(44700, 132287, 45516, 133777), (44700, 133856, 45516, 135025)})}


def sha256_file(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def hit(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def place(origin, orient, w, h, r):
    """master rectangle -> placed, for the eight DEF orientations; origin = lower-left of the placed instance box"""
    x0, y0, x1, y1 = r
    pts = []
    for x, y in ((x0, y0), (x1, y1)):
        X, Y = {"R0": (x, y), "R180": (w - x, h - y), "MX": (x, h - y), "MY": (w - x, y),
                "R90": (h - y, x), "R270": (y, w - x), "MXR90": (y, x), "MYR90": (h - y, w - x)}[orient]
        pts.append((X + origin[0], Y + origin[1]))
    return (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))


def verdict(rows, instances):
    if not instances or any(r["real_rects"] == 0 for r in rows):
        return "NOT-RUN"
    return "OPEN" if any(not r["reaches_real_pin"] for r in rows) else "PASS"


def check(path):
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, path)
    blk = db.getChip().getBlock()
    wp, ps, itr = odb.dbWirePath(), odb.dbWirePathShape(), odb.dbWirePathItr()
    rows, n = [], 0
    for inst in blk.getInsts():
        m = inst.getMaster()
        if m.getName() not in FALSE_RECTS:
            continue
        pin, false = FALSE_RECTS[m.getName()]
        term = inst.findITerm(pin)
        if term.getNet() is None and pin.startswith("ft_"):      # an unused clock feedthrough of this instance: nothing to reach
            continue
        n += 1
        box = inst.getBBox()
        orient = inst.getOrient()
        orient = orient if isinstance(orient, str) else orient.getString()
        real = []
        for mp in term.getMTerm().getMPins():
            for g in mp.getGeometry():
                r = (g.xMin(), g.yMin(), g.xMax(), g.yMax())
                if g.getTechLayer() and r not in false:
                    real.append((g.getTechLayer().getName(), place((box.xMin(), box.yMin()), orient, m.getWidth(), m.getHeight(), r)))
        net = term.getNet()
        wire = []
        native = net.getWire() if net else None
        if native:
            itr.begin(native)
            while itr.getNextPath(wp):
                while itr.getNextShape(ps):
                    s = ps.shape
                    if s.isVia():
                        v = s.getTechVia() or s.getVia()
                        bs = [b for b in v.getBoxes() if b.getTechLayer()]
                        ox, oy = min(b.xMin() for b in bs), min(b.yMin() for b in bs)
                        wire += [(b.getTechLayer().getName(), (s.xMin() + b.xMin() - ox, s.yMin() + b.yMin() - oy,
                                                              s.xMin() + b.xMax() - ox, s.yMin() + b.yMax() - oy)) for b in bs]
                    elif s.getTechLayer():
                        wire.append((s.getTechLayer().getName(), (s.xMin(), s.yMin(), s.xMax(), s.yMax())))
            # dbWirePathItr skips RECT. The four signed offsets start at the decoder index.
            dec = odb.dbWireDecoder()
            dec.begin(native)
            for _op_index in range(native.length() + 1):
                op = dec.next()
                if op == dec.END_DECODE:
                    break
                if op == dec.RECT:
                    j = dec.getJunctionId()
                    x, y = dec.getPoint()
                    dx0, dy0, dx1, dy1 = (native.getData(j + i) for i in range(4))
                    patch = (x + min(dx0, dx1), y + min(dy0, dy1), x + max(dx0, dx1), y + max(dy0, dy1))
                    wire.append((dec.getLayer().getName(), patch))
            else:
                raise RuntimeError("wire decoder exceeded opcode count")
        rows.append(dict(inst=inst.getName(), master=m.getName(), real_rects=len(real), wire_shapes=len(wire),
                         reaches_real_pin=any(L == L2 and hit(b, r) for L, b in wire for L2, r in real)))
    return dict(schema="opentallas.pc_clk_check.v1", db=path, db_sha256=sha256_file(path), instances=n, open=sum(not r["reaches_real_pin"] for r in rows),
                verdict=verdict(rows, n), rows=rows)


if __name__ == "__main__":
    res = check(os.environ["PCCLK_DB"])
    if os.environ.get("PCCLK_OUT"):
        with open(os.environ["PCCLK_OUT"], "w") as f:
            json.dump(res, f, indent=1)
    # PCCLK-BIND 12-17: the line names the database it judged (full sha256), so a writer binds the verdict to the db itself,
    # never to a header line of the calling script
    print("PCCLK", json.dumps({k: res[k] for k in ("instances", "open", "verdict", "db_sha256")}), json.dumps(res["rows"][:12]),
          flush=True)
    sys.stdout.flush()
    os._exit(0)
