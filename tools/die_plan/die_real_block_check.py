#!/usr/bin/env python3
"""die_real_block_check: check a stitched die database against the REAL routed block databases (never the abstracts).

HEAD-BLOCKRAIL 12-07 (tool on main: TOOL-DIEPG).  The abstracts of a stitched die can disagree with the routed blocks (HEAD:
VDD/VSS M7 swapped on every master), so shorts and PSM computed on the die database alone prove nothing about the merged die.
See README.md, "Real-block die check".

OpenROAD-python entry (openroad -no_init -python -exit die_real_block_check.py), configured by environment:
  DIE_ODB      die database
  MANIFEST     JSON {"masters": {die master name: {"odb": path, "sha256": hex}}}
  OUT          result JSON (schema opentallas.die_real_block_check.v1)
  PHYSICAL_TIE_LEDGER  optional applied strap_tie.py plan for exact permitted supply-via contacts
  RESERVE_DIR  optional: reserve_<master>.tsv (column "instance") = block filler/decap instances removed under die cells
  RULE         strict (default): a die cell over block signal M1, M2 or M3 fails.  m1m2: M1 / M2 fail.  m1only: only M1
               fails; M2/M3 over the
               body is counted (cell_detail) and left to the reroute on real abstracts to prove pin access.
  MASTERS      optional comma list: check only these masters (partial result; combine with "merge")
Plain python:  die_real_block_check.py merge OUT.json PART.json...
Fails closed: anything that cannot be checked is a failure.  Overlap means positive area; spacing rules are not checked.
"""
import array
import bisect
import collections
import hashlib
import json
import os
import sys
import time

SCHEMA = "opentallas.die_real_block_check.v1"
BIN = 2000
ORIENTS = ("R0", "MY", "MX", "R180")
MAX_EXAMPLES = 10


# ---------------------------------------------------------------- pure geometry
def overlaps(a, b):
    """positive-area overlap of (x0, y0, x1, y1)"""
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def contains(outer, inner):
    return outer[0] <= inner[0] and outer[1] <= inner[1] and outer[2] >= inner[2] and outer[3] >= inner[3]


def flip(orient, w, h, r):
    """mirror a rect inside a w x h frame (its own inverse); only the four non-rotating orientations"""
    if orient not in ORIENTS:
        raise ValueError("unsupported orientation %s" % orient)
    a, b, c, d = r
    if orient in ("MY", "R180"):
        a, c = w - c, w - a
    if orient in ("MX", "R180"):
        b, d = h - d, h - b
    return (a, b, c, d)


def to_master(inst_box, orient, w, h, r):
    """die rect -> block frame of the instance whose die bbox is inst_box"""
    x, y = inst_box[0], inst_box[1]
    return flip(orient, w, h, (r[0] - x, r[1] - y, r[2] - x, r[3] - y))


def to_die(inst_box, orient, w, h, r):
    q = flip(orient, w, h, r)
    return (q[0] + inst_box[0], q[1] + inst_box[1], q[2] + inst_box[0], q[3] + inst_box[1])


def covered_fraction(rect, shapes):
    """fraction of rect's area covered by the union of shapes"""
    xs = sorted({rect[0], rect[2]} | {min(max(v, rect[0]), rect[2]) for s in shapes for v in (s[0], s[2])})
    area = 0
    for a, b in zip(xs, xs[1:]):
        iv = sorted((max(s[1], rect[1]), min(s[3], rect[3])) for s in shapes if s[0] <= a and s[2] >= b)
        y = rect[1]
        for c, d in iv:
            c = max(c, y)
            if d > c:
                area += (b - a) * (d - c)
                y = d
    return area / float((rect[2] - rect[0]) * (rect[3] - rect[1]))


