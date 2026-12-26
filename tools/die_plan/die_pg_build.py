#!/usr/bin/env python3
"""die_pg_build: write the die power grid of a stitched die ODB that has NO supply nets, on the routing reservations it carries.

HEAD-DIEPG / TOOL-DIEPG 12-06.  The die router sees the plan's die.pg.grid only as die-long M8 and die-tall M9 routing
dbObstructions; the routed database therefore has no VDD / VSS metal.  This tool turns those reservations into the grid
directly in OpenDB (HEAD die: 8,211 M8 + 1,024 M9 stripes, 4.2 M M8-M9 and 2.4 M M7-M8 vias, about 4 min):
  lattice   per layer, the reservations are grouped by width and must form ONE regular lattice (width, half-pitch, first
            centre).  Nets alternate; the lowest stripe is VDD.  With a plan, every reservation must sit on a die.pg.grid
            row (centres offset_um + n * pitch_um / 2, net nets[n % 2]) and the net parity is the plan's.  Any other
            obstruction stops the run unless keep-other is asked for (then it is left untouched and counted).
  nets      VDD / VSS special nets with one block terminal each, a FIRM pin shape on every M9 stripe of the net.
  stripes   exactly on the reservations.  M8 stripes are cut around block M8 obstructions / M8 signal pins and around the
            listed signal intrusions; a piece without an M9 crossing is dropped.  Block M9 metal under a stripe is refused, except
            for the masters of PG_M9_CUT (default: the KV PHY bridges dp_kv3_bb_phy_*, whose abstracts carry their real M9
            signal wires): there the M9 stripe is cut along its whole width over each block M9 shape (obstruction or signal
            pin), pieces without a same-net M8 via are dropped and every remaining piece gets its own terminal pin.  The
            written M9 boxes are checked against all block M9 metal.  PG_M9_CUT=none keeps the refusal for every master.
            For the same masters an M8 stripe that their M8 metal interrupts gets a BYPASS segment of the same net in a
            free band between the die stripes (within one half-pitch, full width, narrower if only that fits), from the
            nearest same-net M9 stripe left of the block to the nearest one right of it (one side if the other is blocked),
            clear of all block M8 metal and listed intrusions; M7-M8 and M8-M9 vias land on it like on a stripe.
  vias      M8-M9 at every same-net crossing a piece covers across the whole M9 width; M7-M8 from every block M7 supply pin
            rectangle to the same-net M8 stripes it crosses (first, every K-th, last; all of them when only one or two).
  then      the reservation obstructions are removed.  die_pg_build_gc.tcl (run next) stores the global-connect rules and
            connects every supply ITerm.  die_pg_macro_psm.tcl is the macro-only PSM diagnostic of the result.
  domains   (DIE-S1-OTHERS 12-07, needs the plan) a block supply pin named after a die.pg.domains power net (VDDPHY, VDDPHY_SW,
            ...: S81 SerDes windows, KV sys PHYs) is NOT core VDD: it gets its own special POWER net and block terminal, its
            ITerms are connected by die_pg_build_gc.tcl, and it gets NO die metal and no via (never relabelled to VDD; the
            VSS pins of the same block are strapped as usual).  stats domain_nets lists masters / instances / rectangles.
            Without a plan (or for a name the plan does not declare) such a pin stops the run, as before.
It does NOT power cells outside block supply pins (die-level standard cells are only listed), does not build the METAL of the
plan's die.pg.domains grids (the domain nets stay open at die level and pg_connectivity says so), and is not the sign-off check
(pg_connectivity.py).  Block supply pins that get no via are counted.

  PG_IN=merged.odb PG_OUT=pg_geom.odb PG_STATS=pg_stats.json [PG_K=8] [PG_EXTRA_CUTS=cuts.json] [PG_PLAN=die_plan.json]
      [PG_M9_CUT=<regex of master names>|none] [PG_KEEP_OTHER=1] [PG_REAL_PINS=real_pg_pins.json [PG_REAL_PINS_MODE=override]
      [PG_REAL_PINS_MAX_NO_METAL=N]] openroad -no_init -python -exit die_pg_build.py
  PG_GC_IN=pg_geom.odb PG_GC_OUT=die_pg.odb [PG_GC_DEF=die_pg.def] openroad -no_init -exit die_pg_build_gc.tcl
  OT_DIE_PG_ARGS="--plan die_plan.json --keep-other" is the argument form (openroad -python takes no argv).
PG_REAL_PINS (HEAD-BLOCKRAIL 12-06: the HEAD die abstracts carried VDD/VSS M7 swapped against the real blocks): JSON
{master: {"VDD": [[x0, y0, x1, y1] dbu, master frame], "VSS": [...], "sha256": ...}} of the real blocks' M7 supply metal.
The database masters are never rewritten (OpenROAD 26Q3 cannot delete master pin boxes: odb.dbBox.destroy is a no-op).
  verify (default)           every block master's supply M7 pin rectangles are compared with the real metal (counts of
                             same-net / other-net / no real metal per master, stats real_pins).  Any other-net overlap, more
                             than PG_REAL_PINS_MAX_NO_METAL (default 0) rectangles of a master with no real metal under
                             them, or a master without an entry, stops the run: exit non-zero, no output database (the
                             stats file holds the comparison and "error").
  PG_REAL_PINS_MODE=override M7-M8 via sites come from (real same-net rect) x (database supply-pin rect of either net); a
                             master without an entry takes its two pins swapped (ESTIMATE).  The database masters still
                             carry the wrong pins, so the stats say candidate: false.  The proper path is a die database
                             built on real abstracts.
PG_EXTRA_CUTS: JSON list of die-frame [x0, y0, x1, y1] dbu boxes of signal metal measured inside an M8 reservation.
Everything above build() is pure geometry in dbu, importable without odb (test_die_pg_build.py).
"""
import argparse
import bisect
import collections
import json
import os
import re
import shlex
import sys
import time

