#!/usr/bin/env python3
"""pin_access_check.py (PIN-ACCESS lane 12-06): STATIC pre-route check of router pin access, with a cause class per failing pin.

Why: the router (FlexPA / drt) reaches a block or port pin only through an access point: a via from the pin layer up to the next layer
placed on both layers' tracks, or a planar stub.  When fixed metal (a PG stripe over the pin, an obstruction, another pin) or the pin
shape (end protrusion of the via enclosure, no track inside the pin, top routing layer) leaves no legal site, the router stops hours
into detail route: DRT-1231 "Pin X does not have access point" (qfd_tile_nl_a0c rawfault clk: M5 pin under an M6 VDD stripe, the only
on-track via protrudes 3 nm above the pin), DRT-0255 maze failures at M8 (top layer: no via up, planar only).  The stock `pin_access`
command does NOT predict these (macroNoAp 0 on the failing database, measured), because the conflict is with the fixed shapes of the
routing session, so this check redoes the site test against the dumped fixed shapes.

  pin_access_check.py dump-cmd ODB OUT.tsv          the OpenROAD command line (run under ot-run: pin_access_dump.tcl)
  pin_access_check.py check PINS.tsv [--json OUT] [--tsv OUT] [--down] [--min-sites N]   classify; exit 3 when a pin has no site
  Classes (primary cause of a pin with no legal up-via site and no planar exit):
    UNDER_PG        every on-track via site is blocked by a PG stripe of the upper layer (cure: pg_pin_trim.tcl, or move the stripe)
    PIN_END         the only sites protrude past the pin end (the 3 nm case); cure: pin extension in the view or a stripe trim that frees a site
    OBSTRUCTION     blocked by a block obstruction / another pin of the upper layer
    NO_TRACK        no track of the pin layer or of the upper layer inside the pin (pin too short or off grid)
    EDGE            the via would leave the die / instance edge (port or boundary pin)
    TOP_LAYER       the pin is on the top routing layer: no via up, planar only (DRT-0255 class; cure: image ot6 + OT_DRT_TOP_WRONGWAY=1)
  and FRAGILE (a legal site exists but <= --min-sites of them: any edit of the neighbourhood can remove it), PORT_CLOCK tag (a CLOCK
  net landing on a BTerm: seeded / kept route gives DRT-0206; cure: reopen the net, port_clock_reopen.tcl).
Dimensions are database units; the dump carries the unit.  Model limits (stated, not hidden): planar exits are tested only for a free
corridor at either pin end; via sites use the default via of the cut layer; spacing = max(tech spacing, 72 nm next to a shape of
width >= 100 nm); multi-cut / wide-pin via rules are not modelled."""
import argparse
import collections
import json
import sys

WIDE_W = 100          # nm: a fixed shape at least this wide gets the wide-metal spacing
WIDE_SP = 72          # nm
PLANAR_CORRIDOR = 120  # nm beyond the pin end that must be free for a planar exit


def rect_gap(a, b):
    """edge gap of two rects (x0,y0,x1,y1): <0 overlap depth, >=0 euclidean distance"""
    dx = max(b[0] - a[2], a[0] - b[2])
    dy = max(b[1] - a[3], a[1] - b[3])
    if dx > 0 and dy > 0:
        return (dx * dx + dy * dy) ** 0.5
    return max(dx, dy)