def bins(r, size=BIN):
    for x in range(r[0] // size, (r[2] - 1) // size + 1):
        for y in range(r[1] // size, (r[3] - 1) // size + 1):
            yield (x, y)


class Index:
    """rect spatial hash; query returns ids of rects overlapping with positive area"""

    def __init__(self, size=BIN):
        self.size, self.h, self.rects = size, {}, []

    def add(self, r):
        i = len(self.rects)
        self.rects.append(r)
        for k in bins(r, self.size):
            self.h.setdefault(k, []).append(i)
        return i

    def query(self, r):
        out = set()
        x0, x1 = r[0] // self.size, (r[2] - 1) // self.size
        y0, y1 = r[1] // self.size, (r[3] - 1) // self.size
        if (x1 - x0 + 1) * (y1 - y0 + 1) > len(self.h):
            keys = [k for k in self.h if x0 <= k[0] <= x1 and y0 <= k[1] <= y1]
        else:
            keys = [(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)]
        for k in keys:
            for i in self.h.get(k, ()):
                if overlaps(self.rects[i], r):
                    out.add(i)
        return out


def components(layers, rects, links, bx=4000, by=500):
    """connected components of one net's metal: same layer touching or overlapping rects join; equal link id >= 0
    (one via instance) joins.  layers: int per shape, rects: flat x0,y0,x1,y1 array, links: int per shape."""
    n = len(layers)
    par = array.array("i", range(n))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a

    def join(a, b):
        a, b = find(a), find(b)
        if a != b:
            par[a] = b

    first = {}
    for i, k in enumerate(links):
        if k >= 0:
            if k in first:
                join(i, first[k])
            else:
                first[k] = i
    del first
    for layer in sorted(set(layers)):
        vertical = layer % 2 == 1 and layer >= 3
        sx, sy = (by, bx) if vertical else (bx, by)
        h = {}
        for i in range(n):
            if layers[i] != layer:
                continue
            x0, y0, x1, y1 = rects[4 * i:4 * i + 4]
            for x in range(x0 // sx, x1 // sx + 1):
                for y in range(y0 // sy, y1 // sy + 1):
                    h.setdefault((x, y), []).append(i)
        for ids in h.values():
            ids.sort(key=lambda i: rects[4 * i])
            for p, i in enumerate(ids):
                x1, y0, y1 = rects[4 * i + 2], rects[4 * i + 1], rects[4 * i + 3]
                for j in ids[p + 1:]:
                    if rects[4 * j] > x1:
                        break
                    if rects[4 * j + 1] <= y1 and y0 <= rects[4 * j + 3]:
                        join(i, j)
    return array.array("i", (find(i) for i in range(n)))


def alias_scalar_pins(die_names, block_pins):
    """a routed block names a 1-bit port x[0] where the die view says x (die_trial.scalar_view_pins): rename the block
    entry to the die name when the block has neither x nor x[1] and the die does not use x[0] itself -> renamed count"""
    n = 0
    for name in die_names:
        bit = name + "[0]"
        if name not in block_pins and bit in block_pins and name + "[1]" not in block_pins and bit not in die_names:
            block_pins[name] = block_pins.pop(bit)
            n += 1
    return n


def compare_pins(die_pins, block_pins):
    """die_pins / block_pins: {name: [(layer, x0, y0, x1, y1)]} of SIGNAL pins"""
    c = collections.Counter()
    for name, shapes in die_pins.items():
        if name not in block_pins:
            c["missing_in_block"] += 1
            continue
        real_shapes = set(block_pins[name])
        if not shapes or not real_shapes:
            c["missing_geometry"] += 1
        elif set(shapes) <= real_shapes:
            c["exact"] += 1
        else:
            matched = [any(s[0] == t[0] and overlaps(s[1:], t[1:]) for t in real_shapes) for s in shapes]
            if all(matched):
                c["overlap"] += 1
            elif any(matched):
                c["partly_matched"] += 1
            else:
                c["moved"] += 1
    c["extra_in_block_not_gated"] = sum(1 for n in block_pins if n not in die_pins)
    return dict(c)


def classify_landing(rect, net, metal):
    """metal: [(rect, net)] of the block metal on the landing layer overlapping rect"""
    if any(n != net for _, n in metal):
        return "other_net"
    same = [r for r, n in metal if n == net]
    if not same:
        return "no_block_metal"
    return "same_net" if covered_fraction(rect, same) > 0.999999 else "partly_on_same_net"


def rail_status(pin_rect, net, pg):
    """pg: [(rect, net, in_main_component)] of block supply metal on the pin's layer"""
    hit = [(r, n, m) for r, n, m in pg if overlaps(r, pin_rect)]
    if any(n != net for _, n, _ in hit):
        return "other_net"
    good = [r for r, n, m in hit if m]
    if not hit:
        return "no_rail"
    if not good:
        return "floating_rail"
    return "ok" if covered_fraction(pin_rect, good) > 0.999999 else "partial_rail"


def read_reserve(path):
    out = set()
    with open(path) as f:
        head = f.readline().rstrip("\n").split("\t")
        col = head.index("instance")
        for line in f:
            if line.strip():
                out.add(line.rstrip("\n").split("\t")[col])
    return out


# m1m2: for die cells whose own metal is M1 only (CKINVDCx16), block M3 over the body is routing over a cell; the die
# via columns are checked by die_shape_on_other_block_net.  Opt-in; M3 hits stay counted in cell_detail.
RULES = {"strict": ("M1", "M2", "M3"), "column": ("M1", "M2"), "m1m2": ("M1", "M2"), "m1only": ("M1",)}
# rule "column" (COORD 12-08, the die-side gate): M1 / M2 clear over the die cell body AND, above every signal pin of the
# cell, a COL_W x COL_H via column centred on the pin that is clear of block metal and vias on every block layer from M2
# up; two pins may not share a column.
COL_W, COL_H = 162, 180


def column_candidates(rects, hits):
    """clear columns (x0, y0, x1, y1) whose centre lies on the pin, in search order"""
    for x0, y0, x1, y1 in rects:
        xs = list(range(x0, x1 + 1, 27)) + [(x0 + x1) // 2]
        ys = list(range(y0, y1 + 1, 45)) + [(y0 + y1) // 2]
        for cy in ys:
            for cx in xs:
                w = (cx - COL_W // 2, cy - COL_H // 2, cx + COL_W // 2, cy + COL_H // 2)
                if not any(overlaps(w, h) for h in hits):
                    yield w


def column_for(rects, hits, taken=()):
    """rects: the pin's shapes; hits: block shapes near them (any layer >= 2); taken: columns of other pins ->
    the first clear column not shared with them, else None"""
    return next((w for w in column_candidates(rects, hits) if not any(overlaps(w, t) for t in taken)), None)


def columns_exist(pins, taken=()):
    """pins: [(rects, hits)] of one cell -> True when SOME choice gives every pin its own clear column (a first choice
    for one pin must not fail the cell when another choice leaves room for the next)"""
    if not pins:
        return True
    rects, hits = pins[0]
    tried = []
    for w in column_candidates(rects, hits):
        if any(overlaps(w, t) for t in taken) or w in tried:
            continue
        tried.append(w)
        if columns_exist(pins[1:], list(taken) + [w]):
            return True
    return False


def signal_violation(layers, rule):
    """layers: block signal metal found over a die cell body"""
    if rule not in RULES:
        raise ValueError("unknown rule %r" % rule)
    return bool(set(layers) & set(RULES[rule]))


class LayerNames(dict):
    """routing level -> name, taken from the block's tech.  A die has more layers than an older block tech: those
    levels are named M<level> (a level is the metal number on ASAP7 and on the added stacks), never a KeyError."""

    def __missing__(self, level):
        return "M%d" % level


def is_fill(cell):
    return cell.upper().startswith(("FILL", "DECAP"))


# counters that must be zero for PASS, per master
GATES = ("no_real_database", "outline_mismatch", "signal_pin_mismatch", "via_other_net", "via_no_block_metal",
         "via_partly_on_same_net", "instances_without_supply_landing", "cell_overlaps_unreserved_instance",
         "cell_over_block_signal", "cell_column_blocked", "cell_rail_bad", "reserve_entry_not_fill", "reserve_entry_unknown",
         "die_shape_on_other_block_net")


def verdict(masters, die_level):
    reasons = []
    for m, r in sorted(masters.items()):
        for g in GATES:
            if r.get("fail", {}).get(g):
                reasons.append("%s:%s=%d" % (m, g, r["fail"][g]))
    for k, v in sorted(die_level.items()):
        if v:
            reasons.append("die:%s=%d" % (k, v))
    if not masters:
        reasons.append("die:no_masters_checked=1")
    return ("FAIL" if reasons else "PASS"), reasons


def merge(parts):
    out = None
    for p in parts:
        if out is None:
            out = dict(p, masters=dict(p["masters"]))
            continue
        if p["die"]["sha256"] != out["die"]["sha256"] or p["schema"] != out["schema"] or p["rule"] != out["rule"]:
            raise ValueError("parts are not of the same die database and rule")
        if p.get("physical_tie_ledger_sha256") != out.get("physical_tie_ledger_sha256"):
            raise ValueError("parts use different physical strap ledgers")
        if set(p["masters"]) & set(out["masters"]):
            raise ValueError("master checked twice")
        out["masters"].update(p["masters"])
    missing = sorted(set(out["die"]["block_masters"]) - set(out["masters"]))
    die_level = dict(out["die_level"], masters_not_checked=len(missing))
    out["masters_not_checked"] = missing
    out["verdict"], out["reasons"] = verdict(out["masters"], die_level)
    out["die_level"] = die_level
    out["totals"] = totals(out["masters"])
    return out


def totals(masters):
    t = collections.Counter()
    by_layer = collections.Counter()
    for r in masters.values():
        t.update(r.get("fail", {}))
        by_layer.update(r.get("die_shape_on_other_block_net_by_kind_layer", {}))
    return {"fail": dict(t), "die_shape_on_other_block_net_by_kind_layer": dict(by_layer)}


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


# ---------------------------------------------------------------- OpenDB side
def log(*a):
    print("DRBC %6.0fs" % (time.time() - log.t0), *a, flush=True)


log.t0 = time.time()


def box(b):
    return (b.xMin(), b.yMin(), b.xMax(), b.yMax())


def routing(layer):
    return layer is not None and layer.getType() == "ROUTING"


class Vias:
    def __init__(self):
        self.d = {}

    def boxes(self, via):
        n = via.getName()
        if n not in self.d:
            self.d[n] = [(b.getTechLayer().getName(), b.getTechLayer().getRoutingLevel(), box(b))
                         for b in via.getBoxes() if routing(b.getTechLayer())]
        return self.d[n]


def physical_strap_vias(payload, connections):
    """Index unambiguous applied strap claims by the exact native via identity."""
    import strap_tie

    if payload.get("schema") != "opentallas.strap_tie.v1" or not isinstance(payload.get("ties"), list):
        raise ValueError("PHYSICAL_TIE_LEDGER must be a strap_tie.v1 ledger")
    claims = collections.defaultdict(set)
    for row in payload["ties"]:
        host, pin, supply = row["inst"], row["pin"], row["net"]
        if supply not in ("VDD", "VSS") or not strap_tie.STRAP.fullmatch(pin):
            raise ValueError(f"invalid physical strap identity: {host}/{pin} on {supply}")
        pins = connections.get(host, {})
        names = [name for name in strap_tie.die_pin_names(pin) if name in pins]
        for shape in row["shapes"]:
            if shape[0] != "VIA":
                continue
            _, via, x, y = shape
            key = (supply, (via, x, y))
            claim = (host, pin) if len(names) == 1 and pins[names[0]] == supply else None
            claims[key].add(claim)
    return {key: next(iter(owners)) for key, owners in claims.items() if len(owners) == 1 and None not in owners}


def strap_contact_net(contact, supply, named_nets, connections):
    """Resolve the exact lower BTerm to one net with no conflicting die connection."""
    import strap_tie

    if contact is None:
        return None
    host, pin = contact
    pins = connections[host]
    variants = set(strap_tie.die_pin_names(pin))
    variants.update(name + "[0]" for name in tuple(variants) if "[" not in name)
    lower_terms = [name for name in variants if named_nets.get(name)]
    if len(lower_terms) != 1:
        return None
    net = named_nets[lower_terms[0]]
    for port, die_net in pins.items():
        if die_net != supply and any(named_nets.get(name) == net for name in strap_tie.die_pin_names(port)):
            return None
    return net


def swire_shapes(net, vias):
    """(level, rect, via id or -1, is lowest layer, exact via name/x/y or None)"""
    vid = 0
    for sw in net.getSWires():
        for s in sw.getWires():
            if s.isVia():
                v = s.getTechVia() or s.getBlockVia()
                px, py = s.getViaXY()
                b = vias.boxes(v)
                low = min(l for _, l, _ in b)
                via_site = (v.getName(), px, py)
                for _, l, r in b:
                    yield l, (px + r[0], py + r[1], px + r[2], py + r[3]), vid, l == low, via_site
                vid += 1
            else:
                layer = s.getTechLayer()
                if routing(layer):
                    yield layer.getRoutingLevel(), box(s), -1, False, None


def wire_shapes(odb, net, vias):
    """(level, rect) of a routed signal net's wire"""
    w = net.getWire()
    if w is None:
        return
    it, path, ps = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    it.begin(w)
    while it.getNextPath(path):
        while it.getNextShape(ps):
            s = ps.shape
            if s.isVia():
                v = s.getTechVia() or s.getVia()
                p = ps.point
                px, py = p.getX(), p.getY()
                for _, l, r in vias.boxes(v):
                    yield l, (px + r[0], py + r[1], px + r[2], py + r[3])
            else:
                layer = s.getTechLayer()
                if routing(layer):
                    yield layer.getRoutingLevel(), box(s.getBox())


def master_geom(m):
    pins, obs = {}, []
    for t in m.getMTerms():
        sh = []
        for p in t.getMPins():
            for g in p.getGeometry():
                if routing(g.getTechLayer()):
                    sh.append((g.getTechLayer().getRoutingLevel(), box(g)))
        pins[t.getName()] = (str(t.getSigType()), sh)
    for g in m.getObstructions():
        if routing(g.getTechLayer()):
            obs.append((g.getTechLayer().getRoutingLevel(), box(g)))
    return {"w": m.getWidth(), "h": m.getHeight(), "pins": pins, "obs": obs}


def load(odb, path):
    db = odb.dbDatabase.create()
    odb.read_db(db, path)
    return db


class DieSide:
    """everything the die puts inside the outlines of the selected block masters, in each block's own frame"""

    def __init__(self, odb, path, select, physical_ties=None):
        db = load(odb, path)
        blk = db.getChip().getBlock()
        self.dbu = blk.getDbUnitsPerMicron()
        self.geom = {}
        self.insts = {}   # instance name -> (master, orient, die box)
        self.conn = {}    # instance name -> {mterm: die net name}
        cells = []
        for i in blk.getInsts():
            m = i.getMaster()
            n = m.getName()
            if n not in self.geom:
                self.geom[n] = master_geom(m)
            if m.isBlock():
                name = i.getName()
                self.insts[name] = (n, str(i.getOrient()), box(i.getBBox()))
                self.conn[name] = {t.getMTerm().getName(): t.getNet().getName() for t in i.getITerms() if t.getNet() is not None}
            else:
                cells.append((i.getName(), n, str(i.getOrient()), box(i.getBBox())))
        # straps are programmed by the die: an untied strap, or an open hand tie of a counted block, fails the die
        here = os.path.dirname(os.path.abspath(globals().get("__file__") or sys.argv[0]))
        if here not in sys.path:
            sys.path.insert(0, here)
        import strap_tie
        _, bad_straps, open_ties = strap_tie.die_strap_state(blk)
        self.strap_level = {"strap_pins_not_on_supply": len(bad_straps), "strap_obligations_open": len(open_ties)}
        self.strap_examples = dict(not_on_supply=bad_straps[:20], obligations_open=open_ties[:20])
        tie_vias = physical_strap_vias(physical_ties, self.conn) if physical_ties is not None else {}
        self.block_masters = sorted({v[0] for v in self.insts.values()})
        self.select = [m for m in self.block_masters if select is None or m in select]
        self.hash = {}
        for name, (_, _, b) in self.insts.items():
            for k in bins(b, 100000):
                self.hash.setdefault(k, []).append(name)
        self.cells = collections.defaultdict(list)   # master -> (cell, cell master, orient, host, rect in block frame)
        self.cells_outside = []
        for name, cm, o, r in cells:
            host = [h for h in self.hosts(r) if contains(self.insts[h][2], r)]
            if not host:
                self.cells_outside.append(name)
                continue
            mn, io, b = self.insts[host[0]]
            if mn in self.select:
                g = self.geom[mn]
                self.cells[mn].append((name, cm, o, host[0], to_master(b, io, g["w"], g["h"], r)))
        log("die instances", len(self.insts), "std cells", len(cells), "outside every block", len(self.cells_outside))
        vias = Vias()
        self.netnames = []
        self.signal = {m: [] for m in self.select}                       # (level, rect, net id, instance)
        self.supply = {m: collections.Counter() for m in self.select}    # (level, rect, net name, lands, strap contact) -> multiplicity
        self.landing_insts = {m: collections.defaultdict(set) for m in self.select}
        self.supply_vias_total = 0
        for net in blk.getNets():
            name = net.getName()
            is_supply = str(net.getSigType()) in ("POWER", "GROUND")
            if is_supply:
                for l, r, _, low, via_site in swire_shapes(net, vias):
                    lands = bool(low and l <= 7)
                    self.supply_vias_total += lands
                    contact = tie_vias.get((name, via_site))
                    for h in self.hosts(r):
                        strap = contact if contact is not None and contact[0] == h else None
                        self._put(h, l, r, lambda mn, q: self._supply(mn, h, l, q, name, lands, strap))
                continue
            nid = len(self.netnames)
            self.netnames.append(name)
            shapes = [(l, r) for l, r in wire_shapes(odb, net, vias)]
            shapes += [(l, r) for l, r, _, _, _ in swire_shapes(net, vias)]
            for l, r in shapes:
                for h in self.hosts(r):
                    self._put(h, l, r, lambda mn, q, h=h: self.signal[mn].append((l, q, nid, h)))
        log("die nets", len(self.netnames), "signal shapes inside selected blocks", sum(len(v) for v in self.signal.values()),
            "supply shapes (distinct) ", sum(len(v) for v in self.supply.values()))
        odb.dbDatabase.destroy(db)

    def hosts(self, r):
        out = []
        for k in bins(r, 100000):
            for h in self.hash.get(k, ()):
                if h not in out and overlaps(self.insts[h][2], r):
                    out.append(h)
        return out

    def _put(self, h, level, r, sink):
        mn, o, b = self.insts[h]
        if mn not in self.signal:
            return
        g = self.geom[mn]
        c = (max(r[0], b[0]), max(r[1], b[1]), min(r[2], b[2]), min(r[3], b[3]))
        sink(mn, to_master(b, o, g["w"], g["h"], c))

    def _supply(self, mn, host, level, q, net, lands, strap):
        self.supply[mn][(level, q, net, lands, strap)] += 1
        if lands:
            self.landing_insts[mn][(level, q, net)].add(host)


def check_master(odb, die, mn, entry, reserve, rule="strict"):
    fail = collections.Counter()
    res = {"fail": fail, "instances": sum(1 for v in die.insts.values() if v[0] == mn), "die_cells": len(die.cells.get(mn, ())), "examples": {}}

    def example(k, v):
        L = res["examples"].setdefault(k, [])
        if len(L) < MAX_EXAMPLES:
            L.append(v)

    if not entry or not os.path.isfile(entry.get("odb", "")):
        fail["no_real_database"] += 1
        return res
    got = sha256_file(entry["odb"])
    res["database"] = {"odb": entry["odb"], "sha256": got}
    if got != entry.get("sha256"):
        fail["no_real_database"] += 1
        res["database"]["sha256_expected"] = entry.get("sha256")
        return res
    db = load(odb, entry["odb"])
    blk = db.getChip().getBlock()
    g = die.geom[mn]
    if blk.getDbUnitsPerMicron() != die.dbu or box(blk.getDieArea()) != (0, 0, g["w"], g["h"]):
        fail["outline_mismatch"] += 1
        res["outline_block"] = box(blk.getDieArea())
        return res
    tech_name = LayerNames()
    for l in db.getTech().getLayers():
        if routing(l):
            tech_name[l.getRoutingLevel()] = l.getName()
    # pins
    bpins = {}
    for t in blk.getBTerms():
        sh = [(b.getTechLayer().getRoutingLevel(), box(b)) for p in t.getBPins() for b in p.getBoxes() if routing(b.getTechLayer())]
        bpins[t.getName()] = (str(t.getSigType()), sh, t.getNet().getName() if t.getNet() else None)
    flat = lambda sh: [(l,) + r for l, r in sh]
    res["scalar_pins_aliased"] = alias_scalar_pins(set(g["pins"]), bpins)    # also the die-net -> block-net lookup below
    res["signal_pins"] = compare_pins({n: flat(s) for n, (st, s) in g["pins"].items() if st not in ("POWER", "GROUND")},
                                      {n: flat(v[1]) for n, v in bpins.items() if v[0] not in ("POWER", "GROUND")})
    fail["signal_pin_mismatch"] += sum(res["signal_pins"].get(k, 0)
                                      for k in ("moved", "missing_in_block", "missing_geometry", "partly_matched"))
    supply_nets = {n.getName() for n in blk.getNets() if str(n.getSigType()) in ("POWER", "GROUND")}
    vias = Vias()
    # ---- what the die puts here
    ids = {}

    def nid(name):
        return ids.setdefault(name, len(ids))

    net_of_bterm = {n: v[2] for n, v in bpins.items()}
    allowed_cache = {}

    def allowed(die_net, host):
        k = (die_net, host)
        if k not in allowed_cache:
            allowed_cache[k] = frozenset(net_of_bterm[t] for t, dn in die.conn[host].items() if dn == die_net and net_of_bterm.get(t))
        return allowed_cache[k]

    layer_index = collections.defaultdict(Index)   # level -> die shapes
    meta = collections.defaultdict(list)           # level -> (kind, allowed block nets, multiplicity, die net)
    for level, q, n, host in die.signal.get(mn, ()):
        if q[0] < q[2] and q[1] < q[3]:
            layer_index[level].add(q)
            meta[level].append(("signal", allowed(die.netnames[n], host), 1, die.netnames[n]))
    landings = []
    strap_net_cache = {}
    for (level, q, net, lands, strap), mult in die.supply.get(mn, {}).items():
        if q[0] < q[2] and q[1] < q[3]:
            layer_index[level].add(q)
            if strap is not None and (net, strap) not in strap_net_cache:
                strap_net_cache[net, strap] = strap_contact_net(strap, net, net_of_bterm, die.conn)
            block_net = strap_net_cache.get((net, strap))
            allowed_nets = frozenset((net, block_net)) if block_net is not None else frozenset((net,))
            meta[level].append(("supply", allowed_nets, mult, net))
            if lands:
                landings.append((level, q, net, mult))
    land_index = collections.defaultdict(Index)
    land_meta = collections.defaultdict(list)
    for k, (level, q, net, mult) in enumerate(landings):
        land_index[level].add(q)
        land_meta[level].append(k)
    under = [[] for _ in landings]
    cells = die.cells.get(mn, [])
    cell_index = Index()
    for c in cells:
        cell_index.add(c[4])
    pins_needed = []   # (cell no, level, rect, net)
    for k, (name, cm, o, host, r) in enumerate(cells):
        cg = die.geom[cm]
        w, h = r[2] - r[0], r[3] - r[1]
        _, io, _ = die.insts[host]
        for t, (st, sh) in cg["pins"].items():
            if st not in ("POWER", "GROUND"):
                continue
            net = "VSS" if st == "GROUND" else "VDD"
            for level, s in sh:
                q = flip(io, w, h, flip(o, cg["w"], cg["h"], s))
                pins_needed.append((k, level, (r[0] + q[0], r[1] + q[1], r[0] + q[2], r[1] + q[3]), net))
    pin_index = collections.defaultdict(Index)
    pin_ids = collections.defaultdict(list)
    for p, (_, level, q, _) in enumerate(pins_needed):
        pin_index[level].add(q)
        pin_ids[level].append(p)
    pin_pg = [[] for _ in pins_needed]   # (rect, net, supply record index)
    bad_die = collections.defaultdict(dict)   # level -> die shape id -> block source
    cell_over = [set() for _ in cells]
    cell_sig = [set() for _ in cells]
    sig_pins = []                              # (cell no, [pin rects, block frame])
    body_free = []                             # cell body boxes, for the information figure
    for k, (name, cm, o, host, r) in enumerate(cells):
        cg = die.geom[cm]
        w, h = r[2] - r[0], r[3] - r[1]
        _, io, _ = die.insts[host]
        body_free.append(r)
        for t, (st, sh) in cg["pins"].items():
            if st in ("POWER", "GROUND"):
                continue
            q = [flip(io, w, h, flip(o, cg["w"], cg["h"], s_)) for _, s_ in sh]
            if q:
                sig_pins.append((k, [(r[0] + a, r[1] + b, r[0] + c, r[1] + d) for a, b, c, d in q]))
    col_index = Index()
    col_ids = []
    for p, (_, rects) in enumerate(sig_pins):
        for a, b, c, d in rects:
            col_index.add((a - COL_W, b - COL_H, c + COL_W, d + COL_H))
            col_ids.append(p)
    col_hits = [[] for _ in sig_pins]

    def col_hit(level, r):
        if level >= 2 and col_ids:
            for j in col_index.query(r):
                col_hits[col_ids[j]].append(r)

    def block_metal(level, r, net, source):
        col_hit(level, r)
        idx = layer_index.get(level)
        if idx is None:
            return
        for i in idx.query(r):
            if net is None or net not in meta[level][i][1]:
                bad_die[level].setdefault(i, (source, net, r))

    # ---- block supply metal (special wires and supply pins)
    pg = {n: (array.array("b"), array.array("i"), array.array("i")) for n in supply_nets}
    link = 0

    def pg_shape(name, level, r, vid):
        layers, rects, links = pg[name]
        i = len(layers)
        layers.append(level)
        rects.extend(r)
        links.append(vid)
        block_metal(level, r, name, "block_supply")
        if level in land_index:
            for j in land_index[level].query(r):
                under[land_meta[level][j]].append((r, name))
        if level in pin_index:
            for j in pin_index[level].query(r):
                pin_pg[pin_ids[level][j]].append((r, name, i))

    for name in supply_nets:
        base = link
        for level, r, vid, _, _ in swire_shapes(blk.findNet(name), vias):
            if vid >= 0:
                link = max(link, base + vid + 1)
            pg_shape(name, level, r, base + vid if vid >= 0 else -1)
    for t, (st, sh, net) in bpins.items():
        for level, r in sh:
            if net in supply_nets:
                pg_shape(net, level, r, -1)
            else:
                block_metal(level, r, net, "block_pin")
    log(mn, "supply metal", sum(len(v[0]) for v in pg.values()))
    # ---- signal wires
    for net in blk.getNets():
        name = net.getName()
        if name in supply_nets:
            continue
        for level, r in wire_shapes(odb, net, vias):
            block_metal(level, r, name, "block_wire")
            if level <= 3:
                for i in cell_index.query(r):
                    cell_sig[i].add(tech_name[level])
    log(mn, "signal wires done")
    # ---- placed instances: overlap with die cells, and their own metal under die shapes
    unknown = set(reserve)
    cache = {}
    for inst in blk.getInsts():
        if inst.getPlacementStatus() not in ("PLACED", "FIRM", "LOCKED", "COVER"):
            continue
        m = inst.getMaster()
        cm = m.getName()
        b = box(inst.getBBox())
        name = inst.getName()
        if name in reserve:
            unknown.discard(name)
            if is_fill(cm):
                continue
            fail["reserve_entry_not_fill"] += 1
        for i in cell_index.query(b):
            cell_over[i].add(("fill" if is_fill(cm) else "other", cm, name))
        if cm not in cache:
            cache[cm] = master_geom(m)
        cg = cache[cm]
        geo = [(l, r, t) for t, (_, sh) in cg["pins"].items() for l, r in sh] + [(l, r, None) for l, r in cg["obs"]]
        if m.isBlock() and col_ids:                    # a hard macro's own metal blocks a column too
            for level, r, _t in geo:
                col_hit(level, to_die(b, str(inst.getOrient()), cg["w"], cg["h"], r))
        near = {l for l, _, _ in geo if l in layer_index}
        if not near or not any(layer_index[l].query(b) for l in near):
            continue
        o = str(inst.getOrient())
        nets = {t.getMTerm().getName(): (t.getNet().getName() if t.getNet() else None) for t in inst.getITerms()}
        for level, r, term in geo:
            if level in near:
                block_metal(level, to_die(b, o, cg["w"], cg["h"], r), nets.get(term) if term else None,
                            "macro_internal" if m.isBlock() else "cell_internal")
    fail["reserve_entry_unknown"] += len(unknown)
    log(mn, "instances done")
    # ---- supply landings
    land = collections.Counter()
    good_hosts = set()
    for k, (level, q, net, mult) in enumerate(landings):
        s = classify_landing(q, net, [(r, n) for r, n in under[k] if overlaps(r, q)])
        land[s] += mult
        if s == "same_net":
            good_hosts.update((h, net) for h in die.landing_insts[mn][(level, q, net)])
        else:
            example("via_" + s, {"die_net": net, "layer": tech_name[level], "block_rect": q, "die_instances": mult})
    res["supply_via_landings"] = dict(land)
    fail["via_other_net"] += land["other_net"]
    fail["via_no_block_metal"] += land["no_block_metal"]
    fail["via_partly_on_same_net"] += land["partly_on_same_net"]
    for h, v in die.insts.items():
        if v[0] == mn and any((h, n) not in good_hosts for n in supply_nets):
            fail["instances_without_supply_landing"] += 1
    # ---- die cells
    if cells:
        main_rec = {}
        for name, (layers, rects, links) in pg.items():
            if not any(n == name for L in pin_pg for _, n, _ in L):
                continue
            comp = components(layers, rects, links)
            main = collections.Counter(comp).most_common(1)[0][0]
            main_rec[name] = (comp, main)
        log(mn, "supply connectivity done")
        status = [collections.Counter() for _ in cells]
        for p, (k, level, q, net) in enumerate(pins_needed):
            s = rail_status(q, net, [(r, n, main_rec[n][0][i] == main_rec[n][1]) for r, n, i in pin_pg[p]])
            status[k][s] += 1
        rails = collections.Counter()
        for k, c in enumerate(cells):
            bad_rail = [s for s in status[k] if s != "ok"]
            if bad_rail or not status[k]:
                fail["cell_rail_bad"] += 1
                rails.update(bad_rail or ["no_supply_pin_geometry"])
                example("cell_rail", {"cell": c[0], "instance": c[3], "status": dict(status[k])})
            if cell_over[k]:
                fail["cell_overlaps_unreserved_instance"] += 1
                rails["overlaps_other_than_fill" if any(x[0] == "other" for x in cell_over[k]) else "overlaps_fill_only"] += 1
                example("cell_overlap", {"cell": c[0], "instance": c[3], "block": sorted(x[2] for x in cell_over[k])[:4]})
            rails.update("signal_" + l for l in cell_sig[k])
            if signal_violation(cell_sig[k], rule):
                fail["cell_over_block_signal"] += 1
                example("cell_signal", {"cell": c[0], "instance": c[3], "layers": sorted(cell_sig[k])})
        res["cell_detail"] = dict(rails)
        res["strict_cells_over_block_signal"] = sum(bool(v) for v in cell_sig)
        res["m1m2_cells_over_block_signal"] = sum(bool(v & {"M1", "M2"}) for v in cell_sig)
        by_cell = collections.defaultdict(list)
        for p, (k, rects) in enumerate(sig_pins):
            by_cell[k].append((rects, col_hits[p]))
        blocked = {k for k, v in by_cell.items() if not columns_exist(v)}
        res["cells_with_blocked_pin_column"] = len(blocked)
        res["column_rule_failing_cells"] = len(blocked | {k for k, v in enumerate(cell_sig) if v & {"M1", "M2"}})
        for k in sorted(blocked)[:MAX_EXAMPLES]:
            example("cell_column", {"cell": cells[k][0], "instance": cells[k][3]})
        if rule == "column":
            fail["cell_column_blocked"] += len(blocked)
    # ---- die metal on foreign block metal
    by = collections.Counter()
    src = collections.Counter()
    for level, d in bad_die.items():
        for i, (source, net, r) in d.items():
            kind, _, mult, die_net = meta[level][i]
            fail["die_shape_on_other_block_net"] += mult
            by["%s/%s" % (kind, tech_name[level])] += mult
            src["%s/%s" % (kind, source)] += mult
            example("short_%s_%s" % (kind, tech_name[level]), {"die_net": die_net, "block_net": net, "source": source,
                    "die_rect_block_frame": layer_index[level].rects[i], "block_rect": r})
    res["die_shape_on_other_block_net_by_kind_layer"] = dict(by)
    res["die_shape_on_other_block_net_first_source"] = dict(src)
    res["die_shapes_checked"] = {tech_name[l]: len(v.rects) for l, v in layer_index.items()}
    odb.dbDatabase.destroy(db)
    res["fail"] = {k: v for k, v in fail.items() if v}
    return res


def run():
    import odb  # only inside OpenROAD
    env = os.environ
    rule = env.get("RULE") or "strict"
    signal_violation((), rule)  # reject an unknown rule before any work
    manifest = json.load(open(env["MANIFEST"]))["masters"]
    select = set(env["MASTERS"].split(",")) if env.get("MASTERS") else None
    ledger = env.get("PHYSICAL_TIE_LEDGER")
    physical_ties = None
    if ledger:
        with open(ledger, "rb") as f:
            ledger_bytes = f.read()
        ledger_sha256 = hashlib.sha256(ledger_bytes).hexdigest()
        physical_ties = json.loads(ledger_bytes)
    die = DieSide(odb, env["DIE_ODB"], select, physical_ties)
    masters = {}
    rdir = env.get("RESERVE_DIR")
    for mn in die.select:
        reserve = set()
        rfile = None
        if rdir and os.path.isfile(os.path.join(rdir, "reserve_%s.tsv" % mn)):
            rfile = os.path.join(rdir, "reserve_%s.tsv" % mn)
            reserve = read_reserve(rfile)
        try:
            masters[mn] = check_master(odb, die, mn, manifest.get(mn), reserve, rule)
        except Exception as e:  # fail closed: a master that cannot be checked fails
            masters[mn] = {"fail": {"no_real_database": 1}, "error": "%s: %s" % (type(e).__name__, e)}
        masters[mn]["reserve_entries"] = len(reserve)
        masters[mn]["reserve_sha256"] = sha256_file(rfile) if rfile else None
        log("MASTER", mn, json.dumps(masters[mn]["fail"]), masters[mn].get("error", ""))
    die_level = {"std_cells_outside_every_block": len(die.cells_outside),
                 "die_has_no_supply_vias": int(die.supply_vias_total == 0),
                 "masters_not_checked": len(die.block_masters) - len(masters), **die.strap_level}
    out = {"schema": SCHEMA, "rule": rule, "reserve_dir": rdir, "die": {"odb": env["DIE_ODB"], "sha256": sha256_file(env["DIE_ODB"]), "block_masters": die.block_masters},
           "masters": masters, "die_level": die_level, "totals": totals(masters),
           "cells_outside_every_block": die.cells_outside[:100], "straps": die.strap_examples,
           "not_checked": ["spacing/width rules", "cut layers", "die std cell metal against die routing", "routing obstructions of the block", "RTL identity"]}
    if ledger:
        out["physical_tie_ledger_sha256"] = ledger_sha256
    out["verdict"], out["reasons"] = verdict(masters, die_level)
    json.dump(out, open(env["OUT"], "w"), indent=1)
    print("DIE_REAL_BLOCK_CHECK", out["verdict"], len(out["reasons"]), "reasons")
    return out["verdict"]


def main(argv):
    if len(argv) > 2 and argv[1] == "merge":
        out = merge([json.load(open(p)) for p in argv[3:]])
        json.dump(out, open(argv[2], "w"), indent=1)
        print("DIE_REAL_BLOCK_CHECK", out["verdict"])
        return 0 if out["verdict"] == "PASS" else 1
    if "DIE_ODB" not in os.environ:
        print(__doc__)
        return 2
    return 0 if run() == "PASS" else 1


if __name__ == "__main__":
    rc = main(getattr(sys, "argv", [""]))
    if rc:
        sys.stdout.flush()
        os._exit(rc)                       # sys.exit is swallowed by `openroad -python -exit`
