"""Net-aware landing check of a routed parent against its macro pins (MDRC-CORES 12-08, COORD R22).

The merged-GDS DRC cannot see it: a parent pad on a core pin merges with the pin shape (no deck marker) and the geometric SHORT check
removes every overlap inside the core's pin-purpose shapes, whatever net the pad belongs to.  Here every parent shape (wire, patch, via,
special wire, block terminal) that overlaps or abuts a pin shape of a macro instance must be on the net bound to that instance pin.

  12-25: with MLC_CORES=folder (<master>.metal.json[.gz] and <master>.ports.json[.gz], written from the counted core databases with
  MLC_METAL / MLC_PORTS) also every parent shape (wires, vias, patches, supply, block terminals) against the cores' own metal (Foreign): "foreign" =
  parent metal on another net of the core, "no_supply" = a core without contact to its supply.  The merged DRC sees neither: metal of one layer merges.
  The cores' metal = wires, vias, patches and pins on M4 to M11.  NOT covered: M1 to M3, and the metal of macros nested inside a core.
  "cores_not_compared" names every core type with a missing file: without metal no foreign check, without ports no check for open pins.
  MLC_SHIFT=dx,dy moves the parent's wires (control: a good parent must then fail), in DATABASE UNITS: 10 is 10 nm at 1,000 per um, 2.5 nm at 4,000.

  openroad -python -exit merged_landing_check.py      env MLC_ODB, MLC_OUT (json); MLC_MUTATE=1 swaps the nets of two landed pins in
                                                      memory (negative control: the result must then be non-zero)
"""
import collections
import gzip
import json
import os

CELL = 2000          # nm bin
PG = ("POWER", "GROUND")