class Dump:
    def __init__(self):
        self.dbu = 1000
        self.die = None
        self.layers = {}      # name -> dict(level, dir, pitch, width, spacing, top)
        self.tracks = {}      # (layer, 'H'|'V') -> (origin, pitch, count)
        self.vias = {}        # cut layer -> {layer: rect}
        self.pins = []        # dict(kind,name,net,sig,layer,rect,inst)
        self.fixed = collections.defaultdict(list)   # layer -> [(rect, kind, net)]
        self._bins = None

    @classmethod
    def read(cls, path):
        d = cls()
        with open(path) as f:
            for line in f:
                p = line.rstrip("\n").split("\t")
                t = p[0]
                if t == "D":
                    d.dbu = int(p[1]); d.die = tuple(int(v) for v in p[2:6])
                elif t == "L":
                    d.layers[p[1]] = dict(level=int(p[2]), dir=p[3], pitch=int(p[4]), width=int(p[6]), spacing=int(p[7]), top=p[8] in ("1", "true"))
                elif t == "T":
                    d.tracks[(p[1], p[2])] = (int(p[3]), int(p[4]), int(p[5]))
                elif t == "X":
                    boxes = {}
                    for i in range(3, len(p) - 4, 5):
                        boxes[p[i]] = tuple(int(v) for v in p[i + 1:i + 5])
                    d.vias[p[1]] = boxes
                elif t == "P":
                    d.pins.append(dict(kind=p[1], name=p[2], net=p[3], sig=p[4], layer=p[5], rect=tuple(int(v) for v in p[6:10]),
                                       inst=tuple(int(v) for v in p[10:14])))
                elif t == "S":
                    d.fixed[p[2]].append((tuple(int(v) for v in p[3:7]), p[1], p[7] if len(p) > 7 else ""))
        return d

    def scale(self):
        return max(1, int(round(self.dbu / 1000.0)))

    def near(self, layer, rect, margin):
        """fixed shapes of layer within margin of rect (bin index, 4 um bins)"""
        if self._bins is None:
            self._bins = {}
        b = self._bins.get(layer)
        if b is None:
            b = collections.defaultdict(list)
            for s in self.fixed.get(layer, []):
                r = s[0]
                for ix in range(r[0] // 4000 - 0, r[2] // 4000 + 1):
                    for iy in range(r[1] // 4000, r[3] // 4000 + 1):
                        b[(ix, iy)].append(s)
            self._bins[layer] = b
        seen, out = set(), []
        for ix in range((rect[0] - margin) // 4000, (rect[2] + margin) // 4000 + 1):
            for iy in range((rect[1] - margin) // 4000, (rect[3] + margin) // 4000 + 1):
                for s in b.get((ix, iy), ()):
                    if id(s) not in seen:
                        seen.add(id(s)); out.append(s)
        return out


def track_pos(d, layer, axis, lo, hi):
    """track coordinates of layer (axis 'V' = x positions, 'H' = y positions) inside [lo, hi]"""
    t = d.tracks.get((layer, axis))
    if not t or t[1] <= 0:
        return []
    o, pitch, n = t
    k0 = max(0, -((o - lo) // pitch))
    out = []
    k = k0
    while k < n and o + k * pitch <= hi:
        if o + k * pitch >= lo:
            out.append(o + k * pitch)
        k += 1
    return out


def level_layer(d, level):
    for n, v in d.layers.items():
        if v["level"] == level:
            return n
    return None


def spacing_to(d, layer, via_rect, shape):
    r, kind, net = shape
    s = d.layers[layer]["spacing"] or 36 * d.scale()
    if min(r[2] - r[0], r[3] - r[1]) >= WIDE_W * d.scale():
        s = max(s, WIDE_SP * d.scale())
    return rect_gap(via_rect, r) - s     # < 0: violation


def evaluate(d, pin, down=False):
    """-> dict(sites=[(x,y)], reasons=Counter, planar=bool, up=layer or None)"""
    L = pin["layer"]
    lay = d.layers[L]
    res = dict(sites=[], reasons=collections.Counter(), planar=False, up=None)
    px0, py0, px1, py1 = pin["rect"]
    sc = d.scale()
    dirs = [1] + ([-1] if down else [])
    # planar exit: free corridor beyond a pin end along the pin's long axis
    horiz = (px1 - px0) >= (py1 - py0)
    ends = [(px0 - PLANAR_CORRIDOR * sc, py0, px0, py1), (px1, py0, px1 + PLANAR_CORRIDOR * sc, py1)] if horiz else \
           [(px0, py0 - PLANAR_CORRIDOR * sc, px1, py0), (px0, py1, px1, py1 + PLANAR_CORRIDOR * sc)]
    for e in ends:
        e = tuple(int(v) for v in e)
        sp = d.layers[L]["spacing"] or 36 * sc
        own = pin["name"].rsplit("/", 1)[0]
        blocked = any(s[2] != pin["net"] and rect_gap(e, s[0]) < (0 if (s[1] == "OBS" and s[2] == own) else sp) for s in d.near(L, e, int(sp)))
        if not blocked:
            res["planar"] = True
    if lay["top"]:
        res["reasons"]["top_layer"] += 1
        return res
    for step in dirs:
        U = level_layer(d, lay["level"] + step)
        if U is None:
            continue
        res["up"] = U
        cut = "V%d" % min(lay["level"], lay["level"] + step)
        via = d.vias.get(cut)
        if not via:
            res["reasons"]["no_via"] += 1
            continue
        lo_layer = L if step > 0 else U
        hi_layer = U if step > 0 else L
        # via boxes at origin: lower metal, cut, upper metal (by layer name)
        names = {n: b for n, b in via.items()}
        lowenc = names.get(lo_layer)
        upenc = names.get(hi_layer)
        if lowenc is None or upenc is None:
            res["reasons"]["no_via"] += 1
            continue
        pinbox_layer = lowenc if step > 0 else upenc    # the enclosure that sits on the pin layer
        othbox = upenc if step > 0 else lowenc          # the enclosure on the neighbour layer
        # candidate centres: pin layer tracks across the pin x upper-layer tracks along the pin
        cross_axis = "V" if lay["dir"] == "V" else "H"          # V layer: wires vertical, tracks are x positions
        # track positions the router lines up on: pin layer across the pin, neighbour layer along the pin
        if lay["dir"] == "V":
            xs = track_pos(d, L, "V", px0 - 24 * sc, px1 + 24 * sc)
            ys = track_pos(d, U, "H", py0 - 40 * sc, py1 + 40 * sc)
        else:
            ys = track_pos(d, L, "H", py0 - 24 * sc, py1 + 24 * sc)
            xs = track_pos(d, U, "V", px0 - 40 * sc, px1 + 40 * sc)
        xs = [x for x in xs if px0 <= x <= px1] if lay["dir"] == "V" else xs
        ys = [y for y in ys if py0 <= y <= py1] if lay["dir"] == "H" else ys
        if not xs or not ys:
            res["reasons"]["no_track"] += 1
            continue
        for x in xs:
            for y in ys:
                pb = (x + pinbox_layer[0], y + pinbox_layer[1], x + pinbox_layer[2], y + pinbox_layer[3])
                ob = (x + othbox[0], y + othbox[1], x + othbox[2], y + othbox[3])
                if not (px0 <= x <= px1 and py0 <= y <= py1):
                    res["reasons"]["no_track"] += 1
                    continue
                if pb[0] < px0 or pb[1] < py0 or pb[2] > px1 or pb[3] > py1:
                    res["reasons"]["pin_end"] += 1
                    continue
                die = d.die
                ib = pin["inst"]
                if ob[0] < ib[0] or ob[1] < ib[1] or ob[2] > ib[2] or ob[3] > ib[3] or ob[0] < die[0] or ob[2] > die[2] or ob[1] < die[1] or ob[3] > die[3]:
                    if pin["kind"] == "B" or True:
                        res["reasons"]["edge"] += 1
                        continue
                bad = None
                for s in d.near(U, ob, int(80 * sc)):
                    if s[2] == pin["net"] and s[1] != "PG":
                        continue
                    if spacing_to(d, U, ob, s) < 0:
                        bad = s
                        break
                if bad is not None:
                    res["reasons"]["pg" if bad[1] == "PG" else "obs"] += 1
                    continue
                res["sites"].append((x, y))
    return res


def classify(d, pin, ev, min_sites=1):
    n = len(ev["sites"])
    if n > min_sites:
        return "OK"
    if n >= 1:
        return "FRAGILE"
    if ev["planar"] and not ev["reasons"].get("top_layer"):
        return "PLANAR_ONLY"
    r = ev["reasons"]
    if r.get("top_layer"):
        return "TOP_LAYER"
    if ev["planar"] and not r:
        return "PLANAR_ONLY"
    if r.get("pg"):
        return "UNDER_PG"
    if r.get("pin_end"):
        return "PIN_END"
    if r.get("obs"):
        return "OBSTRUCTION"
    if r.get("edge"):
        return "EDGE"
    return "NO_TRACK"


ACTION = {
    "UNDER_PG": "pg_pin_notch.tcl with OT_PG_PIN_NOTCH_PINS=<--names file> before detail route, or move the stripe in the PDN",
    "PIN_END": "extend the pin in the view (M5/M6 pin patch to the next on-track via) or trim the blocking stripe (pg_pin_notch.tcl)",
    "OBSTRUCTION": "carve the obstruction in the view (pin-side OBS cut) or move the pin",
    "NO_TRACK": "move the pin onto the track grid / lengthen it in the plan (pin_track_snap)",
    "EDGE": "inset the pin from the die / instance edge",
    "TOP_LAYER": "route with image openroad/orfs:asap7lock-ot6 and OT_DRT_TOP_WRONGWAY=1 (patch 80; OT_ORPATCH_PROFILE=ot6-drt)",
    "PORT_CLOCK": "seeded / ECO route: OT_ECO_DRT_PRE_CHAIN=port_clock_reopen.tcl OT_ECO_REOPEN_PORT_CLOCKS=1 (DRT-0206)",
}


def run_check(d, down=False, min_sites=1, limit=0):
    rows, cnt = [], collections.Counter()
    for pin in d.pins:
        if pin["layer"] not in d.layers:
            continue
        ev = evaluate(d, pin, down=down)
        c = classify(d, pin, ev, min_sites)
        tag = "PORT_CLOCK" if pin["kind"] == "B" and pin["sig"] == "CLOCK" else ""
        cnt[c] += 1
        if tag:
            cnt["PORT_CLOCK"] += 1
        if c != "OK" or tag:
            rows.append(dict(cls=c, tag=tag, kind=pin["kind"], name=pin["name"], net=pin["net"], layer=pin["layer"], rect=pin["rect"],
                             sites=len(ev["sites"]), planar=ev["planar"], action=ACTION.get(c, "") or ACTION.get(tag, ""), reasons=dict(ev["reasons"])))
        if limit and sum(1 for _ in rows) >= limit:
            break
    return rows, cnt


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("pins")
    c.add_argument("--json")
    c.add_argument("--tsv")
    c.add_argument("--names", help="write the inst/pin names of the pins a PG stripe trim can free (UNDER_PG, or PIN_END with a PG blocker): input of pg_pin_notch.tcl OT_PG_PIN_NOTCH_PINS")
    c.add_argument("--down", action="store_true", help="also count vias down to the layer below (the router's pin access is up-only)")
    c.add_argument("--min-sites", type=int, default=1, help="a pin with <= N legal sites is FRAGILE")
    k = sub.add_parser("dump-cmd")
    k.add_argument("odb")
    k.add_argument("out")
    a = ap.parse_args(argv)
    if a.cmd == "dump-cmd":
        import os
        here = os.path.dirname(os.path.abspath(__file__))
        print("DB=%s OUT=%s openroad -no_init -exit %s" % (a.odb, a.out, os.path.join(here, "pin_access_dump.tcl")))
        return 0
    d = Dump.read(a.pins)
    rows, cnt = run_check(d, a.down, a.min_sites)
    bad = [r for r in rows if r["cls"] not in ("OK", "FRAGILE", "PLANAR_ONLY")]
    summary = dict(pins=len(d.pins), classes=dict(cnt), failing=len(bad))
    print("PIN_ACCESS_CHECK " + json.dumps(summary, sort_keys=True))
    for r in rows[:60]:
        if r["cls"] != "OK":
            print("PAC %-11s %s %s %s %s sites=%d planar=%d %s" % (r["cls"], r["kind"], r["name"], r["layer"], r["rect"], r["sites"], r["planar"], r["reasons"]))
    if a.json:
        json.dump(dict(summary=summary, rows=rows), open(a.json, "w"), indent=1)
    if a.names:
        with open(a.names, "w") as f:
            for r in rows:
                if r["kind"] == "I" and (r["cls"] == "UNDER_PG" or (r["cls"] == "PIN_END" and r["reasons"].get("pg"))):
                    f.write(r["name"] + "\n")
    if a.tsv:
        with open(a.tsv, "w") as f:
            for r in rows:
                f.write("\t".join(str(v) for v in (r["cls"], r["tag"], r["kind"], r["name"], r["net"], r["layer"], *r["rect"], r["sites"], json.dumps(r["reasons"], sort_keys=True))) + "\n")
    return 3 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
