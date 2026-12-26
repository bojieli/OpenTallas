#!/usr/bin/env python3
"""odb_short_scan: metal overlap between DIFFERENT owners in a routed OpenDB database, measured on the database geometry itself.

ECO-SHORT 12-05.  QC sle_hc0 pvcaa93304 record c72dabec9742 was signed with DRC 0 and has 6 real M2 shorts, each a frozen (FIXED)
clock leaf wire against a data net.  The router's own count cannot see them: OpenROAD DRT (6cb3f2b704) rips up and re-routes FIXED
nets in its NEARDRC iterations (FlexDRWorker::initRipUpNetsFromMarkers has no isFixed test; first NEARDRC iteration = 23) and
io::Writer::updateDbConn never writes a FIXED net back, so from iteration 23 on "Number of violations" describes a routing that
is not the one in the database.  This scan reads nothing the router reports.

PIN-SHORT 12-08 (ATTEND / DIE-QC: 9 real M7 pin/pin shorts in 6 records that scanned "shorts 0"): the block's own pin shapes
(block terminals, DEF PINS) are metal of the pin's net and are scanned like wire.  --pins-only checks ONLY the block pins against
every other-net shape and pin, holding just the pins in memory (everything else is streamed past them): the fast fleet re-check.
--expect-pins N / --pins-json FILE: print "pins expected N / inspected M"; exit 3 (FAIL COUNT-MISMATCH) when they differ, FAIL VACUOUS on 0 pins.

Shapes: every block pin shape, every dbWire shape of every net (segments with their real width and extensions, via enclosures and cuts, patches),
every special-wire box, and for hard macros (BLOCK masters) the obstructions and pins as placed (a special net against a macro
is not compared: the power mesh over a macro is the power plan, not a route).  Two shapes on the same layer whose
intersection has positive area and whose owners differ are an overlap:
  net/net          two different nets                                  -> a SHORT (class "net")
  net/macro        a net against a macro obstruction, or against a macro pin of another net (class "macro"; an obstruction of an
                   abstract can be a blanket around the net's own pin: reported, judged on the real macro layout)
Zero-area contact (abutting shapes) is not an overlap.  Same-owner overlaps are never reported.

CFG7-CLOCK-OPEN 12-16 (issue #96): "macro_pin_contact" is the POSITIVE form of the macro-pin open check.  macro_pin_landing asks
whether a pin's wire sits on a SUSPECT rectangle instead of pin metal, and macro_landings only records a pin whose master still
HAS suspect rectangles -- so a view whose false rectangle has since been deleted, routed while it was still there, produces no
suspects, no landing record and no verdict: that check needs the lie still present to detect the consequence of the lie.
macro_pin_contact instead asks, of every connected macro pin on a routed net, whether the wire TOUCHES the pin's own metal, and
reports "open_no_contact" when it does not -- whatever the abstract looks like now.  Pin metal only is held in memory; the wire is
tested as it streams past.
  LIMIT (stated, not resolved; see CONTACT_LIMIT): the check is untested on an ABUTTED die.  A macro pin that is joined to
  another macro's pin by abutment while its net is wired elsewhere would read as open_no_contact, because no routed wire touches
  it.  It was measured on two routed multi-macro databases only (45,320 pin connections, 0 opens) and neither is shown to contain
  that construct, so a FAIL here is a defect claim on an unabutted unit and a SUSPECT on an abutted one until the abutment
  class is counted.

  OT_SHORT_SCAN_ARGS="DB.odb [--out OUT.json] [--max-list N] [--no-macro] [--no-special]" openroad -python -exit odb_short_scan.py
  python3 odb_short_scan.py --def 6_final.def --tech-lef TECH.lef [--out OUT.json]     the same scan on DEF text (nets and special
                   nets; no macro shapes; needs no container: used for the fleet-wide scan of the signed store)
  python3 odb_short_scan.py --rects FILE.tsv        (layer x0 y0 x1 y1 owner per line: the same scan on listed shapes)
Exit status 0 = scanned (read "shorts" in the JSON); 2 = could not scan; 3 = scanned a database or DEF whose signal nets are NOT
routed (0 wired nets, or fewer than --min-wired-frac of them): "shorts 0" on unrouted nets proves nothing (QC die PG trial 12-07:
shorts 0 over 159,870,408 shapes with wired 0 of 1,468,679 nets).  The verdict line carries "wired W of N nets"; --allow-unrouted
is the explicit opt-out for a power-grid-only scan and is recorded in the JSON.
"""
import re
import os
import array
import collections
import json
import sys
import time

SCHEMA = "opentallas.odb_short_scan.v1"