def bins(rect):
    for g in range(rect[0] // CELL, rect[2] // CELL + 1):
        for h in range(rect[1] // CELL, rect[3] // CELL + 1):
            yield g, h


def touch(a, b):
    """overlap or abutment along an edge (a shared corner point is not a connection)"""
    x = min(a[2], b[2]) - max(a[0], b[0])
    y = min(a[3], b[3]) - max(a[1], b[1])
    return x >= 0 and y >= 0 and (x > 0 or y > 0)


def place(rect, orient, x, y, w, h):
    """master-local rect -> block coordinates (x, y = placed lower-left; w, h = unrotated master size)"""
    f = {"R0": lambda a, b: (a, b), "MY": lambda a, b: (w - a, b), "MX": lambda a, b: (a, h - b), "R180": lambda a, b: (w - a, h - b),
         "R90": lambda a, b: (h - b, a), "R270": lambda a, b: (b, w - a), "MXR90": lambda a, b: (b, a),
         "MYR90": lambda a, b: (h - b, w - a)}[orient]
    p, q = f(rect[0], rect[1]), f(rect[2], rect[3])
    return (x + min(p[0], q[0]), y + min(p[1], q[1]), x + max(p[0], q[0]), y + max(p[1], q[1]))


class Landing:
    """pins: (layer, rect, inst, pin, net or None, pin use).  feed() every parent shape; bad holds the wrong-net contacts."""

    def __init__(self, pins, real=()):
        self.pins, self.index = list(pins), collections.defaultdict(list)
        for k, p in enumerate(self.pins):
            for b in bins(p[1]):
                self.index[(p[0],) + b].append(k)
        self.bad, self.landed = {}, set()
        # real = the pin metal of the core DATABASE (not of the view): (layer, rect, inst, pin, net).  A view can offer a pin shape
        # with no core metal under it (ot_s81_cfg7_seq_bfp clk[0]): a wire ending there passes every deck and leaves the pin open
        self.real, self.real_index, self.wired, self.reached = list(real), collections.defaultdict(list), set(), set()
        for k, p in enumerate(self.real):
            for b in bins(p[1]):
                self.real_index[(p[4], p[0]) + b].append(k)       # by net: a bin holds thousands of core-internal shapes

    def feed(self, layer, rect, net, net_use, wire=True):
        if wire and net_use not in PG:
            self.wired.add(net)
        for b in bins(rect):
            for k in self.real_index.get((net, layer) + b, ()):
                _, pr, inst, pin, _ = self.real[k]
                if touch(pr, rect):
                    self.reached.add((inst, pin))
        for b in bins(rect):
            for k in self.index.get((layer,) + b, ()):
                _, pr, inst, pin, want, use = self.pins[k]
                if not touch(pr, rect):
                    continue
                if want == net and want is not None:
                    self.landed.add(k)
                    continue
                if want is None and use in PG and net_use == use:      # a PG pin without an explicit binding takes its own supply
                    self.landed.add(k)
                    continue
                self.bad[(inst, pin, net)] = dict(inst=inst, pin=pin, pin_net=want, parent_net=net, layer=layer, shape=list(rect))

    def opens(self):
        """routed signal nets that never touch the real metal of a macro pin they are bound to (abutting real pins count)"""
        reached = set(self.reached)
        for k, (layer, rc, inst, pin, net) in enumerate(self.real):
            if (inst, pin) in reached:
                continue
            for b in bins(rc):
                for j in self.real_index.get((net, layer) + b, ()):
                    o = self.real[j]
                    if o[2] != inst and touch(o[1], rc):
                        reached.add((inst, pin))
        out = {}
        for layer, rc, inst, pin, net in self.real:
            if net in self.wired and (inst, pin) not in reached:
                out[(inst, pin)] = dict(inst=inst, pin=pin, net=net, layer=layer, real=list(rc))
        return list(out.values())

    def result(self):
        opens = self.opens()
        return dict(schema="opentallas.macro_landing.v2", pins=len(self.pins), landed_pin_shapes=len(self.landed),
                    violations=len(self.bad),
                    examples=[dict(e, pin_net_wired=e["pin_net"] in self.wired) for e in self.bad.values()],
                    real_pins_checked=len({(r[2], r[3]) for r in self.real}), opens=len(opens), open_examples=opens)


INVERSE = {"R90": "R270", "R270": "R90"}


class Foreign:
    """12-25 COORD (S81 column 1388603f59c8: 21 parent wires sat on the metal of ANOTHER net of the core): every parent shape over a core against ALL routed
    metal of the core database, not only against the pins its view shows.
      cores  {master: core_metal() of its database}     insts [(name, master, orient, x, y, w, h, {core pin: parent net})]
    contacts: a parent shape on core metal that is neither a pin bound to the same net nor the same supply.  supply: per instance and POWER / GROUND the number
    of parent supply shapes on the core's own metal of that supply (0 = the core has no such supply, sle_ctl e27a4a4b9636)."""

    def __init__(self, cores, insts, no_ports=()):
        self.core, self.insts, self.at = {}, list(insts), collections.defaultdict(list)
        for m, d in cores.items():
            ix, sh = collections.defaultdict(list), []
            for layer, a, b, c, e, k in d["metal"]:
                for g in bins((a, b, c, e)):
                    ix[(layer,) + g].append(len(sh))
                sh.append((a, b, c, e, k))
            self.core[m] = ix, sh, d["nets"]
        self.layers = {k[0] for ix, _sh, _n in self.core.values() for k in ix}
        self.big = 20 * CELL
        for i, (_n, m, o, x, y, w, h, _b) in enumerate(self.insts):
            if m in self.core:
                w, h = (h, w) if "90" in o or "270" in o else (w, h)
                for g in range(x // self.big, (x + w) // self.big + 1):
                    for k in range(y // self.big, (y + h) // self.big + 1):
                        self.at[g, k].append((i, x, y, x + w, y + h))
        self.contacts, self.supply = {}, {(n, u): 0 for n, m, *_r in self.insts if m in self.core for u in PG}
        self.not_compared = collections.Counter(m for _n, m, *_r in self.insts if m not in self.core or m in no_ports)      # no_ports: open pins were not judged

    def feed(self, layer, rect, net, net_use):
        if layer not in self.layers:
            return                                                              # the cell rows' M1 / M2 are most shapes of a parent
        near = {q for g in range(rect[0] // self.big, rect[2] // self.big + 1) for k in range(rect[1] // self.big, rect[3] // self.big + 1)
                for q in self.at.get((g, k), ())}
        for i, x0, y0, x1, y1 in near:
            c = max(rect[0], x0) - x0, max(rect[1], y0) - y0, min(rect[2], x1) - x0, min(rect[3], y1) - y0
            if c[0] >= c[2] or c[1] >= c[3]:
                continue                                                        # beside the core: an abutted wire meets only pins, Landing judges those
            name, m, o, _x, _y, _w, _h, bound = self.insts[i]
            q = place(c, INVERSE.get(o, o), 0, 0, x1 - x0, y1 - y0)
            ix, sh, nets = self.core[m]
            for k in {k for g in bins(q) for k in ix.get((layer,) + g, ())}:
                if not touch(sh[k], q):
                    continue
                cnet, use, ports = nets[sh[k][4]]
                if use in PG:
                    if use == net_use:
                        self.supply[name, use] += 1
                        continue
                elif any(bound.get(p) == net for p in ports):
                    continue
                self.contacts.setdefault((name, net, cnet), dict(inst=name, shapes=0, master=m, parent_net=net, parent_use=net_use, core_net=cnet, core_use=use,
                                                                 core_pins=ports, layer=layer, shape=list(rect)))["shapes"] += 1

    def result(self, wired=()):
        out = []
        for e in self.contacts.values():
            b = next(i[7] for i in self.insts if i[0] == e["inst"])
            nets = [b[p] for p in e["core_pins"] if b.get(p)]
            out.append(dict(e, pin_net_wired=not nets or any(n in wired for n in nets)))    # False: the pin's new net has no wire yet (hold pad before the route)
        return dict(foreign=len(out), foreign_pending=sum(1 for e in out if not e["pin_net_wired"]), foreign_examples=out,
                    no_supply=[list(k) for k, v in sorted(self.supply.items()) if not v], supply_landings={f"{n} {u}": v for (n, u), v in sorted(self.supply.items())},
                    cores_not_compared=dict(self.not_compared))


def wire_patches(odb, wire):
    """(tech layer, x0, y0, x1, y1) of every DEF `RECT` patch of a routed wire.  dbWirePathItr never returns these (only segments
    and vias), so every reader of wire metal must add them here (S81-COLMERGE-R2 12-15: a parent M4 that lands only on the core's
    `NEW M4 ( 34860 8508 ) RECT ( 0 -12 61 12 )` patch of qbank d_r1[11] was reported open in 17 columns)."""
    D = odb.dbWireDecoder
    dec, pt = D(), None
    dec.begin(wire)
    while True:
        op = dec.next()
        if op == D.END_DECODE:
            return
        if op == D.POINT:
            pt = dec.getPoint()
        elif op == D.POINT_EXT:
            pt = dec.getPoint_ext()[:2]
        elif op == D.RECT and pt is not None:
            j = dec.getJunctionId()
            a, b, c, d = (wire.getData(j + i) for i in range(4))
            x, y = pt[0], pt[1]
            yield dec.getLayer(), x + min(a, c), y + min(b, d), x + max(a, c), y + max(b, d)


def port_metal(odb, blk):
    """{port: [[layer, x0, y0, x1, y1] dbu from the die lower left]}: ALL metal of the net behind each signal block terminal of a core.
    The bterm rectangle alone is not the pin: an exact view also offers the internal wire of that net, and a parent landing there is
    connected (counting only bterm rectangles reported 1153 false opens on one column).  The wire's RECT patches count too
    (wire_patches)."""
    die = blk.getDieArea()
    x0, y0 = die.xMin(), die.yMin()
    pitr, path, ps = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    out = {}
    for bt in blk.getBTerms():
        n = bt.getNet()
        if n is None or bt.getSigType() in PG:
            continue
        got = []

        def add(layer, a, b, c, d):
            if layer is not None and layer.getName().startswith("M"):
                got.append([layer.getName(), a - x0, b - y0, c - x0, d - y0])
        for bp in bt.getBPins():
            for b in bp.getBoxes():
                add(b.getTechLayer(), b.xMin(), b.yMin(), b.xMax(), b.yMax())
        w = n.getWire()
        if w is not None:
            pitr.begin(w)
            while pitr.getNextPath(path):
                while pitr.getNextShape(ps):
                    s = ps.shape
                    if s.isVia():
                        via = s.getTechVia() or s.getVia()
                        x, y = s.getViaXY()
                        for b in via.getBoxes():
                            add(b.getTechLayer(), x + b.xMin(), y + b.yMin(), x + b.xMax(), y + b.yMax())
                    else:
                        add(s.getTechLayer(), s.xMin(), s.yMin(), s.xMax(), s.yMax())
            for layer, a, b, c, d in wire_patches(odb, w):
                add(layer, a, b, c, d)
        out[bt.getName()] = got
    return out


def core_metal(odb, blk, layers=("M4", "M5", "M6", "M7", "M8", "M9", "M10", "M11")):
    """{nets: [[name, use, [ports]]], metal: [[layer, x0, y0, x1, y1, net index]]} dbu from the die lower left: all pins and wires of all nets of a core database"""
    die = blk.getDieArea()
    x0, y0 = die.xMin(), die.yMin()
    pitr, path, ps = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    nets, metal = [], []
    for n in blk.getNets():
        k, had = len(nets), len(metal)

        def add(layer, a, b, c, d):
            if layer is not None and layer.getName() in layers:
                metal.append([layer.getName(), a - x0, b - y0, c - x0, d - y0, k])

        def via(v, xy):
            for b in v.getBoxes() if v is not None else ():
                add(b.getTechLayer(), xy[0] + b.xMin(), xy[1] + b.yMin(), xy[0] + b.xMax(), xy[1] + b.yMax())
        for bt in n.getBTerms():
            for bp in bt.getBPins():
                for b in bp.getBoxes():
                    add(b.getTechLayer(), b.xMin(), b.yMin(), b.xMax(), b.yMax())
        for sw in n.getSWires():
            for s in sw.getWires():
                if s.isVia():
                    via(s.getTechVia() or s.getBlockVia(), s.getViaXY())
                else:
                    add(s.getTechLayer(), s.xMin(), s.yMin(), s.xMax(), s.yMax())
        w = n.getWire()
        if w is not None:
            pitr.begin(w)
            while pitr.getNextPath(path):
                while pitr.getNextShape(ps):
                    s = ps.shape
                    if s.isVia():
                        via(s.getTechVia() or s.getVia(), s.getViaXY())
                    else:
                        add(s.getTechLayer(), s.xMin(), s.yMin(), s.xMax(), s.yMax())
            for layer, a, b, c, d in wire_patches(odb, w):
                add(layer, a, b, c, d)
        if len(metal) > had:
            nets.append([n.getName(), str(n.getSigType()), [bt.getName() for bt in n.getBTerms()]])
    return dict(nets=nets, metal=metal)


def terminal_shapes(net):
    """(tech layer, rect) of every block terminal of a parent net"""
    for bt in net.getBTerms():
        for bp in bt.getBPins():
            for b in bp.getBoxes():
                yield b.getTechLayer(), (b.xMin(), b.yMin(), b.xMax(), b.yMax())


def feed_terminals(net, use, lname, chk, over=None):
    """the block terminals of a parent net into both checks; a terminal is no wire: it doesn't make its net 'wired'"""
    for layer, rc in terminal_shapes(net):
        chk.feed(lname(layer), rc, net.getName(), use, wire=False)
        if over is not None:
            over.feed(lname(layer), rc, net.getName(), use)


def read_core(folder, master, kind):
    """<master>.<kind>.json or .json.gz of the folder, kind = metal (MLC_METAL) or ports (MLC_PORTS) of the counted core database; None = not there"""
    for f, op in ((os.path.join(folder, f"{master}.{kind}.json"), open), (os.path.join(folder, f"{master}.{kind}.json.gz"), gzip.open)):
        if os.path.isfile(f):
            with op(f, "rt") as fh:
                return json.load(fh)
    return None


def foreign_check(folder, insts, ports):
    """Foreign over the metal files of `folder`; ports = {master: its pin metal} as read for the check of open pins"""
    cm = {m: read_core(folder, m, "metal") for m in {i[1] for i in insts}}
    return Foreign({m: d for m, d in cm.items() if d is not None}, insts, no_ports=set(cm) - set(ports))


def main():
    import odb
    db = odb.dbDatabase.create()
    r = odb.read_db(db, os.environ["MLC_ODB"])
    db = r if r is not None and hasattr(r, "getChip") else db
    blk = db.getChip().getBlock()
    if os.environ.get("MLC_PORTS"):                    # dump a core's port metal (input of MLC_REAL)
        with open(os.environ["MLC_PORTS"], "w") as fh:
            json.dump(port_metal(odb, blk), fh)
        if os.environ.get("MLC_METAL"):                # all metal of the core (input of MLC_CORES)
            with open(os.environ["MLC_METAL"], "w") as fh:
                json.dump(core_metal(odb, blk), fh)
        return
    names = {}

    def lname(layer):
        if layer is None:
            return ""
        k = layer.getId()
        if k not in names:
            names[k] = layer.getName()
        return names[k]

    pins, real, insts = [], [], []
    metal = {}
    only = os.environ.get("MLC_ONLY")                  # one core type only (the same parent against another build of that core)
    if os.environ.get("MLC_REAL"):
        with open(os.environ["MLC_REAL"]) as fh:
            metal = json.load(fh)                      # {master: {pin: [[layer, x0, y0, x1, y1] nm from the core's lower left]}}
    if os.environ.get("MLC_CORES"):
        for m in {i.getMaster().getName() for i in blk.getInsts() if i.getMaster().isBlock() and only in (None, "", i.getMaster().getName())} - set(metal):
            got = read_core(os.environ["MLC_CORES"], m, "ports")
            if got is not None:
                metal[m] = got
    for inst in blk.getInsts():
        m = inst.getMaster()
        if not m.isBlock() or only not in (None, "", m.getName()):
            continue
        orient, (x, y), (ox, oy) = str(inst.getOrient()), inst.getLocation(), m.getOrigin()
        w, h = m.getWidth(), m.getHeight()
        insts.append((inst.getName(), m.getName(), orient, x, y, w, h, {it.getMTerm().getName(): it.getNet().getName() for it in inst.getITerms() if it.getNet() is not None}))
        for it in inst.getITerms():
            mt, net = it.getMTerm(), it.getNet()
            use = mt.getSigType()
            if net is not None and use not in PG:
                for layer, a, b, c, d in metal.get(m.getName(), {}).get(mt.getName(), ()):
                    real.append((layer, place((a, b, c, d), orient, x, y, w, h), inst.getName(), mt.getName(), net.getName()))
            for mp in mt.getMPins():
                for box in mp.getGeometry():
                    if box.isVia() or box.getTechLayer() is None:
                        continue
                    rc = place((box.xMin() + ox, box.yMin() + oy, box.xMax() + ox, box.yMax() + oy), orient, x, y, w, h)
                    pins.append((lname(box.getTechLayer()), rc, inst.getName(), mt.getName(),
                                 net.getName() if net is not None else None, use))
    if os.environ.get("MLC_MUTATE") == "1":
        # negative control: give two different signal pins each other's net
        sig = [i for i, p in enumerate(pins) if p[5] not in PG and p[4] is not None]
        a = sig[0]
        b = next(i for i in sig if pins[i][4] != pins[a][4])
        na, nb = pins[a][4], pins[b][4]
        pins[a] = pins[a][:4] + (nb,) + pins[a][5:]
        pins[b] = pins[b][:4] + (na,) + pins[b][5:]
    chk = Landing(pins, real)
    used = {p[0] for p in pins} | {p[0] for p in real}
    shift = [int(v) for v in os.environ.get("MLC_SHIFT", "0,0").split(",")]      # control: every parent wire moved by this many dbu
    over = None
    if os.environ.get("MLC_CORES"):                    # folder of read_core(): the counted core databases
        over = foreign_check(os.environ["MLC_CORES"], insts, metal)

    def feed(layer, rc, net, use):
        rc = rc[0] + shift[0], rc[1] + shift[1], rc[2] + shift[0], rc[3] + shift[1]
        if layer in used:
            chk.feed(layer, rc, net, use)
        elif use not in PG:
            chk.wired.add(net)
        if over is not None:
            over.feed(layer, rc, net, use)
    vcache = {}

    def via_rects(via, tag):
        if via is None:
            return []
        key = tag, via.getId()
        if key not in vcache:
            vcache[key] = [(lname(s.getTechLayer()), s.xMin(), s.yMin(), s.xMax(), s.yMax()) for s in via.getBoxes()]
        return vcache[key]

    pitr, path, pshape = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    for n in blk.getNets():
        net, use = n.getName(), n.getSigType()
        feed_terminals(n, use, lname, chk, over)
        for sw in n.getSWires():
            for s in sw.getWires():
                if s.isVia():
                    via, tag = s.getTechVia(), "tech"
                    if via is None:
                        via, tag = s.getBlockVia(), "block"
                    x, y = s.getViaXY()
                    for layer, a, b, c, d in via_rects(via, tag):
                        feed(layer, (x + a, y + b, x + c, y + d), net, use)
                else:
                    feed(lname(s.getTechLayer()), (s.xMin(), s.yMin(), s.xMax(), s.yMax()), net, use)
        w = n.getWire()
        if w is None:
            continue
        pitr.begin(w)
        while pitr.getNextPath(path):
            while pitr.getNextShape(pshape):
                s = pshape.shape
                if s.isVia():
                    via, tag = s.getTechVia(), "tech"
                    if via is None:
                        via, tag = s.getVia(), "block"
                    x, y = s.getViaXY()
                    for layer, a, b, c, d in via_rects(via, tag):
                        feed(layer, (x + a, y + b, x + c, y + d), net, use)
                else:
                    feed(lname(s.getTechLayer()), (s.xMin(), s.yMin(), s.xMax(), s.yMax()), net, use)
        for layer, a, b, c, d in wire_patches(odb, w):
            feed(lname(layer), (a, b, c, d), net, use)
    out = chk.result()
    if over is not None:
        out.update(over.result(chk.wired))
    out["masters"] = {i[0]: i[1] for i in insts}
    with open(os.environ["MLC_OUT"], "w") as fh:
        json.dump(out, fh, indent=1)
    print("MACRO_LANDING", json.dumps({k: out[k] for k in ("pins", "landed_pin_shapes", "violations", "real_pins_checked", "opens")}
                                      | ({k: out[k] for k in ("foreign", "foreign_pending", "no_supply", "cores_not_compared")} if over is not None else {})))


if os.environ.get("MLC_ODB"):
    main()