SCHEMA = "opentallas.die_pg_build.v1"
NETS = ("VDD", "VSS")
LAYERS = ("M8", "M9")
CLR = 80                  # dbu clearance kept between an M8 stripe and block M8 metal
EXTRA_XCLR = 200          # dbu clearance along the stripe at a listed signal intrusion
M9_SIDE_CLR = 1000        # dbu: a die M9 stripe (12.96 um) beside a long block M9 wire needs 1.0 um (ASAP7 wide-metal table)
M9_CUT_DEFAULT = r"dp_kv3_bb_phy_(EN|WN|ES|WS)_\d+__\d+"
ORIENTS = ("R0", "MY", "MX", "R180")


class PgError(Exception):
    """the input cannot be handled; nothing is written"""


class Lattice(collections.namedtuple("Lattice", "layer width half_pitch first count phase")):
    """regular stripe lattice of one layer (dbu).  Stripe i: centre first + i * half_pitch, net NETS[(i + phase) % 2]"""

    @property
    def half_width(self):
        return self.width // 2

    def centre(self, i):
        return self.first + i * self.half_pitch

    def net(self, i):
        return NETS[(i + self.phase) % 2]

    def of_net(self, net):
        return range((NETS.index(net) - self.phase) % 2, self.count, 2)

    def index_range(self, lo, hi):
        """indices (a superset, clipped to the lattice) of the stripes that can touch the band [lo, hi]"""
        hw = self.half_width
        return range(max(0, (lo - hw - self.first) // self.half_pitch - 1),
                     min(self.count - 1, (hi + hw - self.first) // self.half_pitch + 1) + 1)


def plan_rows(plan):
    """die.pg.grid rows of a die plan (dict) -> {layer: dict(width, half_pitch, offset, nets)} in dbu (1 nm)"""
    rows = {}
    try:
        grid = plan["die"]["pg"]["grid"]
        for r in grid:
            if r["layer"] not in LAYERS:
                continue
            if r["layer"] in rows:
                raise PgError("plan: more than one die.pg.grid row for %s" % r["layer"])
            nets = tuple(r["nets"])
            if sorted(nets) != sorted(NETS):
                raise PgError("plan: die.pg.grid %s nets %s are not %s" % (r["layer"], list(nets), list(NETS)))
            pitch = round(r["pitch_um"] * 1000)
            if pitch % 2:
                raise PgError("plan: die.pg.grid %s pitch %s is not a multiple of 2 nm" % (r["layer"], r["pitch_um"]))
            rows[r["layer"]] = dict(width=round(r["width_um"] * 1000), half_pitch=pitch // 2,
                                    offset=round(r["offset_um"] * 1000), nets=nets)
    except (KeyError, TypeError) as e:
        raise PgError("plan: no usable die.pg.grid (%r)" % (e,))
    missing = [l for l in LAYERS if l not in rows]
    if missing:
        raise PgError("plan: die.pg.grid has no row for %s" % ", ".join(missing))
    return rows


def plan_domain_nets(plan):
    """{power net: [domain name, ...]} of the die.pg.domains supplies of a die plan that are not the core VDD.  Every domain
    must name exactly one power net next to VSS (the form of the S81 / KV plans); anything else is refused, not guessed."""
    out = {}
    try:
        domains = (plan["die"]["pg"].get("domains") or []) if plan else []
        for d in domains:
            nets = list(d["nets"])
            power = [n for n in nets if n != "VSS"]
            if "VSS" not in nets or len(power) != 1:
                raise PgError("plan: die.pg.domains %s nets %s are not one power net + VSS" % (d.get("name"), nets))
            if power[0] != "VDD":
                out.setdefault(power[0], []).append(d.get("name"))
    except (KeyError, TypeError, AttributeError) as e:
        raise PgError("plan: unusable die.pg.domains (%r)" % (e,))
    return out


def supply_class(master, pin, domain_nets):
    """'core' for VDD / VSS, 'domain' for a declared domain power net; any other supply pin name stops the run"""
    if pin in NETS:
        return "core"
    if pin in domain_nets:
        return "domain"
    raise PgError("%s: supply pin %s is neither VDD nor VSS%s" % (
        master, pin, " nor a die.pg.domains net (%s)" % ", ".join(sorted(domain_nets)) if domain_nets
        else " (give the plan to accept die.pg.domains nets)"))


def _lattice_of(layer, width, centres, row):
    if width % 2:
        raise PgError("%s: reservation width %d dbu is odd" % (layer, width))
    c = sorted(centres)
    if len(set(c)) != len(c):
        raise PgError("%s: duplicate reservation obstructions" % layer)
    if len(c) < 2 and row is None:
        raise PgError("%s: only %d reservation of width %d: no lattice (give a plan)" % (layer, len(c), width))
    hp = c[1] - c[0] if len(c) > 1 else row["half_pitch"]
    bad = [(a, b) for a, b in zip(c, c[1:]) if b - a != hp]
    if bad or hp <= width:
        raise PgError("%s: reservations of width %d are not a regular lattice: half-pitch %d, %d steps differ%s" % (
            layer, width, hp, len(bad), (", first %d -> %d" % bad[0]) if bad else " (stripes touch)"))
    phase = 0
    if row is not None:
        if (width, hp) != (row["width"], row["half_pitch"]):
            raise PgError("%s: reservations are width %d half-pitch %d, plan says width %d half-pitch %d" % (
                layer, width, hp, row["width"], row["half_pitch"]))
        n, rem = divmod(c[0] - row["offset"], hp)
        if rem:
            raise PgError("%s: first centre %d is not on the plan lattice offset %d + n * %d" % (layer, c[0], row["offset"], hp))
        phase = (n + NETS.index(row["nets"][0])) % 2
    return Lattice(layer, width, hp, c[0], len(c), phase)


def derive_lattice(obstructions, die_w, die_h, plan=None, keep_other=False):
    """obstructions: [(layer, x0, y0, x1, y1)] of the block.  -> ({layer: Lattice}, reservation indices, {layer: others})

    A reservation candidate is a die-long M8 or die-tall M9 box; candidates are grouped by width."""
    rows = plan_rows(plan) if plan is not None else {}
    groups = {l: collections.defaultdict(list) for l in LAYERS}
    other = []
    for i, (layer, x0, y0, x1, y1) in enumerate(obstructions):
        if layer == "M8" and x0 == 0 and x1 == die_w:
            groups[layer][y1 - y0].append((i, y0))
        elif layer == "M9" and y0 == 0 and y1 == die_h:
            groups[layer][x1 - x0].append((i, x0))
        else:
            other.append(i)
    lat, used = {}, []
    for layer in LAYERS:
        g = groups[layer]
        row = rows.get(layer)
        if not g:
            raise PgError("%s: no die-%s reservation obstruction" % (layer, "long" if layer == "M8" else "tall"))
        if row is not None:
            if row["width"] not in g:
                raise PgError("%s: no reservation of the plan width %d (found widths %s)" % (layer, row["width"], sorted(g)))
            width = row["width"]
        elif len(g) == 1:
            width = next(iter(g))
        else:
            raise PgError("%s: die-length obstructions of several widths %s: give a plan to say which are the grid" % (
                layer, {w: len(v) for w, v in sorted(g.items())}))
        other += [i for w, v in g.items() if w != width for i, _lo in v]
        lat[layer] = _lattice_of(layer, width, [lo + width // 2 for _i, lo in g[width]], row)
        used += [i for i, _lo in g[width]]
    kept = dict(collections.Counter(obstructions[i][0] for i in other))
    if other and not keep_other:
        raise PgError("%d obstructions are not grid reservations %s: set PG_KEEP_OTHER=1 to leave them untouched" % (len(other), kept))
    return lat, sorted(used), kept


def place_rect(orient, x0, y0, w, h, r):
    """master-frame rect r -> die frame, for a w x h master whose placed bbox starts at (x0, y0)"""
    if orient == "R0":
        return (x0 + r[0], y0 + r[1], x0 + r[2], y0 + r[3])
    if orient == "MY":
        return (x0 + w - r[2], y0 + r[1], x0 + w - r[0], y0 + r[3])
    if orient == "MX":
        return (x0 + r[0], y0 + h - r[3], x0 + r[2], y0 + h - r[1])
    if orient == "R180":
        return (x0 + w - r[2], y0 + h - r[3], x0 + w - r[0], y0 + h - r[1])
    raise PgError("orientation %s is not handled (%s)" % (orient, ", ".join(ORIENTS)))


def real_entry(entry):
    """the master's real-block record when it lists supply metal on both keys, else None"""
    rd = entry or {}
    if isinstance(rd.get("VDD"), list) and isinstance(rd.get("VSS"), list) and (rd["VDD"] or rd["VSS"]):
        return rd
    return None


def _meet(a, b):
    """positive-area intersection of two rectangles, else None"""
    x0, y0, x1, y1 = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
    return (x0, y0, x1, y1) if x0 < x1 and y0 < y1 else None


def compare_pins(pins, entry):
    """database supply pins {net: [rect]} of a master against its real record -> counts of pin rects that overlap real metal of
    the same net / of the other net / none at all (a rect over both nets counts in both); None without a usable record"""
    rd = real_entry(entry)
    if rd is None:
        return None
    out = dict(same=0, other=0, no_real=0)
    for n, m in (NETS, NETS[::-1]):
        for a in pins.get(n, ()):
            same = any(_meet(a, q) for q in rd[n])
            other = any(_meet(a, q) for q in rd[m])
            out["same"] += same
            out["other"] += other
            out["no_real"] += not (same or other)
    return out


def verify_failures(compared, max_no_metal=0):
    """{master: compare_pins() result} -> reasons the database may not be powered as it is ([] = verified).  max_no_metal:
    pin rects per master allowed to have no real metal under them."""
    bad = []
    for m, c in sorted(compared.items()):
        if c is None:
            bad.append("%s: no real-pin entry" % m)
        else:
            why = []
            if c["other"]:
                why.append("%d pin rects over real metal of the OTHER net" % c["other"])
            if c["no_real"] > max_no_metal:
                why.append("%d pin rects with no real metal under them (allowed %d)" % (c["no_real"], max_no_metal))
            if why:
                bad.append("%s: %s" % (m, ", ".join(why)))
    return bad


def override_pins(pg, new):
    """a master's supply shapes {pin: [(layer, rect)]} with VDD / VSS replaced by the override rects {net: [rect]}; any other
    supply pin (die.pg.domains nets) is kept"""
    return dict(pg, **{n: [("M7", r) for r in new[n]] for n in NETS})


def real_pin_rects(pins, entry):
    """override-mode via geometry: pins {net: [rect]} of a master, entry = its real record or None -> ({net: [rect]}, basis).

    With a record: (real rects of the net) x (database rects of EITHER net).  Without one: the two database pins swapped,
    basis ESTIMATE."""
    rd = real_entry(entry)
    if rd is None:
        return {"VDD": list(pins.get("VSS", ())), "VSS": list(pins.get("VDD", ()))}, "ESTIMATE-swap-no-real-db"
    both = list(pins.get("VDD", ())) + list(pins.get("VSS", ()))
    new = {n: sorted({x for q in rd[n] for a in both for x in [_meet(q, a)] if x}) for n in NETS}
    return new, "real:" + str(rd.get("sha256", ""))[:12]


def add_cut(cuts, lat8, rect, xclr=CLR, clr=CLR):
    """record in cuts {stripe: [(x0, x1)]} the M8 stripes that die-frame M8 metal rect interrupts -> number of stripes"""
    x0, y0, x1, y1 = rect
    hw, n = lat8.half_width, 0
    for k in lat8.index_range(y0 - clr, y1 + clr):
        yc = lat8.centre(k)
        if y0 - clr < yc + hw and y1 + clr > yc - hw:
            cuts.setdefault(k, []).append((x0 - xclr, x1 + xclr))
            n += 1
    return n


def cut_stripe(intervals, die_w, min_len):
    """[0, die_w] minus the cut intervals; pieces shorter than min_len dropped"""
    out, x = [], 0
    for a, b in sorted(intervals):
        if a > x:
            out.append((x, min(a, die_w)))
        x = max(x, b)
    if x < die_w:
        out.append((x, die_w))
    return [s for s in out if s[1] - s[0] >= min_len]


def add_m9_cut(cuts9, lat9, rect, xclr=M9_SIDE_CLR, clr=CLR):
    """record in cuts9 {stripe: [(y0, y1)]} the M9 stripes that die-frame M9 metal rect interrupts -> number of stripes"""
    x0, y0, x1, y1 = rect
    hw, n = lat9.half_width, 0
    for q in lat9.index_range(x0 - xclr, x1 + xclr):
        xc = lat9.centre(q)
        if x0 - xclr < xc + hw and x1 + xclr > xc - hw:
            cuts9.setdefault(q, []).append((y0 - clr, y1 + clr))
            n += 1
    return n


def m9_hits(lat9, seg9, rects):
    """die M9 pieces {stripe: [(y0, y1)]} that touch block M9 metal -> [(stripe, piece, rect)]"""
    bad = []
    for r in rects:
        for q in lat9.index_range(r[0], r[2]):
            xc = lat9.centre(q)
            if r[0] < xc + lat9.half_width and r[2] > xc - lat9.half_width:
                bad += [(q, p, r) for p in seg9.get(q, ()) if r[1] < p[1] and r[3] > p[0]]
    return bad


class Bypassed:
    """the M8 lattice plus bypass segments, indices lat8.count + i, each (net, centre y, half width, x0, x1)"""

    def __init__(self, lat8, extra):
        self.base, self.extra = lat8, list(extra)
        self.layer, self.width, self.half_width = lat8.layer, lat8.width, lat8.half_width
        self.count = lat8.count + len(self.extra)

    def centre(self, k):
        return self.base.centre(k) if k < self.base.count else self.extra[k - self.base.count][1]

    def net(self, k):
        return self.base.net(k) if k < self.base.count else self.extra[k - self.base.count][0]

    def hw(self, k):
        return self.base.half_width if k < self.base.count else self.extra[k - self.base.count][2]

    def index_range(self, lo, hi):
        """as Lattice.index_range, in order of y (the via subsampling takes first, every K-th, last along a pin)"""
        more = [self.base.count + i for i, e in enumerate(self.extra) if e[1] + e[2] >= lo and e[1] - e[2] <= hi]
        return sorted(list(self.base.index_range(lo, hi)) + more, key=self.centre)


def free_y(yk, reach, width, blocked, clr=CLR):
    """centre nearest yk, at most reach away, of a horizontal wire of this width that keeps clr to every blocked
    y interval (lo, hi); None if there is none"""
    need = width // 2 + clr
    ban = sorted((a - need, b + need) for a, b in blocked)
    cand = [yk] + [a for a, _b in ban] + [b for _a, b in ban]
    for y in sorted(cand, key=lambda v: (abs(v - yk), v)):
        if abs(y - yk) <= reach and not any(a < y < b for a, b in ban):
            return y
    return None


def plan_bypasses(lat8, lat9, blocks, shapes, seg9, die_w):
    """blocks [(bbox, [M8 rects])] in die frame: the blocks whose M8 metal may be bypassed; shapes: every M8 rect that a
    die stripe must keep clear of.  -> ([(net, y, half width, x0, x1)], [(stripe, block number) without a free band])"""
    out, none = [], []
    stripes = [(lat8.centre(k) - lat8.half_width, lat8.centre(k) + lat8.half_width) for k in range(lat8.count)]
    widths = [lat8.width] + [w for w in (320, 200) if w < lat8.width]
    for b, ((bx0, _by0, bx1, _by1), rects) in enumerate(blocks):
        cut = {}
        for r in rects:
            add_cut(cut, lat8, r)
        for k in sorted(cut):
            n, yk = lat8.net(k), lat8.centre(k)
            qs = lat9.of_net(n)
            left = max((lat9.centre(q) for q in qs if lat9.centre(q) + lat9.half_width <= bx0), default=None)
            right = min((lat9.centre(q) for q in qs if lat9.centre(q) - lat9.half_width >= bx1), default=None)
            xa = None if left is None else max(0, left - lat9.half_width)
            xb = None if right is None else min(die_w, right + lat9.half_width)
            spans = [s for s in ((xa, xb), (xa, bx1), (bx0, xb)) if s[0] is not None and s[1] is not None]
            found = None
            for x0, x1 in dict.fromkeys(spans):
                lo, hi = yk - lat8.half_pitch - lat8.width, yk + lat8.half_pitch + lat8.width
                blocked = [(r[1], r[3]) for r in shapes if r[0] < x1 + CLR and r[2] > x0 - CLR and r[1] < hi and r[3] > lo]
                blocked += [s for s in stripes if s[0] < hi and s[1] > lo]
                blocked += [(y - h, y + h) for _n, y, h, a, c in out if a < x1 + CLR and c > x0 - CLR]
                for w in widths:
                    y = free_y(yk, lat8.half_pitch, w, blocked)
                    if y is not None:
                        found = (n, y, w // 2, x0, x1)
                        break
                if found:
                    break
            if found:
                out.append(found)
            else:
                none.append((k, b))
    return out, none


def seg_of(segs, a, b):
    """index of the piece (sorted, disjoint) that covers [a, b], else -1"""
    j = bisect.bisect_right(segs, (a, float("inf"))) - 1
    return j if j >= 0 and segs[j][0] <= a and b <= segs[j][1] else -1


def _hw(lat8, k):
    return lat8.hw(k) if isinstance(lat8, Bypassed) else lat8.half_width


def crossings(lat8, lat9, segs, seg9=None):
    """same-net M8 piece / M9 stripe sites -> ([(x, y, net, k8, j, k9)], {(k8, j) with a via}, pieces without one).
    seg9 {stripe: [(y0, y1)]}: the pieces of the M9 stripes that are cut (a stripe not listed is whole)."""
    v89, has = [], set()
    hw9 = lat9.half_width
    for k in range(lat8.count):
        n, y = lat8.net(k), lat8.centre(k)
        for q in lat9.of_net(n):
            x = lat9.centre(q)
            j = seg_of(segs[k], x - hw9, x + hw9)
            if j >= 0 and (not seg9 or q not in seg9 or seg_of(seg9[q], y - _hw(lat8, k), y + _hw(lat8, k)) >= 0):
                v89.append((x, y, n, k, j, q))
                has.add((k, j))
    return v89, has, sum(len(v) for v in segs.values()) - len(has)


def subsample(sites, k):
    """first, every k-th and last; one or two sites are all kept"""
    if len(sites) <= 2:
        return list(sites)
    return [s for q, s in enumerate(sites) if q % k == 0 or q == len(sites) - 1]


def via_sites(rect, net, lat8, segs, powered, wide, narrow):
    """M7-M8 via sites of one die-frame M7 supply pin rect -> [(x, y, net, is_wide)], before subsampling.

    wide / narrow are the via half extents (hx7, hy7, hx8, hy8).  Per same-net stripe the wide via is tried first; the
    via centre is the stripe centre moved as far as needed to keep the M7 pad inside the pin and the M8 pad inside the stripe."""
    x0, y0, x1, y1 = rect
    w, cx = x1 - x0, (x0 + x1) // 2
    out = []
    for k in lat8.index_range(y0, y1):
        if lat8.net(k) != net:
            continue
        yc, hw = lat8.centre(k), _hw(lat8, k)
        for is_wide, (hx7, hy7, hx8, hy8) in ((True, wide), (False, narrow)):
            if w < 2 * hx7:
                continue
            lo, hi = max(y0 + hy7, yc - hw + hy8), min(y1 - hy7, yc + hw - hy8)
            if lo > hi:
                continue
            j = seg_of(segs[k], cx - hx8, cx + hx8)
            if j >= 0 and (k, j) in powered:
                out.append((cx, min(max(yc, lo), hi), net, is_wide))
                break
    return out


def _find(p, a):
    while p[a] != a:
        p[a] = p[p[a]]
        a = p[a]
    return a


def pin_pieces(rects):
    """touching or overlapping rects form one piece -> piece id per rect"""
    p = list(range(len(rects)))
    order = sorted(range(len(rects)), key=lambda q: rects[q][0])
    for ai, a in enumerate(order):
        ra = rects[a]
        for b in order[ai + 1:]:
            rb = rects[b]
            if rb[0] > ra[2]:
                break
            if rb[1] <= ra[3] and rb[3] >= ra[1]:
                p[_find(p, a)] = _find(p, b)
    return [_find(p, q) for q in range(len(rects))]


def pieces_without_via(rects, nvias):
    """-> (number of pieces, [bbox of every piece none of whose rects has a via])"""
    ids = pin_pieces(rects)
    total, members = collections.defaultdict(int), collections.defaultdict(list)
    for q, c in enumerate(ids):
        total[c] += nvias[q]
        members[c].append(rects[q])
    bad = []
    for c, v in total.items():
        if v == 0:
            m = members[c]
            bad.append((min(r[0] for r in m), min(r[1] for r in m), max(r[2] for r in m), max(r[3] for r in m)))
    return len(total), bad


def grid_components(lat8, lat9, powered, v89, seg9=None):
    """connected components per net of the M9 stripes plus the powered M8 pieces joined by the M8-M9 sites"""
    out = {}
    for n in NETS:
        ids = {}
        fed = {(q, seg_of(seg9[q], y, y)) for _x, y, nn, _k, _j, q in v89 if nn == n and seg9 and q in seg9}
        for q in lat9.of_net(n):
            if seg9 and q in seg9:           # a cut stripe: one node per piece that has a via
                for i in range(len(seg9[q])):
                    if (q, i) in fed:
                        ids[("9", q, i)] = len(ids)
            else:
                ids[("9", q, -1)] = len(ids)
        for k, j in sorted(powered):
            if lat8.net(k) == n:
                ids[("8", k, j)] = len(ids)
        p = list(range(len(ids)))
        for _x, y, nn, k, j, q in v89:
            if nn == n:
                i = seg_of(seg9[q], y, y) if seg9 and q in seg9 else -1
                p[_find(p, ids[("8", k, j)])] = _find(p, ids[("9", q, i)])
        out[n] = len({_find(p, a) for a in range(len(ids))})
    return out


def half_extents(boxes, bottom="M7", top="M8"):
    """boxes [(layer, x0, y0, x1, y1)] of a via at the origin -> (hx_bottom, hy_bottom, hx_top, hy_top) it needs"""
    out = []
    for layer in (bottom, top):
        b = [r for r in boxes if r[0] == layer]
        if not b:
            raise PgError("via has no %s box" % layer)
        out += [max(max(-r[1], r[3]) for r in b), max(max(-r[2], r[4]) for r in b)]
    return tuple(out)


def options(argv=None, env=None):
    env = os.environ if env is None else env
    ap = argparse.ArgumentParser(prog="die_pg_build", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", default=env.get("PG_PLAN") or None)
    ap.add_argument("--keep-other", action="store_true", default=env.get("PG_KEEP_OTHER", "0") not in ("", "0"))
    if argv is None:
        argv = shlex.split(env.get("OT_DIE_PG_ARGS", ""))
    a = ap.parse_args(argv)
    for name in ("PG_IN", "PG_OUT", "PG_STATS"):
        if not env.get(name):
            ap.error("environment variable %s is not set" % name)
    a.pg_in, a.pg_out, a.stats = env["PG_IN"], env["PG_OUT"], env["PG_STATS"]
    a.k = int(env.get("PG_K") or 8)
    if a.k < 1:
        ap.error("PG_K must be >= 1")
    a.extra_cuts = env.get("PG_EXTRA_CUTS") or None
    a.m9_cut = env.get("PG_M9_CUT") or M9_CUT_DEFAULT
    if a.m9_cut == "none":
        a.m9_cut = None
    else:
        try:
            re.compile(a.m9_cut)
        except re.error as e:
            ap.error("PG_M9_CUT is not a regular expression: %s" % e)
    a.real_pins = env.get("PG_REAL_PINS") or None
    a.real_mode = env.get("PG_REAL_PINS_MODE") or "verify"
    if a.real_mode not in ("verify", "override"):
        ap.error("PG_REAL_PINS_MODE must be verify or override")
    a.real_max_no_metal = int(env.get("PG_REAL_PINS_MAX_NO_METAL") or 0)
    if a.real_max_no_metal < 0:
        ap.error("PG_REAL_PINS_MAX_NO_METAL must be >= 0")
    return a


# ---------------------------------------------------------------------------------------------------- OpenDB side
def build(a):
    import odb
    t0 = time.time()

    def log(*s):
        print("PGB %6.0fs" % (time.time() - t0), *s, flush=True)

    plan = None
    if a.plan:
        with open(a.plan) as f:
            plan = json.load(f)
    extra = []
    if a.extra_cuts:
        with open(a.extra_cuts) as f:
            extra = json.load(f)
    db = odb.dbDatabase.create()
    odb.read_db(db, a.pg_in)
    tech = db.getTech()
    blk = db.getChip().getBlock()
    die = blk.getDieArea()
    W, H = die.xMax(), die.yMax()
    if (die.xMin(), die.yMin()) != (0, 0):
        raise PgError("die area does not start at (0, 0)")
    if blk.getDbUnitsPerMicron() != 1000:
        raise PgError("%d dbu per um: this tool's dimensions are in 1 nm units" % blk.getDbUnitsPerMicron())
    L = {n: tech.findLayer(n) for n in ("M7", "M8", "M9")}
    log("read", W, H)
    domain_nets = plan_domain_nets(plan)
    for n in NETS + tuple(sorted(domain_nets)):
        if blk.findNet(n) is not None:
            raise PgError("the database already has a net %s" % n)

    obstructions = list(blk.getObstructions())
    boxes = []
    for o in obstructions:
        b = o.getBBox()
        boxes.append((b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()))
    lat, used, kept_other = derive_lattice(boxes, W, H, plan, a.keep_other)
    lat8, lat9 = lat["M8"], lat["M9"]
    hw8, hw9 = lat8.half_width, lat9.half_width
    for l in (lat8, lat9):
        log("lattice", l.layer, l.count, "width", l.width, "half-pitch", l.half_pitch, "first", l.first, l.net(0))
    if kept_other:
        log("other obstructions kept untouched", kept_other)

    mcache = {}

    def master_info(m):
        n = m.getName()
        if n not in mcache:
            pg, cut8, cut9 = {}, [], []
            for mt in m.getMTerms():
                sup = mt.getSigType() in ("POWER", "GROUND")
                for mp in mt.getMPins():
                    for g in mp.getGeometry():
                        tl = g.getTechLayer()
                        if tl is None:
                            continue
                        ln, r = tl.getName(), (g.xMin(), g.yMin(), g.xMax(), g.yMax())
                        if sup:
                            pg.setdefault(mt.getName(), []).append((ln, r))
                        elif ln == "M8":
                            cut8.append(r)
                        elif ln == "M9":
                            cut9.append(r)
            for g in m.getObstructions():
                tl = g.getTechLayer()
                if tl is None:
                    continue
                if tl.getName() == "M8":
                    cut8.append((g.xMin(), g.yMin(), g.xMax(), g.yMax()))
                elif tl.getName() == "M9":
                    cut9.append((g.xMin(), g.yMin(), g.xMax(), g.yMax()))
            mcache[n] = (pg, cut8, cut9)
        return mcache[n]

    def place(inst):
        m, bb, o = inst.getMaster(), inst.getBBox(), inst.getOrient()
        x0, y0, w, h = bb.xMin(), bb.yMin(), m.getWidth(), m.getHeight()
        if o not in ORIENTS or (bb.xMax() - x0, bb.yMax() - y0) != (w, h):
            raise PgError("instance %s: orientation %s / bbox not handled" % (inst.getName(), o))
        return lambda r: place_rect(o, x0, y0, w, h, r)

    macros = [i for i in blk.getInsts() if i.getMaster().isBlock()]
    real_stats, override = None, {}
    if a.real_pins:                       # compare before anything is built; the database masters are not modified
        with open(a.real_pins) as f:
            real = json.load(f)
        masters = {i.getMaster().getName(): i.getMaster() for i in macros}
        per, compared = {}, {}
        for mn in sorted(masters):
            pg = master_info(masters[mn])[0]
            pins = {n: [r for ln, r in pg.get(n, ()) if ln == "M7"] for n in NETS}
            if not pg:
                continue
            compared[mn] = compare_pins(pins, real.get(mn))
            per[mn] = dict(compared[mn] or dict(no_entry=True), db_rects=[len(pins[n]) for n in NETS],
                           non_M7_shapes=sum(1 for v in pg.values() for ln, _r in v if ln != "M7"))
            if a.real_mode == "override":
                new, basis = real_pin_rects(pins, real.get(mn))
                override[mn] = override_pins(pg, new)
                per[mn].update(basis=basis, via_rects=[len(new[n]) for n in NETS])
            log("REAL pins", mn, json.dumps(per[mn]))
        bad = verify_failures(compared, a.real_max_no_metal)
        real_stats = dict(mode=a.real_mode, file=a.real_pins, masters=per, failing=len(bad), max_no_metal=a.real_max_no_metal,
                          overridden=len(override), estimated=sum(1 for c in compared.values() if c is None) if override else 0)
        log("REAL pins", a.real_mode, "masters", len(compared), "failing verification", len(bad))
        if bad and a.real_mode == "verify":
            error = "real-pin verification failed for %d of %d block masters (PG_REAL_PINS_MODE=override to force), first: %s" % (
                len(bad), len(compared), "; ".join(bad[:3]))
            with open(a.stats, "w") as f:
                json.dump(dict(schema=SCHEMA, input=a.pg_in, candidate=False, error=error, real_pins=real_stats), f, indent=1)
            raise PgError(error)
    cuts = {}
    cut_by_master, m9_block = collections.Counter(), collections.Counter()
    cuts9, m9_cut_by_master, block_m9 = {}, collections.Counter(), []
    block_m8, may_blocks = [], []
    for i in macros:
        _pg, cut8, cut9 = master_info(i.getMaster())
        f, mn = place(i), i.getMaster().getName()
        for r in cut8:
            n = add_cut(cuts, lat8, f(r))
            if n:
                cut_by_master[mn] += n
        may_cut = bool(a.m9_cut) and re.fullmatch(a.m9_cut, mn) is not None
        placed8 = [f(r) for r in cut8]
        block_m8 += placed8
        if may_cut and placed8:
            bb = i.getBBox()
            may_blocks.append(((bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax()), placed8))
        for r in cut9:
            block_m9.append(f(r))
            if may_cut:
                n = add_m9_cut(cuts9, lat9, f(r))
                if n:
                    m9_cut_by_master[mn] += n
                continue
            x0, _y0, x1, _y1 = f(r)
            for k in range(lat9.count):
                if x0 < lat9.centre(k) + hw9 and x1 > lat9.centre(k) - hw9:
                    m9_block[mn] += 1
    for r in extra:
        n = add_cut(cuts, lat8, tuple(r), xclr=EXTRA_XCLR)
        if n:
            cut_by_master["EXTRA_signal_intrusion"] += n
    log("M8 cuts by master", dict(cut_by_master), "stripes cut", len(cuts), "M9 block-metal hits", dict(m9_block))
    if m9_block:
        raise PgError("block M9 metal under a die M9 stripe is not handled: %s" % dict(m9_block))
    segs = {k: cut_stripe(cuts.get(k, ()), W, lat8.width) for k in range(lat8.count)}
    seg9 = {q: cut_stripe(v, H, lat9.width) for q, v in cuts9.items()}
    by, by_none = plan_bypasses(lat8, lat9, may_blocks, block_m8 + [tuple(r) for r in extra], seg9, W)
    if by or by_none:
        log("M8 bypasses", len(by), "narrower than the stripe", sum(1 for e in by if e[2] < hw8), "stripes with no free band", len(by_none))
    for n_, y, h, x0, x1 in by:
        segs[len(segs)] = [(x0, x1)]
    base8, lat8 = lat8, Bypassed(lat8, by)
    v89, powered, dropped = crossings(lat8, lat9, segs, seg9)
    fed9 = {q: {seg_of(seg9[q], y, y) for _x, y, _n, _k, _j, qq in v89 if qq == q} for q in seg9}
    n9 = sum(len(v) for v in seg9.values())
    seg9 = {q: [p for i, p in enumerate(v) if i in fed9[q]] for q, v in seg9.items()}
    v89, powered, dropped = crossings(lat8, lat9, segs, seg9)
    bad9 = m9_hits(lat9, {q: seg9.get(q, [(0, H)]) for q in range(lat9.count)}, block_m9)
    if bad9:
        raise PgError("die M9 metal over block M9 metal: %d place(s), first stripe %d piece %s block shape %s"
                      % (len(bad9), bad9[0][0], bad9[0][1], bad9[0][2]))
    if seg9:
        log("M9 stripes cut", len(seg9), "pieces", sum(len(v) for v in seg9.values()), "without an M8 via (dropped)",
            n9 - sum(len(v) for v in seg9.values()), dict(m9_cut_by_master))
    log("M8 segments", sum(len(v) for v in segs.values()), "without an M9 via (dropped)", dropped, "V89 sites", len(v89))

    def mkvia(name, rule, bot, cut, top, cs, sp, rows, cols, be, te):
        v = odb.dbVia_create(blk, name)
        v.setViaGenerateRule(tech.findViaGenerateRule(rule))
        p = odb.dbViaParams()
        p.setBottomLayer(tech.findLayer(bot))
        p.setCutLayer(tech.findLayer(cut))
        p.setTopLayer(tech.findLayer(top))
        p.setXCutSize(cs)
        p.setYCutSize(cs)
        p.setXCutSpacing(sp)
        p.setYCutSpacing(sp)
        p.setXBottomEnclosure(be[0])
        p.setYBottomEnclosure(be[1])
        p.setXTopEnclosure(te[0])
        p.setYTopEnclosure(te[1])
        p.setNumCutRows(rows)
        p.setNumCutCols(cols)
        v.setViaParams(p)
        return v

    def via_boxes(v):
        return [(b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()) for b in v.getBoxes()]

    V78W = mkvia("OT_DIEPG_V78_2x2", "M8_M7", "M7", "V7", "M8", 32, 46, 2, 2, (0, 11), (11, 4))
    V78N = tech.findVia("VIA78")
    V89 = mkvia("OT_DIEPG_V89_2x2", "M9_M8", "M8", "V8", "M9", 40, 57, 2, 2, (20, 20), (20, 20))
    wide, narrow = half_extents(via_boxes(V78W)), half_extents(via_boxes(V78N))
    v89_ext = half_extents(via_boxes(V89), "M8", "M9")
    log("via half extents (hx7 hy7 hx8 hy8) wide", wide, "narrow", narrow, "V89 (hx8 hy8 hx9 hy9)", v89_ext)
    if wide[3] > hw8 or narrow[3] > hw8 or v89_ext[1] > hw8 or v89_ext[2] > hw9:
        raise PgError("a via pad is wider than its stripe")

    v78 = []
    pin_stats = collections.defaultdict(collections.Counter)
    unpowered, unp_all = [], []
    hbin = collections.Counter()
    nrect = 0
    dom_stats = {}
    for i in macros:
        f, mn = place(i), i.getMaster().getName()
        pg = override.get(mn) or master_info(i.getMaster())[0]
        for pin, shapes in pg.items():
            if supply_class(mn, pin, domain_nets) == "domain":
                d = dom_stats.setdefault(pin, dict(domains=domain_nets[pin], masters=collections.Counter(), instances=0,
                                                   m7_rects=0, die_metal="none"))
                d["masters"][mn] += 1
                d["instances"] += 1
                d["m7_rects"] += sum(1 for ln, _r in shapes if ln == "M7")
                continue
            rects = []
            for ln, r in shapes:
                if ln != "M7":
                    pin_stats[mn]["non_M7_shapes"] += 1
                    continue
                rects.append(f(r))
            nrect += len(rects)
            has = [0] * len(rects)
            for ri, r in enumerate(rects):
                if r[2] - r[0] < 2 * narrow[0]:
                    pin_stats[mn]["narrow_lt%d" % (2 * narrow[0])] += 1
                    continue
                cand = via_sites(r, pin, lat8, segs, powered, wide, narrow)
                if not cand:
                    continue
                keep = subsample(cand, a.k)
                v78.extend(keep)
                has[ri] = len(keep)
            npiece, bad = pieces_without_via(rects, has)
            pin_stats[mn]["pieces"] += npiece
            pin_stats[mn]["rects"] += len(rects)
            pin_stats[mn]["pieces_without_via"] += len(bad)
            for bx in bad:
                hbin[(mn, min(20, (bx[3] - bx[1]) // 500), min(6, (bx[2] - bx[0]) // 50))] += 1
                unp_all.append((i.getName(), pin, bx))
                if len(unpowered) < 2000:
                    unpowered.append((i.getName(), mn, pin, bx))
    log("M7 supply pin rects", nrect, "V78 sites", len(v78), "wide", sum(1 for v in v78 if v[3]))
    tot_bad = sum(v["pieces_without_via"] for v in pin_stats.values())
    log("unpowered piece bins (master, height/0.5um, width/50nm)", sorted(hbin.items(), key=lambda t: -t[1])[:40])
    with open(a.stats + ".unpowered.json", "w") as f:
        json.dump(unp_all, f)
    log("pin pieces without via", tot_bad, {k: dict(v) for k, v in pin_stats.items() if v["pieces_without_via"]})

    # ---- write
    for i in used:
        odb.dbObstruction_destroy(obstructions[i])
    log("reservation obstructions removed", len(used))
    net, sw = {}, {}
    for n, typ in (("VDD", "POWER"), ("VSS", "GROUND")):
        x = odb.dbNet_create(blk, n)
        x.setSigType(typ)
        x.setSpecial()
        net[n] = x
        sw[n] = odb.dbSWire_create(x, "ROUTED")
        bt = odb.dbBTerm_create(x, n)
        bt.setSigType(typ)
        bt.setIoType("INOUT")
        for q in lat9.of_net(n):
            for y0, y1 in seg9.get(q, [(0, H)]):
                bp = odb.dbBPin_create(bt)
                odb.dbBox_create(bp, L["M9"], lat9.centre(q) - hw9, y0, lat9.centre(q) + hw9, y1)
                bp.setPlacementStatus("FIRM")
    for n in sorted(dom_stats):                             # domain supplies: a net and a terminal, no die metal
        x = odb.dbNet_create(blk, n)
        x.setSigType("POWER")
        x.setSpecial()
        bt = odb.dbBTerm_create(x, n)
        bt.setSigType("POWER")
        bt.setIoType("INOUT")
        dom_stats[n]["masters"] = dict(dom_stats[n]["masters"])
    if dom_stats:
        log("domain supply nets WITHOUT die metal", {n: (d["instances"], d["m7_rects"]) for n, d in dom_stats.items()})
    for q in range(lat9.count):
        for y0, y1 in seg9.get(q, [(0, H)]):
            odb.dbSBox_create(sw[lat9.net(q)], L["M9"], lat9.centre(q) - hw9, y0, lat9.centre(q) + hw9, y1, "STRIPE")
    nseg = 0
    for k in range(lat8.count):
        y, h = lat8.centre(k), lat8.hw(k)
        for j, (x0, x1) in enumerate(segs[k]):
            if (k, j) in powered:
                odb.dbSBox_create(sw[lat8.net(k)], L["M8"], x0, y - h, x1, y + h, "STRIPE")
                nseg += 1
    log("stripes written M8 segs", nseg, "M9", lat9.count)
    for x, y, n, *_ in v89:
        odb.dbSBox_create(sw[n], V89, x, y, "STRIPE")
    log("V89 written", len(v89))
    for x, y, n, is_wide in v78:
        odb.dbSBox_create(sw[n], V78W if is_wide else V78N, x, y, "STRIPE")
    log("V78 written", len(v78))
    comp_n = grid_components(lat8, lat9, powered, v89, seg9)
    log("grid components per net", comp_n)
    std_out = []
    mb = sorted((i.getBBox().xMin(), i.getBBox().yMin(), i.getBBox().xMax(), i.getBBox().yMax(), i.getName()) for i in macros)
    nstd = 0
    for i in blk.getInsts():
        if i.getMaster().isBlock():
            continue
        nstd += 1
        bb = i.getBBox()
        r = (bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax())
        if not any(m[0] <= r[0] and r[2] <= m[2] and m[1] <= r[1] and r[3] <= m[3] for m in mb):
            part = [m[4] for m in mb if m[0] < r[2] and r[0] < m[2] and m[1] < r[3] and r[1] < m[3]]
            std_out.append((i.getName(), i.getMaster().getName(), r, part))
    log("std cells", nstd, "not fully inside one block outline", len(std_out))
    stats = dict(schema=SCHEMA, input=a.pg_in, die=[W, H], m8_stripes=base8.count, m9_stripes=lat9.count,
                 lattice={l: dict(v._asdict()) for l, v in lat.items()},
                 m8_bypass=dict(count=len(by), narrow=sum(1 for e in by if e[2] < hw8), no_band=len(by_none)), plan=a.plan, other_obstructions_kept=kept_other,
                 m8_segments=nseg, m8_segments_dropped=dropped, m8_cuts_by_master=dict(cut_by_master), v89=len(v89),
                 v78=len(v78), v78_wide=sum(1 for v in v78 if v[3]), K=a.k, supply_pin_rects=nrect,
                 pin_stats={k: dict(v) for k, v in pin_stats.items()}, pin_pieces_without_via=tot_bad,
                 unpowered_examples=unpowered[:200], grid_components=comp_n, reservations_removed=len(used),
                 std_cells=nstd, std_outside_blocks=std_out, macros=len(macros), domain_nets=dom_stats,
                 m9_cut=dict(masters=dict(m9_cut_by_master), pattern=a.m9_cut,
                             stripes={str(q): v for q, v in sorted(seg9.items())}))
    if a.real_pins:
        stats["real_pins"] = real_stats
        if a.real_mode == "override":
            stats["candidate"] = False       # the database masters still carry the pins that were overridden
    with open(a.stats, "w") as f:
        json.dump(stats, f, indent=1)
    odb.write_db(db, a.pg_out)
    log("PG_BUILD_DONE")


def main(argv=None):
    try:
        build(options(argv))
    except PgError as e:
        print("PGB ERROR: %s" % e, file=sys.stderr, flush=True)
        return 2
    return 0


if __name__ == "__main__":
    # openroad -python hands the script no arguments of its own; plain python3 does
    rc = main(sys.argv[1:] or None)
    if rc:
        sys.exit(rc)