class Shapes:
    """rectangles per layer in flat int arrays: x0 y0 x1 y1 owner-id (5 per shape)"""

    def __init__(self):
        self.lay = collections.OrderedDict()
        self.owners = []
        self.oid = {}
        self.special = set()          # owner ids of special (power / ground / pre-routed) nets

    def owner(self, name):
        i = self.oid.get(name)
        if i is None:
            i = self.oid[name] = len(self.owners)
            self.owners.append(name)
        return i

    def add(self, layer, x0, y0, x1, y1, owner_id):
        if x1 <= x0 or y1 <= y0:
            return
        a = self.lay.get(layer)
        if a is None:
            a = self.lay[layer] = array.array("q")
        a.extend((x0, y0, x1, y1, owner_id))

    def count(self):
        return sum(len(a) // 5 for a in self.lay.values())


class MacroSink(Shapes):
    """--macro-only: Shapes that keeps only what lies over a hard macro (window() is called before any shape arrives).  The
    fleet check of wire-over-macro-obstruction on records; not the record scan."""
    BIN = 20000                                    # dbu

    def __init__(self):
        super().__init__()
        self.bins = collections.defaultdict(list)

    def window(self, boxes):
        B = self.BIN
        for box in boxes:
            for bx in range(box[0] // B, box[2] // B + 1):
                for by in range(box[1] // B, box[3] // B + 1):
                    self.bins[(bx, by)].append(box)

    def add(self, layer, x0, y0, x1, y1, owner_id):
        B = self.BIN
        for bx in range(x0 // B, x1 // B + 1):
            for by in range(y0 // B, y1 // B + 1):
                for a, b, c, d in self.bins.get((bx, by), ()):
                    if a < x1 and c > x0 and b < y1 and d > y0:
                        return super().add(layer, x0, y0, x1, y1, owner_id)


class PinSink(Shapes):
    """--pins-only: same interface as Shapes, but only pin shapes (add_pin) are kept; every other shape is compared with the kept
    pins as it arrives and forgotten.  Memory = the block's pins."""
    BIN = 2000                                     # dbu

    def __init__(self):
        super().__init__()
        self.bins = collections.defaultdict(list)  # (layer, bx, by) -> [(x0, y0, x1, y1, owner)]
        self.hits = collections.defaultdict(set)   # (layer, owner_lo, owner_hi) -> {overlap boxes}
        self.npins = self.nshapes = 0

    def _check(self, layer, x0, y0, x1, y1, oid):
        B = self.BIN
        for bx in range(x0 // B, (x1 - 1) // B + 1):
            for by in range(y0 // B, (y1 - 1) // B + 1):
                for a, b, c, d, o in self.bins.get((layer, bx, by), ()):
                    if o != oid and a < x1 and c > x0 and b < y1 and d > y0:
                        self.hits[(layer, min(o, oid), max(o, oid))].add((max(a, x0), max(b, y0), min(c, x1), min(d, y1)))

    def add_pin(self, layer, x0, y0, x1, y1, owner_id):
        if x1 <= x0 or y1 <= y0:
            return
        self._check(layer, x0, y0, x1, y1, owner_id)
        self.npins += 1
        B = self.BIN
        for bx in range(x0 // B, (x1 - 1) // B + 1):
            for by in range(y0 // B, (y1 - 1) // B + 1):
                self.bins[(layer, bx, by)].append((x0, y0, x1, y1, owner_id))

    def add(self, layer, x0, y0, x1, y1, owner_id):
        if x1 <= x0 or y1 <= y0:
            return
        self.nshapes += 1
        self._check(layer, x0, y0, x1, y1, owner_id)

    def count(self):
        return self.npins + self.nshapes

    def report(self, dbu=1000, max_list=2000):
        def mac(i):
            return self.owners[i].startswith("inst:")

        def pin_net(i):
            p = self.owners[i].split(":", 3)
            return p[3] if len(p) == 4 and p[2] == "PIN" else None
        sites = []
        for (layer, p, o), boxes in sorted(self.hits.items()):
            if mac(p) or mac(o):                    # a block pin against a macro shape: as in scan(), "macro" class
                m, n = (p, o) if mac(p) else (o, p)
                if n in self.special or pin_net(m) == self.owners[n]:
                    continue
                cls = "macro"
            else:
                cls = "net"
            for b in merge_boxes(boxes):
                sites.append(dict(cls=cls, layer=layer, a=self.owners[p], b=self.owners[o], bbox_um=[round(v / dbu, 4) for v in b],
                                  w_nm=round((b[2] - b[0]) * 1000 / dbu), h_nm=round((b[3] - b[1]) * 1000 / dbu)))
        net = [x for x in sites if x["cls"] == "net"]
        mc = [x for x in sites if x["cls"] == "macro"]
        return dict(schema=SCHEMA, mode="pins-only", shapes=self.count(), pin_shapes=self.npins, shorts=len(net),
                    short_pairs=len({(x["a"], x["b"]) for x in net}), macro_overlaps=len(mc), per_layer={}, sites=net[:max_list],
                    macro_sites=mc[:max_list], truncated=len(net) > max_list or len(mc) > max_list, pairs_full=pairs_full(net))


def add_pin_shape(S, layer, x0, y0, x1, y1, owner_id):
    getattr(S, "add_pin", S.add)(layer, x0, y0, x1, y1, owner_id)


def layer_overlaps(a, same=None):
    """a: flat array of x0 y0 x1 y1 owner.  -> {(owner_lo, owner_hi): [(x0, y0, x1, y1), ...]} positive-area intersections of
    shapes with different owners.  same(o1, o2) -> True suppresses a pair (e.g. two shapes of one macro instance).
    Shapes are binned in bands across their thinner direction (most wires of a layer are thin the same way), each band is swept
    along the other axis; a pair found in several bands is kept once."""
    n = len(a) // 5
    if n < 2:
        return {}
    sw = sh = 0
    for i in range(0, 5 * n, 5):
        sw += a[i + 2] - a[i]
        sh += a[i + 3] - a[i + 1]
    horiz = sh <= sw                      # shapes thin in y: band by y, sweep x
    lo, hi, slo, shi = (1, 3, 0, 2) if horiz else (0, 2, 1, 3)
    th = sorted(a[i + hi] - a[i + lo] for i in range(0, 5 * n, 5))
    band = max(4 * th[len(th) // 2], 1)
    del th
    bands = collections.defaultdict(list)
    for k in range(n):
        i = 5 * k
        for b in range(a[i + lo] // band, (a[i + hi] - 1) // band + 1):
            bands[b].append(k)
    out = {}
    for b, ks in bands.items():
        if len(ks) < 2:
            continue
        ks.sort(key=lambda k: a[5 * k + slo])
        act = []
        for k in ks:
            i = 5 * k
            s0, s1, t0, t1, o = a[i + slo], a[i + shi], a[i + lo], a[i + hi], a[i + 4]
            if act:
                act = [j for j in act if a[5 * j + shi] > s0]
                for j in act:
                    q = 5 * j
                    if a[q + 4] == o or a[q + hi] <= t0 or a[q + lo] >= t1:
                        continue
                    # Report the pair only in the first band shared by both shapes.
                    if max(a[q + lo], t0) // band != b:
                        continue
                    p = a[q + 4]
                    if same is not None and same(p, o):
                        continue
                    x0, y0 = max(a[q], a[i]), max(a[q + 1], a[i + 1])
                    x1, y1 = min(a[q + 2], a[i + 2]), min(a[q + 3], a[i + 3])
                    if x1 > x0 and y1 > y0:
                        out.setdefault((min(p, o), max(p, o)), []).append((x0, y0, x1, y1))
            act.append(k)
    return out


def merge_boxes(boxes):
    """union bounding boxes of touching/overlapping rectangles -> list of (x0, y0, x1, y1): one site per connected group"""
    boxes = sorted(set(boxes))
    if len(boxes) > 400:              # a blanket overlap: every piece is listed, unmerged (the merge is quadratic)
        return boxes
    groups = []
    for b in boxes:
        hit = [g for g in groups if not (b[2] < g[0] or g[2] < b[0] or b[3] < g[1] or g[3] < b[1])]
        for g in hit:
            groups.remove(g)
            b = (min(b[0], g[0]), min(b[1], g[1]), max(b[2], g[2]), max(b[3], g[3]))
        groups.append(b)
    return sorted(groups)


def pairs_full(net):
    """every distinct (layer, net a, net b) of the different-net overlaps with its overlap COUNT, as [layer, a, b, count] rows, UNCAPPED:
    `sites` stops at --max-list, so a reader that must know whether an ECO added or grew a short (stage2_close physical_regression)
    cannot use it.  Pairs are few even when overlaps are many (hd_lep0N_w 12-16: 29,676 overlaps on 2 pairs)."""
    n = {}
    for x in net:
        k = (x["layer"], *sorted((str(x["a"]), str(x["b"]))))
        n[k] = n.get(k, 0) + 1
    return [[*k, n[k]] for k in sorted(n, key=str)]


OWN_PIN_END_NM = 18         # OWN-PIN-END: the smallest metal spacing of the stack (M1-M3)


def own_pin_end(b, pins, dbu=1000):
    """OWN-PIN-END 12-25: True when overlap box b is the end of a wire landing on the net's OWN macro pin: b overlaps a rect of that pin,
    stays inside its two long edges and reaches past its ends by less than OWN_PIN_END_NM.  Metal of another net cannot be that close to
    the pin inside a DRC-clean macro, so what the abstract blocks there is the pin's own wire.  A longer reach, a sideways offset or a wire
    that only abuts the pin stays a macro overlap.  Found on S81 column d53b346e4e5e: 64 wires 11 nm past pins of dsfd_bf_front_roots
    cf4bae456ed1; the macro's own database has only the pin's own net under all 64."""
    lim = OWN_PIN_END_NM * dbu / 1000
    for r in pins:
        if not (b[0] < r[2] and b[2] > r[0] and b[1] < r[3] and b[3] > r[1]):
            continue
        k = 0 if r[2] - r[0] >= r[3] - r[1] else 1        # long axis of the pin rect
        if b[1 - k] >= r[1 - k] and b[3 - k] <= r[3 - k] and max(r[k] - b[k], b[k + 2] - r[k + 2]) < lim:
            return True
    return False


def scan(shapes, dbu=1000, max_list=2000, kind=None):
    """-> report dict.  kind(owner_name) -> 'net' | 'macro:<inst>' ; default: names starting 'inst:' are macro shapes
    ('inst:<instance>:OBS' or 'inst:<instance>:PIN:<net>')."""
    def default_kind(nm):
        return "macro:" + nm.split(":")[1] if nm.startswith("inst:") else "net"
    kind = kind or default_kind
    kinds = [kind(nm) for nm in shapes.owners]

    def pin_net(nm):
        p = nm.split(":", 3)
        return p[3] if len(p) == 4 and p[2] == "PIN" else None
    pnet = [pin_net(nm) if kinds[i] != "net" else None for i, nm in enumerate(shapes.owners)]

    def same(p, o):
        kp, ko = kinds[p], kinds[o]
        if kp != "net" and ko != "net":
            return True                                   # macro vs macro (abutment / own shapes): not a routing short
        if kp == "net" and ko != "net":
            return p in shapes.special or pnet[o] == shapes.owners[p]     # the net on its own macro pin; PG mesh over a macro
        if ko == "net" and kp != "net":
            return o in shapes.special or pnet[p] == shapes.owners[o]
        return False
    # MACRO-OBS 12-08: an abstract may draw a blanket obstruction over its own pins.  A net / obstruction overlap that lies wholly
    # inside that net's own pin rectangle on that instance and layer is pin access (counted as macro_pin_cover); any other part
    # of a net over a macro obstruction is a crossing (class "macro": the abstract says there may be metal there).
    cover = getattr(shapes, "cover", {})
    covered = 0
    sites = []
    ends = []
    per_layer = {}
    for layer, a in shapes.lay.items():
        ov = layer_overlaps(a, same)
        for (p, o), boxes in sorted(ov.items()):
            cls = "net" if kinds[p] == "net" and kinds[o] == "net" else "macro"
            own = cover.get((p, o, layer)) or cover.get((o, p, layer))
            if own:
                rest = [b for b in boxes if not any(r[0] <= b[0] and r[1] <= b[1] and r[2] >= b[2] and r[3] >= b[3] for r in own)]
                covered += len(boxes) - len(rest)
                boxes = rest
            for b in merge_boxes(boxes):
                (ends if own and own_pin_end(b, own, dbu) else sites).append(
                    dict(cls=cls, layer=layer, a=shapes.owners[p], b=shapes.owners[o],
                         bbox_um=[round(v / dbu, 4) for v in b], w_nm=round((b[2] - b[0]) * 1000 / dbu),
                         h_nm=round((b[3] - b[1]) * 1000 / dbu)))
        per_layer[layer] = dict(shapes=len(a) // 5, net=sum(1 for s in sites if s["layer"] == layer and s["cls"] == "net"),
                                macro=sum(1 for s in sites if s["layer"] == layer and s["cls"] == "macro"))
    net = [s for s in sites if s["cls"] == "net"]
    mac = [s for s in sites if s["cls"] == "macro"]
    return dict(schema=SCHEMA, shapes=shapes.count(), shorts=len(net), short_pairs=len({(s["a"], s["b"]) for s in net}),
                macro_overlaps=len(mac), macro_pin_cover=covered, own_pin_end=len(ends),
                own_pin_end_sites=[dict(x, cls="own_pin_end") for x in ends[:max_list]], per_layer=per_layer, sites=net[:max_list], macro_sites=mac[:max_list],
                truncated=len(net) > max_list or len(mac) > max_list, pairs_full=pairs_full(net))


# ---------------------------------------------------------------- database side (inside openroad -python)
def place_rect(inst, x0, y0, x1, y1):
    """a master-frame rectangle on the placed instance (orientation + placed bounding box; dbTransform.apply(Rect) is not
    callable from the openroad -python binding of the asap7lock images: TypeError dbTransform_apply)"""
    m = inst.getMaster()
    w, h = m.getWidth(), m.getHeight()
    f = {"R0": lambda x, y: (x, y), "R180": lambda x, y: (w - x, h - y), "MX": lambda x, y: (x, h - y), "MY": lambda x, y: (w - x, y),
         "R90": lambda x, y: (h - y, x), "R270": lambda x, y: (y, w - x), "MXR90": lambda x, y: (y, x),
         "MYR90": lambda x, y: (h - y, w - x)}[str(inst.getOrient())]
    a, b, bb = f(x0, y0), f(x1, y1), inst.getBBox()
    return (bb.xMin() + min(a[0], b[0]), bb.yMin() + min(a[1], b[1]), bb.xMin() + max(a[0], b[0]), bb.yMin() + max(a[1], b[1]))


LANDING_RULE = 2            # bump when what counts as suspect changes: older results are then not reused
SCANNER_VERSION = 3         # bump when this scanner's CONCLUSION about the same database changes (a new gate, an unchecked read no
                            # longer clean): a stored result without this number, or with another, is not reused -- the database sha
                            # is unchanged by a scanner fix, so only this number tells a vacuous old PASS from a measured one.
                            # 1 = die_pads: an unchecked pad scan is not a clean one (#132).  2 = macro_pin_contact gate (#100).  Absent = scanned before #132.
                            # 3 = regular-wire RECT patches included in occupancy and pin contact (#448).


def suspect_rects(pins, supply, unit=1.0, size=None):
    """CFG7-CLK 12-08: {pin: [rects]} of a macro abstract that cannot be that pin's metal: they cover supply pin metal of their
    layer, or are a block (narrow side > 0.1 um and > twice a narrower rect of the same pin they overlap) that does not sit on a
    face of the macro (size = (width, height)): a face stub is the ordinary pin even when thin shapes hang off it (dsfd_qbank_N
    ck[0], 0.12 x 0.48 um, all core metal).  pins {name:
    [(layer, x0, y0, x1, y1)]}, supply [(layer, ...)], unit = coordinate units per um."""
    by_layer = {}
    for s in supply:
        for i in range(int(s[1] / (5 * unit)), int(s[3] / (5 * unit)) + 1):
            by_layer.setdefault((s[0], i), []).append(s[1:])
    out = {}
    for name, rects in pins.items():
        for x in rects:
            narrow = min(x[3] - x[1], x[4] - x[2])
            face = size is not None and (x[1] <= 0.001 * unit or x[2] <= 0.001 * unit or x[3] >= size[0] - 0.001 * unit or x[4] >= size[1] - 0.001 * unit)
            block = not face and narrow > 0.1 * unit + 1e-9 and any(
                y is not x and y[0] == x[0] and x[1] < y[3] and y[1] < x[3] and x[2] < y[4] and y[2] < x[4]
                and narrow > 2 * min(y[3] - y[1], y[4] - y[2]) for y in rects)
            on_pg = any(x[1] < r[2] and r[0] < x[3] and x[2] < r[3] and r[1] < x[4]
                        for i in range(int(x[1] / (5 * unit)), int(x[3] / (5 * unit)) + 1) for r in by_layer.get((x[0], i), ()))
            if block or on_pg:
                out.setdefault(name, []).append(x)
    return out


def macro_landings(block, seen=None):
    """-> {net name: [(instance, pin, real pin rects placed, suspect rects placed)]} for macro pins with suspect rects"""
    views, out = {}, {}
    for inst in block.getInsts():
        m = inst.getMaster()
        if not m.isBlock():
            continue
        v = views.get(m.getName())
        if v is None:
            pins, sup = {}, []
            for t in m.getMTerms():
                rs = [(g.getTechLayer().getName(), g.xMin(), g.yMin(), g.xMax(), g.yMax()) for mp in t.getMPins() for g in mp.getGeometry()
                      if not g.isVia() and g.getTechLayer() is not None and g.getTechLayer().getName().startswith("M")]
                if str(t.getSigType()) in ("POWER", "GROUND"):
                    sup += rs
                else:
                    pins[t.getName()] = rs
            v = views[m.getName()] = (pins, suspect_rects(pins, sup, unit=block.getDefUnits(), size=(m.getWidth(), m.getHeight())))
        pins, sus = v
        if seen is not None:                                   # denominators: what was looked at, not only what was suspect
            seen["masters"].add(m.getName())
            if sus:
                seen["suspect_masters"].add(m.getName())
            seen["connections"] += sum(1 for it in inst.getITerms() if it.getMTerm().getName() in pins and it.getNet() is not None)
        if not sus:
            continue
        for it in inst.getITerms():
            name, net = it.getMTerm().getName(), it.getNet()
            if name in sus and net is not None:
                def placed(rs):
                    return [(r[0], place_rect(inst, *r[1:])) for r in rs]
                out.setdefault(net.getName(), []).append((inst.getName(), name, placed([x for x in pins[name] if x not in sus[name]]), placed(sus[name])))
    return out


def judge_landings(landings, boxes):
    """boxes {net: [(layer, rect)]} of the routed wire.  A pin is open_on_suspect when its net's wire touches only rects that
    are not pin metal (an unrouted net is left to the connectivity checks)."""
    def touches(rects, wire):
        return any(L == l and r[0] <= b[2] and b[0] <= r[2] and r[1] <= b[3] and b[1] <= r[3] for L, r in rects for l, b in wire)
    checked, bad = 0, []
    for net, pins in landings.items():
        wire = boxes.get(net)
        if not wire:
            continue
        for inst, pin, real, sus in pins:
            checked += 1
            if not touches(real, wire) and touches(sus, wire):
                bad.append(dict(inst=inst, pin=pin, net=net))
    return dict(rule=LANDING_RULE, checked=checked, open_on_suspect=len(bad), first=bad[:20])


CONTACT_RULE = 1            # bump when what counts as a contact changes: older results are then not reused
CONTACT_LIMIT = ("ABUTTED PINS ARE REPORT-ONLY: a macro pin whose own metal touches another macro's pin metal on the same net is "
                 "joined by abutment, is not judged open (counted in abutted_unjudged) and is NOT shown connected to the wire. "
                 "Measured on no abutted database (none was available); the two routed multi-macro databases scanned "
                 "(45,320 connections, 0 opens) are not shown to contain the construct. Not judged either: a pin joined by "
                 "abutment to a block pin, a cell pin or PG metal")


def mark_abutted(contacts, cell=8192):
    """a connected macro pin whose own metal overlaps or abuts the pin metal of a DIFFERENT macro instance on the same net is joined
    to it by abutment: no routed wire has to touch it.  Sets p["abutted"] on both.  Spatial hash, so a clock net with thousands of
    macro pins is not quadratic.  Report-only class: judge_contacts counts these in abutted_unjudged and never fails them."""
    for net, pins in contacts.items():
        if len(pins) < 2:
            continue
        grid = {}
        for i, p in enumerate(pins):
            for ln, r in p["rects"]:
                for gx in range(r[0] // cell, r[2] // cell + 1):
                    for gy in range(r[1] // cell, r[3] // cell + 1):
                        grid.setdefault((ln, gx, gy), []).append((i, r))
        for items in grid.values():
            for a in range(len(items)):
                for b in range(a + 1, len(items)):
                    (i, r), (j, q) = items[a], items[b]
                    if pins[i]["inst"] != pins[j]["inst"] and r[0] <= q[2] and q[0] <= r[2] and r[1] <= q[3] and q[1] <= r[3]:
                        pins[i]["abutted"] = pins[j]["abutted"] = True


def mark_contact(pins, ln, box):
    """one streamed wire box (layer name, (x0, y0, x1, y1)) against the connected macro pins of its net: a pin whose own metal on
    that layer overlaps or abuts the box is touched.  Mutates pins[i]["hit"]."""
    for p in pins:
        if not p["hit"] and any(l == ln and r[0] <= box[2] and box[0] <= r[2] and r[1] <= box[3] and box[1] <= r[3]
                                for l, r in p["rects"]):
            p["hit"] = True


def mark_contact_shape(pins, sh, via_boxes):
    """the wire shape `sh` of a routed net (a plain wire, or a via expanded through via_boxes) against the net's macro pins"""
    if sh.isVia():
        v = sh.getTechVia() or sh.getVia()
        for (ln, x0, y0, x1, y1) in via_boxes(v):
            mark_contact(pins, ln, (sh.xMin() + x0, sh.yMin() + y0, sh.xMin() + x1, sh.yMin() + y1))
    elif sh.getTechLayer() is not None:
        mark_contact(pins, sh.getTechLayer().getName(), (sh.xMin(), sh.yMin(), sh.xMax(), sh.yMax()))


def macro_contacts(block):
    """CFG7-CLOCK-OPEN 12-16 (issue #96): every connected macro pin, with its REAL pin metal placed, so the scan can assert the
    net's wire TOUCHES that metal.

    judge_landings answers the opposite question -- it reports a pin whose wire touches a SUSPECT rect and not pin metal -- and
    macro_landings only records a pin at all when its master currently has suspect rects (`if not sus: continue`).  So a view whose
    false rectangle has since been deleted, routed while it was still there, has no suspects, no landing record and no verdict: the
    check needs the lie still present to detect the consequence of the lie.  This one needs nothing but the pin and the wire.

    -> {net name: [{inst, pin, rects: [(layer, (x0, y0, x1, y1))], hit: False}]} for signal pins of BLOCK masters whose iterm has
    a net.  Only the pin's own metal is stored (no wire boxes), so memory is O(connected macro pins), not O(routed shapes)."""
    views, out = {}, {}
    for inst in block.getInsts():
        m = inst.getMaster()
        if not m.isBlock():
            continue
        v = views.get(m.getName())
        if v is None:
            v = views[m.getName()] = {
                t.getName(): [(g.getTechLayer().getName(), (g.xMin(), g.yMin(), g.xMax(), g.yMax()))
                              for mp in t.getMPins() for g in mp.getGeometry()
                              if not g.isVia() and g.getTechLayer() is not None and g.getTechLayer().getName().startswith("M")]
                for t in m.getMTerms() if str(t.getSigType()) not in ("POWER", "GROUND")}
        for it in inst.getITerms():
            rs = v.get(it.getMTerm().getName())
            net = it.getNet()
            if not rs or net is None:
                continue
            out.setdefault(net.getName(), []).append(dict(
                inst=inst.getName(), pin=it.getMTerm().getName(),
                rects=[(ln, place_rect(inst, *r)) for ln, r in rs], hit=False, abutted=False))
    mark_abutted(out)
    return out


def judge_contacts(contacts, wired):
    """-> the verdict.  A connected macro pin whose net IS routed and whose wire touches none of the pin's own metal is an open,
    whatever the abstract looks like now.  A net with no wire is left to the connectivity checks, as in judge_landings."""
    checked, bad, abutted = 0, [], 0
    for net, pins in sorted(contacts.items()):
        if net not in wired:
            continue
        for p in pins:
            if not p["hit"] and p.get("abutted"):
                abutted += 1                     # joined by abutment to another macro's pin: report-only, never an open
                continue
            checked += 1
            if not p["hit"]:
                bad.append(dict(inst=p["inst"], pin=p["pin"], net=net))
    return dict(rule=CONTACT_RULE, checked=checked, open_no_contact=len(bad), abutted_unjudged=abutted, first=bad[:20],
                limit=CONTACT_LIMIT)


CLOCK_TAP_RE = re.compile(r"^(clk|ck)(_[tc]\d+)?(\[\d+\])?$")
RESET_TAP_RE = re.compile(r"(^|_)(a?rst|reset)(_?n)?(_|\[|$)|^rst_o", re.I)


def die_pads_of(block, unpadded=None, edge=None, head_start=None):
    """CONTENT-KEEPOUT 12-08: the pads the die needs in a block under the added-layer rule, read from the database itself (never from
    a kit's keepout script): PG via-stack sites every 4.32 um (from 2.16, none within 4.411 of the S / N edge) on each vertical M7
    supply strap, and 0.4 um squares over the clock-tap and reset pins.  -> [(x0, y0, x1, y1, 'pg' | 'tap', net, bterm)] dbu
    (net: the tap pin's net, bterm: its port name; both None for a PG site).  unpadded (a list): gets the clock / reset port names the
    rule gives no pad (no M7 box more than 1 um inside the die), so a caller can tell such a port from a missing one; edge (a list):
    those of them that do have an M7 box, i.e. one within the 1 um edge band (TAP-PORTS 12-16: an M7 tap port of the plan that the
    database shows with no M7 box at all has lost its tap pin)"""
    u = block.getDefUnits()
    um = lambda v: int(round(v * u))
    die = block.getDieArea()
    out, straps = [], {}
    for net in block.getNets():
        if net.getSigType() not in ("POWER", "GROUND"):
            continue
        for sw in net.getSWires():
            for b in sw.getWires():
                if not b.isVia() and b.getTechLayer() is not None and b.getTechLayer().getName() == "M7" and b.yMax() - b.yMin() > 4 * (b.xMax() - b.xMin()):
                    straps.setdefault((b.xMin(), b.xMax()), []).append((b.yMin(), b.yMax()))
    for (x0, x1), spans in straps.items():
        y = um(2.16)
        while y <= die.yMax() - um(4.411):
            if y >= um(4.411) and any(a <= y <= b for a, b in spans):
                out.append((x0, y - um(0.10), x1, y + um(0.10), "pg", None, None))
            y += um(4.32)
    for bt in block.getBTerms():
        name = bt.getName()
        if head_start is not None and re.fullmatch(r"start_(?:i|o_[0-9]+)", name):
            boxes = [b for bp in bt.getBPins() for b in bp.getBoxes()]
            if u != 1000 or len(boxes) != 1 or boxes[0].getTechLayer().getName() != "M7":
                raise ValueError("expected one M7 START pin in nm for " + name)
            b = boxes[0]
            head_start[name] = [b.xMin(), b.yMin(), b.xMax(), b.yMax()]
            x = (b.xMin() + b.xMax()) // 2
            for y in (b.yMin() + 200, b.yMax() - 200):
                out.append((x - 200, y - 200, x + 200, y + 200, "tap", bt.getNet().getName(), name))
            continue
        if name.startswith("strap_") or not (CLOCK_TAP_RE.search(name) or RESET_TAP_RE.search(name)):
            continue
        n0, m7 = len(out), False
        for bp in bt.getBPins():
            for b in bp.getBoxes():
                if b.getTechLayer() is None or b.getTechLayer().getName() != "M7":
                    continue
                m7 = True
                if die.xMin() + um(1.0) < b.xMin() and b.xMax() < die.xMax() - um(1.0) and die.yMin() + um(1.0) < b.yMin() and b.yMax() < die.yMax() - um(1.0):
                    x, y = (b.xMin() + b.xMax()) // 2, (b.yMin() + b.yMax()) // 2
                    out.append((x - um(0.2), y - um(0.2), x + um(0.2), y + um(0.2), "tap", bt.getNet().getName() if bt.getNet() is not None else None,
                                name))
        if len(out) == n0:
            if unpadded is not None:
                unpadded.append(name)
            if edge is not None and m7:
                edge.append(name)
    return out


def die_pad_hits(S, pads, layers=("M8", "M9", "M10", "M11")):
    """signal metal of ANOTHER net inside the die pads (a tap pad may hold the tap net's own metal: counted as own_net_excluded)
    -> dict(pg_pads, tap_pads, tap_terms, shapes_checked, pg_hits, tap_hits, own_net_excluded, first); tap_terms: the distinct port
    names that carry a tap pad (TAP-PORTS 12-16: sign-off compares them with the unit's plan tap ports)"""
    B = 2000
    bins = {}
    for p in pads:
        for i in range(p[0] // B, p[2] // B + 1):
            for j in range(p[1] // B, p[3] // B + 1):
                bins.setdefault((i, j), []).append(p)
    got = dict(pg_pads=sum(p[4] == "pg" for p in pads), tap_pads=sum(p[4] == "tap" for p in pads),
               tap_terms=sorted({p[6] for p in pads if p[4] == "tap" and len(p) > 6 and p[6]}), shapes_checked=0, pg_hits=0, tap_hits=0,
               own_net_excluded=0, first=[])
    for layer in layers:
        a = S.lay.get(layer) or ()
        for k in range(0, len(a), 5):
            x0, y0, x1, y1, o = a[k:k + 5]
            if o in S.special or S.owners[o].startswith(("inst:", "<")):
                continue
            got["shapes_checked"] += 1
            under = [p for i in range(x0 // B, x1 // B + 1) for j in range(y0 // B, y1 // B + 1) for p in bins.get((i, j), ())
                     if x0 < p[2] and p[0] < x1 and y0 < p[3] and p[1] < y1]
            hit = next((p for p in under if p[5] != S.owners[o]), None)
            if hit:
                got[hit[4] + "_hits"] += 1
                if len(got["first"]) < 10:
                    got["first"].append(dict(layer=layer, net=S.owners[o], pad=hit[4]))
            elif under:
                got["own_net_excluded"] += 1
    return got


def die_pads_bad(dp):
    """DIE-PADS-UNCHECKED 12-16 (issue #115): -> why this die_pads record is not a clean pad result, or None.

    Clean requires that the scan LOOKED: checked, pad sites found, and shapes examined -- then no hits.  pg_hits == 0 on its own never
    means clean, because an all-zero record is what "nothing to check" also produces.  shapes_checked is compared to 0 rather than tested
    for truth: a record from a scanner predating the field has it ABSENT and probably did look, so absent is not zero."""
    if dp is None:
        return None                     # no pad record at all is not a pad failure; the caller decides whether one was required
    if dp.get("pg_hits") or dp.get("tap_hits"):
        return "foreign signal metal in %d PG site(s) and %d clock / reset pad(s)" % (dp.get("pg_hits") or 0, dp.get("tap_hits") or 0)
    if dp.get("checked") is False:
        return "the pad scan examined no pad site (%s)" % (dp.get("reason") or "unchecked")
    if not dp.get("pg_pads") or not dp.get("tap_pads"):
        return "no PG strap sites or no tap pins found (%s / %s): nothing to check" % (dp.get("pg_pads"), dp.get("tap_pads"))
    if dp.get("shapes_checked") == 0:
        return "no upper-layer shape was examined: the pad scan looked nowhere"
    return None


def die_pads_record(S):
    """DIE-PADS-UNCHECKED 12-16 (issue #115): the die_pads record for a scanned block, which SAYS WHETHER IT LOOKED.

    Until 12-16 an all-zero record was written whenever the block yielded no pad site, and it was byte-indistinguishable from a real clean
    scan to any reader looking at pg_hits -- "nothing to check" read as "nothing wrong".  That matters because the pad scan is the acceptance
    test for die-bay reservation rebuilds, and reserving bays changes what die_pads_of() returns: exactly the case that produced the zeros.
    `checked` is False when nothing was examined, and `reason` then distinguishes the two ways that happens.  A reader must require
    checked AND pg_pads AND tap_pads AND shapes_checked before reading pg_hits == 0 as clean."""
    pads = getattr(S, "die_pads", None)
    got = die_pad_hits(S, pads) if pads else dict(pg_pads=0, tap_pads=0, tap_terms=[], shapes_checked=0,
                                                  pg_hits=0, tap_hits=0, own_net_excluded=0, first=[])
    if getattr(S, "head_start", None) is not None:
        got["head_start_pads_nm"] = S.head_start
    got["checked"] = bool(pads)
    if not pads:
        got["reason"] = ("die pad collection did not run (OT_DIE_PADS was not 1 when this block was scanned): no pad site was examined"
                         if pads is None else
                         "this block yielded no die PG or tap pad site: no pad site was examined")
    got["tap_unpadded_terms"] = sorted(set(getattr(S, "die_pads_unpadded", None) or ()))
    got["tap_edge_terms"] = sorted(set(getattr(S, "die_pads_edge", None) or ()))
    return got


def open_pin_net(term, sigtype, pg_nets):
    """OPEN-PG 12-17 (REVIEW-R78 P4).  The net a pin metal belongs to when its ITerm has NO net in the database.
    A POWER / GROUND pin of a cell whose ITerm was never connected (ECO filler / decap cells inserted after global_connect:
    21,588 of them on hd_lep0N_w base 01914234146b) is still the metal of the supply: it lies on the VDD / VSS rail by design.
    Filing it under the one owner "<open>" read every such pin as a different-net short against its own rail (29,676 'M1 VDD vs
    <open>' on a database the router calls DRC 0).  -> the supply net's name (same name as the pin and of the pin's own type, else
    the only block net of that type), or None when the pin has no unambiguous supply (the caller skips and counts it: an
    unmapped pin is never a silent pass).  Signal pins stay "<open>" (an unconnected signal pin owns metal no net owns).
    term: MTerm name, sigtype: its sig type string, pg_nets: {"POWER": [net names], "GROUND": [net names]}."""
    if sigtype not in ("POWER", "GROUND"):
        return "<open>"
    names = pg_nets.get(sigtype, [])
    if term in names:
        return term
    return names[0] if len(names) == 1 else None


def load_odb(path, macro=True, special=True, S=None, instance_pins=True, die_top=None):
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, path)
    block = db.getChip().getBlock()
    if die_top is not None and block.getName() != die_top:
        raise ValueError("expected die top %r, found %r" % (die_top, block.getName()))
    S = Shapes() if S is None else S
    if hasattr(S, "window"):
        S.window([(b.xMin(), b.yMin(), b.xMax(), b.yMax()) for b in (i.getBBox() for i in block.getInsts() if i.getMaster().isBlock())])
    S.cover = {}                                  # (obstruction owner, net owner, layer) -> that net's pin rects on that instance
    S.die_pads_unpadded, S.die_pads_edge = [], []
    S.head_start = {} if os.environ.get("OT_SCAN_HEAD_START") == "1" else None
    S.die_pads = die_pads_of(block, S.die_pads_unpadded, S.die_pads_edge, S.head_start) if os.environ.get("OT_DIE_PADS") == "1" else None
    via_cache = {}

    def via_boxes(v):
        """the via's layer boxes relative to the lower-left corner of its bounding box"""
        key = v.getName()
        r = via_cache.get(key)
        if r is None:
            bs = [(b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()) for b in v.getBoxes() if b.getTechLayer() is not None]
            ox, oy = min(b[1] for b in bs), min(b[2] for b in bs)
            r = via_cache[key] = [(ln, x0 - ox, y0 - oy, x1 - ox, y1 - oy) for (ln, x0, y0, x1, y1) in bs]
        return r

    seen = dict(masters=set(), suspect_masters=set(), connections=0)
    landings = macro_landings(block, seen) if macro else {}
    landed = {}                                   # net -> routed boxes, kept only for nets on a pin with suspect rects
    keep = [None]
    contacts = macro_contacts(block) if macro else {}
    cwired = set()                                # nets that carry a wire, so an unrouted net is not called open
    touch = [None]                                # the current net's connected macro pins, or None

    def put(sh, oid):
        if touch[0] is not None:                  # positive contact test, streamed: no wire box is retained
            mark_contact_shape(touch[0], sh, via_boxes)
        if keep[0] is not None:
            if sh.isVia():
                v = sh.getTechVia() or sh.getVia()
                keep[0] += [(ln, (sh.xMin() + x0, sh.yMin() + y0, sh.xMin() + x1, sh.yMin() + y1)) for (ln, x0, y0, x1, y1) in via_boxes(v)]
            elif sh.getTechLayer() is not None:
                keep[0].append((sh.getTechLayer().getName(), (sh.xMin(), sh.yMin(), sh.xMax(), sh.yMax())))
        if sh.isVia():
            v = sh.getTechVia()
            if v is None:
                v = sh.getVia()
            x, y = sh.xMin(), sh.yMin()
            for (ln, x0, y0, x1, y1) in via_boxes(v):
                S.add(ln, x + x0, y + y0, x + x1, y + y1, oid)
        else:
            tl = sh.getTechLayer()
            if tl is not None:
                S.add(tl.getName(), sh.xMin(), sh.yMin(), sh.xMax(), sh.yMax(), oid)
    stats = dict(nets=0, wired=0, fixed_wired=0, special=0, macros=0)
    if die_top is not None:
        stats["die_routes"] = {kind: dict(required=0, with_segment=0, missing=[])
                               for kind in ("SIGNAL", "CLOCK")}
    # route-layer census (12-07, AUTO-CLOSE: a hold ECO routed above its kit's MAX_ROUTING_LAYER): {metal layer: signal/clock nets whose
    # ROUTED WIRE (never PG special wire, never a macro shape) touches it}, and the metal layers the block's own pins are on
    wire_layers = {}
    pin_layers = set()
    stats["block_pin_shapes"] = 0
    stats["block_pins"] = 0
    area = block.getDieArea()                       # COORD 12-08: the counter compares it with the die slot
    stats["die_um"] = [(area.xMax() - area.xMin()) / block.getDefUnits(), (area.yMax() - area.yMin()) / block.getDefUnits()]
    for bt in block.getBTerms():                 # the block's own pin metal belongs to the pin's net (PIN-SHORT 12-08)
        bn = bt.getNet()
        oid = S.owner(bn.getName() if bn is not None else "<pin>" + bt.getName())
        if bt.getBPins():
            stats["block_pins"] += 1
            stats.setdefault("block_pin_names", []).append(bt.getName())
        for bp in bt.getBPins():
            for b in bp.getBoxes():
                if b.getTechLayer() is not None:
                    ln = b.getTechLayer().getName()
                    pin_layers.add(ln)
                    add_pin_shape(S, ln, b.xMin(), b.yMin(), b.xMax(), b.yMax(), oid)
                    stats["block_pin_shapes"] += 1
    path, pshape, itr, dec = odb.dbWirePath(), odb.dbWirePathShape(), odb.dbWirePathItr(), odb.dbWireDecoder()
    for net in block.getNets():
        stats["nets"] += 1
        nm = net.getName()
        w = net.getWire()
        has_segment = False
        if w is not None:
            oid = S.owner(nm)
            stats["wired"] += 1
            dec.begin(w)
            if dec.next() == odb.dbWireDecoder.PATH and dec.getWireType() == "FIXED":
                stats["fixed_wired"] += 1
            itr.begin(w)
            used = set()
            keep[0] = landed.setdefault(nm, []) if nm in landings else None
            touch[0] = contacts.get(nm)
            if touch[0] is not None:
                cwired.add(nm)
            while itr.getNextPath(path):
                while itr.getNextShape(pshape):
                    sh = pshape.shape
                    put(sh, oid)
                    if sh.isVia():
                        v = sh.getTechVia() or sh.getVia()
                        used.update(box[0] for box in via_boxes(v))
                    elif sh.getTechLayer() is not None:
                        used.add(sh.getTechLayer().getName())
                        if die_top is not None and not has_segment:
                            has_segment = (sh.getTechLayer().getType() == "ROUTING" and
                                           sh.xMax() > sh.xMin() and sh.yMax() > sh.yMin())
            # dbWirePathItr skips DEF RECT. Python lacks getRect's output arguments,
            # so read the four signed offsets at the RECT opcode and its current point.
            dec.begin(w)
            for _op_index in range(w.length() + 1):
                op = dec.next()
                if op == dec.END_DECODE:
                    break
                if op != dec.RECT:
                    continue
                j = dec.getJunctionId()
                x, y = dec.getPoint()
                dx0, dy0, dx1, dy1 = (w.getData(j + i) for i in range(4))
                layer = dec.getLayer()
                patch = (x + min(dx0, dx1), y + min(dy0, dy1), x + max(dx0, dx1), y + max(dy0, dy1))
                ln = layer.getName()
                used.add(ln)
                S.add(ln, *patch, oid)
                if touch[0] is not None:
                    mark_contact(touch[0], ln, patch)
                if keep[0] is not None:
                    keep[0].append((ln, patch))
                # Patch metal is occupied but does not prove a routed segment.
            else:
                raise RuntimeError("wire decoder exceeded opcode count")
            keep[0] = None
            for ln in used:
                wire_layers[ln] = wire_layers.get(ln, 0) + 1
        if die_top is not None:
            count_die_route(stats["die_routes"], net, has_segment)
        if special:
            for sw in net.getSWires():
                oid = S.owner(nm)
                S.special.add(oid)
                stats["special"] += 1
                for b in sw.getWires():
                    if b.isVia():
                        v = b.getTechVia()
                        if v is None:
                            v = b.getBlockVia()
                        x, y = b.xMin(), b.yMin()
                        for (ln, x0, y0, x1, y1) in via_boxes(v):
                            S.add(ln, x + x0, y + y0, x + x1, y + y1, oid)
                    else:
                        tl = b.getTechLayer()
                        if tl is not None:
                            S.add(tl.getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax(), oid)
    # PIN-SHORT-2 12-08 (REVIEW-R22 B2/B3): every instance pin (standard cell and macro) is metal of its ITerm's net, so a wire,
    # via or strap of another net over it is a SHORT.  An unconnected pin belongs to no net.  Macro obstructions stay class "macro"
    # (an abstract's blanket can surround the net's own pin).
    stats.update(cell_insts=0, cell_pin_shapes=0, macro_pin_shapes=0, macro_obs_shapes=0, instance_pins=bool(instance_pins),
                 open_pg_pins_mapped=0, open_pg_pins_skipped=0, open_signal_pins=0)
    pg_nets = {"POWER": [], "GROUND": []}
    for net in block.getNets():
        if str(net.getSigType()) in pg_nets:
            pg_nets[str(net.getSigType())].append(net.getName())
    mpins = {}                                   # master name -> {term: [(layer, rect)]} in the master frame, routing layers

    def master_pins(m):
        r = mpins.get(m.getName())
        if r is None:
            r = mpins[m.getName()] = {}
            for t in m.getMTerms():
                bs = [(b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()) for mp in t.getMPins() for b in mp.getGeometry()
                      if not b.isVia() and b.getTechLayer() is not None and b.getTechLayer().getType() == "ROUTING"]
                if bs:
                    r[t.getName()] = bs
        return r
    for inst in block.getInsts() if (instance_pins or macro) else ():
        m = inst.getMaster()
        isblk = m.isBlock()
        if isblk and not macro or not isblk and not instance_pins:
            continue
        iname = inst.getName()
        if isblk:
            stats["macros"] += 1
            oid = S.owner("inst:%s:OBS" % iname)
            for b in m.getObstructions():
                tl = b.getTechLayer()
                if tl is None:
                    continue
                S.add(tl.getName(), *place_rect(inst, b.xMin(), b.yMin(), b.xMax(), b.yMax()), oid)
                stats["macro_obs_shapes"] += 1
        else:
            stats["cell_insts"] += 1
        pins = master_pins(m)
        if not pins:
            continue
        key = "macro_pin_shapes" if isblk else "cell_pin_shapes"
        for itm in inst.getITerms():
            bs = pins.get(itm.getMTerm().getName())
            if not bs:
                continue
            n = itm.getNet()
            if n is not None:
                nn = n.getName()
            else:
                mt = itm.getMTerm()
                nn = open_pin_net(mt.getName(), str(mt.getSigType()), pg_nets)
                if nn is None:
                    stats["open_pg_pins_skipped"] += 1
                    continue
                stats["open_pg_pins_mapped" if nn != "<open>" else "open_signal_pins"] += 1
            pid = S.owner(nn)
            for ln, x0, y0, x1, y1 in bs:
                r = place_rect(inst, x0, y0, x1, y1)
                S.add(ln, *r, pid)
                stats[key] += 1
                if isblk:
                    S.cover.setdefault((oid, pid, ln), []).append(r)
    if macro:
        stats["macro_pin_landing"] = dict(judge_landings(landings, landed), macro_masters=len(seen["masters"]),
                                          suspect_masters=len(seen["suspect_masters"]), macro_connections=seen["connections"])
        # the positive form (issue #96): not "no wire on a suspect rect" but "the wire reaches the pin's own metal"
        stats["macro_pin_contact"] = dict(judge_contacts(contacts, cwired),
                                          connected_pins=sum(len(v) for v in contacts.values()), wired_nets=len(cwired))
    stats["wire_layers"] = {k: n for k, n in sorted(wire_layers.items()) if k.startswith("M")}
    try:                                                   # the M4 / M5 spacing table the database really carries (PRL rule: 25 vs stock 24)
        stats["spacing_table"] = {n: db.getTech().findLayer(n).findV55Spacing(24, 20) for n in ("M4", "M5")}
    except Exception:  # noqa: BLE001 - not measured is recorded as absent, never as stock or as PRL
        stats["spacing_table"] = None
    stats["tech_top"] = max((int(x.getName()[1:]) for x in db.getTech().getLayers() if re.fullmatch(r"M[0-9]+", x.getName())), default=0)
    stats["tech_pitch_nm"] = {n: int(round(db.getTech().findLayer(n).getPitch() * 1000 / block.getDefUnits()))
                              for n in ("M10", "M11") if db.getTech().findLayer(n) is not None}
    stats["pin_layers"] = sorted(k for k in pin_layers if k.startswith("M"))
    return S, block.getDefUnits(), stats, block.getName()


# ---------------------------------------------------------------- DEF side (plain python: no database, no container)
def read_tech_lef(path):
    """-> (routing-layer default widths in LEF microns, {via: [(layer, x0, y0, x1, y1) microns]}, {layer: 'ROUTING'|'CUT'|...})"""
    width, vias, ltype = {}, {}, {}
    cur = via = lay = None
    for ln in open(path):
        t = ln.split("#")[0].split()
        if not t:
            continue
        if t[0] == "LAYER" and via is None and len(t) == 2:
            cur = t[1]
        elif t[0] == "TYPE" and cur:
            ltype[cur] = t[1]
        elif t[0] == "WIDTH" and cur and cur not in width:
            width[cur] = float(t[1])
        elif t[0] == "VIA" and len(t) >= 2:
            via, cur = t[1], None
            vias[via] = []
        elif t[0] == "LAYER" and via is not None:
            lay = t[1]
        elif t[0] == "RECT" and via is not None:
            vias[via].append((lay,) + tuple(float(v) for v in t[1:5]))
        elif t[0] == "END":
            if via is not None and len(t) > 1 and t[1] == via:
                via = None
            elif cur is not None and len(t) > 1 and t[1] == cur:
                cur = None
    return width, vias, ltype


def def_pin_rects(tokens):
    """one DEF PINS entry (token list from '-' to ';') -> (net, [(layer, x0, y0, x1, y1)]) placed, all ports"""
    net = tokens[tokens.index("NET") + 1] if "NET" in tokens else "<pin>" + tokens[1]
    out, rects, i, n = [], [], 0, len(tokens)

    def place(x, y, o):
        for ly, a, b, c, d in rects:
            pts = []
            for px, py in ((a, b), (c, d)):
                pts.append({"N": (px, py), "S": (-px, -py), "FN": (-px, py), "FS": (px, -py), "W": (-py, px), "E": (py, -px),
                            "FW": (py, px), "FE": (-py, -px)}[o])
            (ax, ay), (bx, by) = pts
            out.append((ly, x + min(ax, bx), y + min(ay, by), x + max(ax, bx), y + max(ay, by)))
    while i < n:
        k = tokens[i]
        if k == "LAYER":
            j = tokens.index("(", i)
            rects.append((tokens[i + 1], int(tokens[j + 1]), int(tokens[j + 2]), int(tokens[j + 5]), int(tokens[j + 6])))
            i = j + 8
        elif k in ("PLACED", "FIXED", "COVER") and i + 5 < n and tokens[i + 1] == "(":
            place(int(tokens[i + 2]), int(tokens[i + 3]), tokens[i + 5])
            rects = []
            i += 6
        else:
            i += 1
    return net, out


def load_def(lines, tech_lef, special=True, S=None):
    """NETS (+ SPECIALNETS) routing of a DEF as rectangles.  Regular wires: the layer's width (the net's NONDEFAULTRULE /
    TAPERRULE width when one applies), half-width extension at both ends unless the point gives one; RECT patches; vias from the
    DEF VIAS section (fixed RECT vias and VIARULE-generated ones) and the technology LEF.  Special wires: their own width, no
    extension.  -> (Shapes, dbu, stats, design name).  A via with no definition is counted in stats['unknown_vias']: such a
    scan is incomplete and says so."""
    lw, lvias, ltype = read_tech_lef(tech_lef)
    S = Shapes() if S is None else S
    dbu, name = 1000, ""
    stats = dict(nets=0, wired=0, fixed_wired=0, special=0, macros=0, unknown_vias=0, odd_segments=0, block_pin_shapes=0)
    vias, width, ndr = {}, {}, {}
    pin_entry = []
    sect = None
    state = dict(net=None, oid=None, rule=None, fixed=False)
    unknown = {}

    def scale():
        for k, v in lw.items():
            width[k] = int(round(v * dbu))
        for k, rs in lvias.items():
            vias.setdefault(k, [(ly, int(round(a * dbu)), int(round(b * dbu)), int(round(c * dbu)), int(round(d * dbu))) for (ly, a, b, c, d) in rs])

    def gen_via(t):
        """- name + VIARULE r + CUTSIZE w h + LAYERS b c t + CUTSPACING sx sy + ENCLOSURE bx by tx ty [+ ROWCOL r c] [+ ORIGIN x y] [+ OFFSET ..]"""
        g = lambda k, n: [int(v) for v in t[t.index(k) + 1:t.index(k) + 1 + n]] if k in t else None  # noqa: E731
        cw, ch = g("CUTSIZE", 2)
        sx, sy = g("CUTSPACING", 2)
        bx, by, tx, ty = g("ENCLOSURE", 4)
        rc = g("ROWCOL", 2) or [1, 1]
        ox, oy = g("ORIGIN", 2) or [0, 0]
        off = g("OFFSET", 4) or [0, 0, 0, 0]
        i = t.index("LAYERS")
        bot, _cut, top = t[i + 1:i + 4]
        W = rc[1] * cw + (rc[1] - 1) * sx
        H = rc[0] * ch + (rc[0] - 1) * sy
        return [(bot, ox + off[0] - W // 2 - bx, oy + off[1] - H // 2 - by, ox + off[0] + (W + 1) // 2 + bx, oy + off[1] + (H + 1) // 2 + by),
                (top, ox + off[2] - W // 2 - tx, oy + off[3] - H // 2 - ty, ox + off[2] + (W + 1) // 2 + tx, oy + off[3] + (H + 1) // 2 + ty)]

    def put_via(vn, x, y, layer):
        rs = vias.get(vn)
        if rs is None:
            stats["unknown_vias"] += 1
            unknown[vn] = unknown.get(vn, 0) + 1
            return layer
        other = layer
        for (ly, a, b, c, d) in rs:
            S.add(ly, x + a, y + b, x + c, y + d, state["oid"])
            if ly != layer and ltype.get(ly, "ROUTING") == "ROUTING":
                other = ly
        return other

    def path(t, spec):
        """t: tokens after ROUTED / FIXED / COVER / NEW"""
        layer = t[0]
        i = 1
        w = width.get(layer, 0)
        if spec:
            w = int(t[1])
            i = 2
        else:
            r = state["rule"]
            if i < len(t) and t[i] == "TAPER":
                i += 1
                r = None
            elif i < len(t) and t[i] == "TAPERRULE":
                r = t[i + 1]
                i += 2
            if r is not None and r in ndr and layer in ndr[r]:
                w = ndr[r][layer]
        h = w // 2
        px = py = pext = None
        n = len(t)
        while i < n:
            k = t[i]
            if k == "(":
                j = t.index(")", i)
                xs, ys = t[i + 1], t[i + 2]
                x = px if xs == "*" else int(xs)
                y = py if ys == "*" else int(ys)
                ext = int(t[i + 3]) if j - i == 4 else (0 if spec else h)
                if px is not None and (x != px or y != py):
                    if y == py:
                        a, ea, b, eb = (px, pext, x, ext) if px < x else (x, ext, px, pext)
                        S.add(layer, a - ea, y - h, b + eb, y + (w - h), state["oid"])
                    elif x == px:
                        a, ea, b, eb = (py, pext, y, ext) if py < y else (y, ext, py, pext)
                        S.add(layer, x - h, a - ea, x + (w - h), b + eb, state["oid"])
                    else:
                        stats["odd_segments"] += 1
                px, py, pext = x, y, ext
                i = j + 1
            elif k == "RECT":
                j = t.index(")", i)
                a, b, c, d = (int(v) for v in t[i + 2:i + 6])
                if px is not None:
                    S.add(layer, px + a, py + b, px + c, py + d, state["oid"])
                i = j + 1
            elif k == "VIRTUAL":
                j = t.index(")", i)
                xs, ys = t[i + 2], t[i + 3]
                px = px if xs == "*" else int(xs)
                py = py if ys == "*" else int(ys)
                i = j + 1
            elif k == "MASK":
                i += 2
            elif k == "+":                       # + SHAPE x (special wiring)
                i += 3 if i + 1 < n and t[i + 1] == "SHAPE" else 1
            elif k in ("DO", ";"):
                break
            else:
                if px is not None:
                    layer = put_via(k, px, py, layer)
                    if not spec:
                        w = width.get(layer, 0)
                        r = state["rule"]
                        if r is not None and r in ndr and layer in ndr[r]:
                            w = ndr[r][layer]
                        h = w // 2
                i += 1

    scale()
    cur_ndr = None
    for ln in lines:
        if sect is None:
            if ln.startswith("UNITS DISTANCE MICRONS"):
                dbu = int(ln.split()[3])
                scale()
            elif ln.startswith("DESIGN "):
                name = ln.split()[1]
            elif ln.startswith("VIAS "):
                sect = "VIAS"
            elif ln.startswith("NONDEFAULTRULES "):
                sect = "NDR"
            elif ln.startswith("PINS "):
                sect = "PINS"
            elif ln.startswith("SPECIALNETS "):
                sect = "SNETS"
                state.update(net=None, oid=None)
            elif ln.startswith("NETS "):
                sect = "NETS"
                state.update(net=None, oid=None)
            continue
        if ln.startswith("END "):
            sect = None
            continue
        t = ln.split()
        if not t:
            continue
        if sect == "PINS":
            if t[0] == "-":
                pin_entry = []
            pin_entry += t
            if t[-1] == ";":
                net, rects = def_pin_rects(pin_entry)
                oid = S.owner(net)
                stats["block_pins"] = stats.get("block_pins", 0) + 1
                stats.setdefault("block_pin_names", []).append(pin_entry[1] if len(pin_entry) > 1 else net)
                for ly, a, b, c, d in rects:
                    add_pin_shape(S, ly, a, b, c, d, oid)
                    stats["block_pin_shapes"] += 1
                pin_entry = []
            continue
        if sect == "VIAS":
            if t[0] == "-":
                if "VIARULE" in t:
                    try:
                        vias[t[1]] = gen_via(t)
                    except (ValueError, TypeError):
                        pass
                else:
                    rs = []
                    for i, k in enumerate(t):
                        if k == "RECT":
                            rs.append((t[i + 1], int(t[i + 3]), int(t[i + 4]), int(t[i + 7]), int(t[i + 8])))
                    vias[t[1]] = rs
        elif sect == "NDR":
            if t[0] == "-":
                cur_ndr = t[1]
                ndr[cur_ndr] = {}
            elif t[0] == "+" and len(t) >= 5 and t[1] == "LAYER" and t[3] == "WIDTH":
                ndr[cur_ndr][t[2]] = int(t[4])
        else:
            spec = sect == "SNETS"
            if spec and not special:
                continue
            if t[0] == "-":
                state.update(net=t[1], oid=None, rule=None, fixed=False)
                stats["nets" if not spec else "special"] += 1
            if "NONDEFAULTRULE" in t:
                state["rule"] = t[t.index("NONDEFAULTRULE") + 1]
            k = None
            for i, tok in enumerate(t):
                if tok in ("ROUTED", "FIXED", "COVER", "NOSHIELD") and i and t[i - 1] == "+":
                    k = i + 1
                    if state["oid"] is None:
                        state["oid"] = S.owner(state["net"])
                        if spec:
                            S.special.add(state["oid"])
                        else:
                            stats["wired"] += 1
                            if tok == "FIXED":
                                stats["fixed_wired"] += 1
                    break
            if k is None and t[0] == "NEW" and state["oid"] is not None:
                k = 1
            if k is not None:
                path(t[k:], spec)
            elif spec and t[0] == "+" and len(t) > 2 and t[1] == "RECT" and state["net"]:
                if state["oid"] is None:
                    state["oid"] = S.owner(state["net"])
                    S.special.add(state["oid"])
                S.add(t[2], int(t[4]), int(t[5]), int(t[8]), int(t[9]), state["oid"])
    stats["unknown_via_names"] = dict(sorted(unknown.items(), key=lambda kv: -kv[1])[:10])
    return S, dbu, stats, name


def load_rects(path):
    S = Shapes()
    for ln in open(path):
        f = ln.split()
        if len(f) < 6 or f[0].startswith("#"):
            continue
        S.add(f[0], int(f[1]), int(f[2]), int(f[3]), int(f[4]), S.owner(f[5]))
    return S


MIN_WIRED_FRAC = 0.5  # default: a routed database has well over half of its nets wired


def wired_verdict(stats, source, min_frac=MIN_WIRED_FRAC, allow_unrouted=False):
    """None when the scan may stand, else the reason it must not read as a clean route (odb / def sources only)"""
    if source == "rects" or allow_unrouted:
        return None
    nets, wired = stats.get("nets", 0), stats.get("wired", 0)
    if not nets:
        return "the database has 0 nets: nothing was inspected (empty or wrong input)"
    if nets and not wired:
        return "0 of %d nets are wired: the database is not routed" % nets
    if nets and wired < min_frac * nets:
        return "%d of %d nets are wired, under --min-wired-frac %g" % (wired, nets, min_frac)
    return None


PIN_CLASSES = (("clock", re.compile(r"(^|_)(clk|clock|ck)([_\[0-9]|$)", re.I)), ("reset", re.compile(r"(rst|reset)", re.I)),
               ("power", re.compile(r"^(vdd|vss|vpwr|vgnd|gnd|vdda|vssa)", re.I)), ("control", re.compile(r"(^|_)ft_[io]|^(start|ft_|mp_isl|en($|[_\[])|ctl|ctrl|valid|ready|scan|test)", re.I)))


def pin_class(name):
    return next((c for c, rx in PIN_CLASSES if rx.search(name)), "other")


def pin_key(p):
    """plan pin -> BTerm name: bus[bit], or the bare bus name for a scalar port (bit None)  (as pin_audit.pin_key)"""
    return p["bus"] if p.get("bit") is None else "%s[%s]" % (p["bus"], p["bit"])


def named_pin_check(names, rows):
    """-> dict(missing, extras {class: [names]}).  NAMED comparison: every pins.json pin must be a block pin of the database; a bare scalar
    and its single-bit vector spelling (x <-> x[0]) are the same pin.  Everything else in the database is an extra, listed by class so an
    unexpected data pin ('other') is visible."""
    have = set(names)
    want = {pin_key(p) for p in rows}
    missing = []
    for w in sorted(want):
        if w in have:
            continue
        alt = w[:-3] if w.endswith("[0]") else w + "[0]"
        if alt in have and alt not in want:
            continue
        missing.append(w)
    used = want | {n for w in want for n in (w[:-3] if w.endswith("[0]") else w + "[0]",)}
    extras = {}
    for n in sorted(have - used):
        extras.setdefault(pin_class(n), []).append(n)
    return dict(missing=missing, extras=extras)


def pin_count_verdict(stats, expect):
    """-> (line, reason): 'pins expected N / inspected M' and None, or 'COUNT-MISMATCH' / 'VACUOUS'.  expect = a pins.json row list (NAMED check: any
    expected name missing from the database fails; extras are printed by class clock / reset / control / power / other), an int (count only: fewer
    pins read than N fails; the kit pins.json lists DATA pins only, so a good database holds more), or None (counts only)."""
    got = stats.get("block_pins", 0)
    rows = expect if isinstance(expect, list) else None
    n = len(rows) if rows is not None else expect
    line = "pins expected %s / inspected %d" % ("-" if n is None else n, got)
    if not got:
        return line, "VACUOUS"
    if rows is not None and stats.get("block_pin_names"):
        r = named_pin_check(stats["block_pin_names"], rows)
        ex = r["extras"]
        if ex:
            line += " (extra %d: %s)" % (sum(map(len, ex.values())), ", ".join("%s %d" % (c, len(v)) for c, v in sorted(ex.items())))
            if ex.get("other"):
                line += " UNEXPECTED-NAMES " + " ".join(ex["other"][:20])
        if r["missing"]:
            return line + " MISSING %d: %s" % (len(r["missing"]), " ".join(r["missing"][:20])), "COUNT-MISMATCH"
        return line, None
    if n is not None and got > n:
        line += " (extra %d: clock / reset / control pins not in the list)" % (got - n)
    if n is not None and got < n:
        return line, "COUNT-MISMATCH"
    return line, None


def expected_pins(a_expect, pins_json):
    """--expect-pins N (count), else the rows of a kit pins.json (a list, or a dict holding a 'pins' list: NAMED check); None when neither is given"""
    if a_expect is not None:
        return a_expect
    if pins_json:
        d = json.load(open(pins_json))
        return d["pins"] if isinstance(d, dict) else d
    return None


def count_die_route(routes, net, has_segment):
    row = routes.get(str(net.getSigType()))
    if row is None or net.getITermCount() + net.getBTermCount() < 2:
        return
    row["required"] += 1
    if has_segment:
        row["with_segment"] += 1
    elif len(row["missing"]) < 20:
        row["missing"].append(net.getName())


def die_scope(stats):
    issues = []
    routes = stats["die_routes"]
    if not sum(r["required"] for r in routes.values()):
        issues.append("no multi-terminal signal or clock nets")
    for kind, row in routes.items():
        if row["with_segment"] != row["required"]:
            issues.append("%s segments on %d of %d nets" % (kind, row["with_segment"], row["required"]))
    if stats["macros"]:
        issues.append("BLOCK instances with abstract views only: %d" % stats["macros"])
    return issues


def die_digest(path):
    import hashlib
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4 * 1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("db", nargs="?")
    ap.add_argument("--rects")
    ap.add_argument("--def", dest="deff", help="routed DEF ('-' = stdin) instead of a database; needs --tech-lef")
    ap.add_argument("--tech-lef")
    ap.add_argument("--out")
    ap.add_argument("--dbu", type=int, default=1000)
    ap.add_argument("--max-list", type=int, default=2000)
    ap.add_argument("--no-macro", action="store_true")
    ap.add_argument("--no-special", action="store_true")
    ap.add_argument("--no-instance-pins", action="store_true", help="do not load standard-cell pins (never for a record scan)")
    ap.add_argument("--die-pads", action="store_true", help="added-layer kits: no signal metal on M8 / M9 inside the die's PG sites and tap pads")
    ap.add_argument("--macro-only", action="store_true", help="only what lies over a hard macro (fleet check, not the record scan)")
    ap.add_argument("--pins-only", action="store_true", help="block pins against every other-net shape and pin only (low memory)")
    ap.add_argument("--expect-pins", type=int, help="block pins the scan must have read (else exit 3, FAIL COUNT-MISMATCH)")
    ap.add_argument("--pins-json", help="kit pins.json (list of pins, or {'pins': [...]}): its row count is the expected pin count")
    ap.add_argument("--min-wired-frac", type=float, default=MIN_WIRED_FRAC, help="exit 3 (FAIL VACUOUS) when fewer than this share of the nets have a wire (default 0.5)")
    ap.add_argument("--fail-exit", action="store_true", help="exit 1 when shorts or macro crossings > 0 (default: 0 = scanned, read the JSON)")
    ap.add_argument("--allow-unrouted", action="store_true", help="scan a database with 0 wired nets (power grid only); recorded")
    ap.add_argument("--die-top", help="require complete die scan scope for this top block (DIE_SHORT_SCOPE.md)")
    ap.add_argument("--die-sha256", help="expected merged die ODB digest, required with --die-top")
    a = ap.parse_args(argv)
    if a.die_top is not None or a.die_sha256 is not None:
        if not a.die_top or not a.db or not re.fullmatch("[0-9a-f]{64}", a.die_sha256 or ""):
            ap.error("die scan needs DB.odb, --die-top NAME and --die-sha256 HASH")
        if (a.rects is not None or a.deff is not None or a.no_macro or a.no_special or a.no_instance_pins
                or a.pins_only or a.macro_only or a.allow_unrouted or not MIN_WIRED_FRAC <= a.min_wired_frac <= 1):
            ap.error("die scan requires full ODB geometry and wired checks")
        a.fail_exit = True
    t0 = time.time()
    if a.die_pads:
        os.environ["OT_DIE_PADS"] = "1"
    try:
        if a.rects:
            S, dbu, stats, name = load_rects(a.rects), a.dbu, {}, a.rects
        elif a.deff:
            fh = sys.stdin if a.deff == "-" else open(a.deff, errors="replace")
            S, dbu, stats, name = load_def(fh, a.tech_lef, special=not a.no_special, S=PinSink() if a.pins_only else None)
        elif a.db:
            if a.die_top and die_digest(a.db) != a.die_sha256:
                raise ValueError("die ODB digest mismatch")
            S, dbu, stats, name = load_odb(a.db, macro=not a.no_macro, special=not a.no_special, S=PinSink() if a.pins_only else MacroSink() if a.macro_only else None,
                                            instance_pins=not (a.no_instance_pins or a.pins_only or a.macro_only),
                                            **({"die_top": a.die_top} if a.die_top else {}))
            if a.die_top and die_digest(a.db) != a.die_sha256:
                raise ValueError("die ODB changed during extraction")
        else:
            ap.error("DB.odb or --rects FILE")
        t1 = time.time()
        if not S.count():
            raise ValueError("no routed shape read from %s: nothing was scanned" % (a.db or a.deff or a.rects))
        if a.pins_only and a.rects:
            raise ValueError("--pins-only needs a database or DEF")
        if a.pins_only and not stats.get("block_pin_shapes"):
            raise ValueError("no block pin shape read: nothing was checked")
        rep = S.report(dbu=dbu, max_list=a.max_list) if a.pins_only else scan(S, dbu=dbu, max_list=a.max_list)
    except Exception as exc:  # noqa: BLE001 - a scan that did not run must never read as zero shorts
        print("ODB_SHORT_SCAN FAILED %s: %s" % (type(exc).__name__, exc), flush=True)
        import traceback
        traceback.print_exc()
        return 2
    rep.update(block=name, db=a.db or a.deff or a.rects, scanner_version=SCANNER_VERSION, source="def" if a.deff else ("rects" if a.rects else "odb"), stats=stats, load_s=round(t1 - t0, 1), scan_s=round(time.time() - t1, 1))
    if a.macro_only:
        rep["mode"] = "macro-only"
    if a.die_pads:
        stats["die_pads"] = die_pads_record(S)
    unrouted = wired_verdict(stats, rep["source"], a.min_wired_frac, a.allow_unrouted)
    pin_line, pin_bad = pin_count_verdict(stats, expected_pins(a.expect_pins, a.pins_json)) if "block_pins" in stats else (None, None)
    if pin_line:
        print("ODB_SHORT_SCAN %s %s%s" % (name, pin_line, " FAIL " + pin_bad if pin_bad else ""), flush=True)
    rep.update(unrouted=unrouted, allow_unrouted=bool(a.allow_unrouted))
    if a.die_top:
        issues = die_scope(stats)
        if unrouted:
            issues.append(unrouted)
        if pin_bad == "COUNT-MISMATCH":
            issues.append(pin_line)
        rep.update(schema="opentallas.die_short_diagnostic.v1", die_sha256=a.die_sha256, scope_issues=issues)
        print("ODB_SHORT_SCAN DIE-SCOPE", name, json.dumps(issues or ["geometry only"]), flush=True)
    if a.out:
        with open(a.out, "w") as fh:
            json.dump(rep, fh, indent=1)
            fh.write("\n")
    print("ODB_SHORT_SCAN %s shapes %d shorts %d (pairs %d) macro_overlaps %d wired %s of %s nets load %.0fs scan %.0fs"
          % (name, rep["shapes"], rep["shorts"], rep["short_pairs"], rep["macro_overlaps"], stats.get("wired", "-"),
             stats.get("nets", "-"), rep["load_s"], rep["scan_s"]), flush=True)
    for s in rep["sites"][:40]:
        print("  SHORT %s %s | %s  (%.4f %.4f)-(%.4f %.4f) um  %dx%d nm" % (s["layer"], s["a"], s["b"], *s["bbox_um"], s["w_nm"], s["h_nm"]))
    loaded = {k: stats.get(k) for k in ("wired", "special", "block_pin_shapes", "macros", "macro_pin_shapes", "macro_obs_shapes",
                                        "cell_insts", "cell_pin_shapes", "open_pg_pins_mapped", "open_pg_pins_skipped", "open_signal_pins", "unknown_vias") if k in stats}
    print("ODB_SHORT_SCAN LOADED %s %s" % (name, json.dumps(loaded)), flush=True)
    if a.die_top and issues:
        print("ODB_SHORT_SCAN INCOMPLETE DIE SCOPE", name, flush=True)
        return 3
    if unrouted:
        print("ODB_SHORT_SCAN FAIL VACUOUS %s: %s; the shorts count above is NOT a result" % (name, unrouted), flush=True)
        print("ODB_SHORT_SCAN UNROUTED %s: %s; the shorts count above is NOT a result" % (name, unrouted), flush=True)
        return 3
    if pin_bad and (a.pins_only or pin_bad == "COUNT-MISMATCH"):
        print("ODB_SHORT_SCAN FAIL %s %s: %s; the shorts count above is NOT a result" % (pin_bad, name, pin_line), flush=True)
        return 3
    if stats.get("unknown_vias"):
        print("ODB_SHORT_SCAN INCOMPLETE %s: %d vias have no definition; not a clean result" % (name, stats["unknown_vias"]), flush=True)
        return 3
    opens = (stats.get("macro_pin_landing") or {}).get("open_on_suspect", 0)
    if opens:
        print("ODB_SHORT_SCAN OPEN %s: %d macro pin connections end on abstract metal that is not pin metal" % (name, opens), flush=True)
    ab = (stats.get("macro_pin_contact") or {}).get("abutted_unjudged", 0)
    if ab:
        print("ODB_SHORT_SCAN ABUTTED-UNJUDGED %s: %d macro pin(s) touch another macro's pin on their net and no wire; "
              "REPORT-ONLY, not an open and not shown connected to the wire" % (name, ab), flush=True)
    noc = (stats.get("macro_pin_contact") or {}).get("open_no_contact", 0)
    if noc:
        c = stats["macro_pin_contact"]
        print("ODB_SHORT_SCAN NO-CONTACT %s: %d of %d routed macro pin connection(s) have no wire on the pin's own metal: %s"
              % (name, noc, c["checked"], ", ".join("%s %s (%s)" % (b["inst"], b["pin"], b["net"]) for b in c["first"][:6])), flush=True)
        print("ODB_SHORT_SCAN NO-CONTACT LIMIT %s: %s" % (name, CONTACT_LIMIT), flush=True)
    dp = stats.get("die_pads")
    if dp is not None:
        print("ODB_SHORT_SCAN DIE-PADS %s: %d PG sites, %d tap pads, %d upper-layer shapes checked, %d of the tap net itself excluded; foreign metal inside: %d / %d"
              % (name, dp["pg_pads"], dp["tap_pads"], dp["shapes_checked"], dp["own_net_excluded"], dp["pg_hits"], dp["tap_hits"]), flush=True)
        if not dp.get("checked"):
            print("ODB_SHORT_SCAN DIE-PADS-UNCHECKED %s: %s; this is NOT a clean pad result"
                  % (name, dp.get("reason") or "no pad site was examined"), flush=True)
    # A pad record is clean only when it looked: sites AND shapes examined, then no hits.  shapes_checked joins the gate because pads
    # with zero upper-layer shapes examined is also "looked nowhere" (issue #115); pg_hits == 0 alone never means clean.
    pad_bad = die_pads_bad(dp)
    return 1 if a.fail_exit and (rep["shorts"] or rep["macro_overlaps"] or opens or noc or pad_bad) else 0


if __name__ == "__main__":
    import os
    args = sys.argv[1:]
    if args and args[0] == "--":
        args = args[1:]
    if os.environ.get("OT_SHORT_SCAN_ARGS"):          # openroad -python passes no script arguments in every build
        args = os.environ["OT_SHORT_SCAN_ARGS"].split()
    rc = main(args)
    sys.stdout.flush()
    os._exit(rc)
