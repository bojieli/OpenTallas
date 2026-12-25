#!/usr/bin/env python3
"""leg_cross_check.py PLAN.json --lefroot TREE [--types T,T..] [--top 11] [--max-use 0.5] | --selftest          (version 2)

Finds station legs that can only go over a hard core and says whether the metal above the core has room for them.
A leg is the way between two neighbouring points of a relay chain: source -> stations -> sink (internal_stations) or station ->
station (ft_slots).  A bit crosses when BOTH L-shaped ways between its two points run through the outline of a placed core.

Every bit is checked where its place is known: stations with bit_sites_um, and face pins (spread evenly over the bus window).
Elsewhere only the centre of the bus is known; such legs are counted as "centre only" and a result says nothing about outer bits.

For each crossing leg, two numbers at the fullest place above the core (bins of 8.64 um across the direction of the wires):
  need  wires per um, summed over ALL crossing legs of all buses in that direction; a bit may fan out 20 um to either side,
        a bus with only its centre known starts as wide as its registers stand (square, 0.76 um2 per bit)
  free  tracks per um on M6..--top in that direction, less the tile power straps (M6, M7) and less every track on which the core's own
        LEF has a shape (OBS or pin, M6 and up) anywhere along the core; M5 and below count as blocked
  NOTE  need <= --max-use x free       STOP  need > --max-use x free, or no LEF for the core, or a rotation the tool does not know
--max-use 0.5 is a chosen margin for all other wiring, not a value calibrated on routed blocks.
  UNSURE  one end is given only as the centre of a logic region (or of a core's pins): both numbers are shown, but the place is an estimate and
          the picture has to decide; not a pass.  These wires are left out of "need" of the other legs.
LONG  the leg itself is longer than --max-way (350 um); that limit belongs to the leg-length check and does not change the verdict.
Not for S81 leaves (ot_s81sl_leaf__*): their relays stand between tightly packed cores and only group centres are known; the tool reports
STOPs there although such leaves have been routed.  Made for the slice, service and column rows.
Not looked at: other nets above the core, vias down at the core edge, slew of the span over the core (span is printed: no cell can stand
there), chains without coordinates (listed as NOT-CHECKED).
Exit 0 neither STOP nor UNSURE, 1 at least one of them, 2 nothing could be checked or bad input.
"""
import argparse, collections, json, os, re, sys

PITCH = {6: .064, 7: .064, 8: .080, 9: .080, 10: .124, 11: .124}      # make_tracks.tcl; even = horizontal, odd = vertical
STRAP = {6: .816 / 4.32, 7: .816 / 8.64}                             # tile power pair 0.288+0.096+0.288 with 0.072 space on both sides
BIN, FAN, CELL = 8.64, 20.0, .76


def boxes(t):
    out, seen = [], set()
    for c in list(t.get("hard_cores") or []) + [c for c in t.get("contents") or [] if c.get("lef")]:
        o, s = c.get("origin_um"), c.get("outline_um")
        if o and s and c.get("inst") not in seen:
            seen.add(c.get("inst"))
            out.append((c.get("inst"), (o[0], o[1], o[0] + s[0], o[1] + s[1]), c))
    return out


def hits(u, v, bx, e):
    """names of the cores whose outline (shrunk by e) the axis-parallel piece u-v runs through"""
    x0, x1, y0, y1 = min(u[0], v[0]), max(u[0], v[0]), min(u[1], v[1]), max(u[1], v[1])
    return {b[0] for b in bx if x0 < b[1][2] - e and x1 > b[1][0] + e and y0 < b[1][3] - e and y1 > b[1][1] + e}


def path(pts, bx, e):
    s = set()
    for a, b in zip(pts, pts[1:]):
        s |= hits(a, b, bx, e)
    return s


def pins(t, bus, p, width, bits):
    """one place per bit for a face pin of the whole bus, else the centre"""
    b = next((b for b in t.get("buses") or [] if b.get("name") == bus), None)
    if not b or not b.get("window_um") or not b.get("width") or b["width"] < 2 or (bits or b["width"]) != b["width"] or width != b["width"]:
        return [p]
    W, H = t["outline_um"]
    f, (a, z), n = b.get("face"), b["window_um"], b["width"]
    if f not in ("N", "S", "E", "W") or abs({"E": p[0] - W, "W": p[0], "N": p[1] - H, "S": p[1]}[f]) > 12:
        return [p]
    c = [a + (z - a) * (i + .5) / n for i in range(n)]
    if b.get("order", "lsb_low") != "lsb_low":
        c.reverse()
    return [(p[0], v) if f in "EW" else (v, p[1]) for v in c]


def face_pin(t, p):
    W, H = t["outline_um"]
    return min(p[0], W - p[0], p[1], H - p[1]) <= 12


def chains(t):
    """bus, points (one place per bit, or the centre only), labels, bits"""
    wd = {b["name"]: b.get("width") for b in t.get("buses") or []}
    for e in t.get("internal_stations") or []:
        bus = e.get("conn", "?").split(":")[-1]
        r = [[tuple(p)] for p in e.get("regs_um") or []]
        for k, l in enumerate(e.get("bit_sites_um") or []):
            if k < len(r) and l:
                r[k] = [tuple(p) for p in l]
        w = max([len(x) for x in r] + [0])
        w = w if w > 1 else e.get("bits") or wd.get(bus) or 1
        a, z = e.get("from_um"), e.get("to_um")
        pts = ([pins(t, bus, tuple(a), w, e.get("bits"))] if a else []) + r + ([pins(t, bus, tuple(z), w, e.get("bits"))] if z else [])
        yield bus, pts, (["source"] if a else []) + ["station %d" % i for i in range(len(r))] + (["sink"] if z else []), w
    for e in t.get("ft_slots") or []:
        r = [[tuple(p)] for p in e.get("regs_um") or []]
        bus = str(e.get("name") or e.get("conn") or "ft")
        yield bus, r, ["station %d" % i for i in range(len(r))], e.get("bits") or e.get("width") or wd.get(bus.split(":")[-1]) or 1


LEFS = {}


def lef_shapes(path_):
    """layer -> [x0, y0, x1, y1] of every OBS and pin shape on M6 and up"""
    if path_ not in LEFS:
        out, l = collections.defaultdict(list), None
        for x in open(path_, errors="replace"):
            q = x.split()
            if not q:
                continue
            if q[0] == "LAYER":
                m = re.fullmatch(r"M(\d+)", q[1])
                l = int(m[1]) if m else None
            elif l and l >= 6 and q[0] in ("RECT", "POLYGON"):
                v = [float(z) for z in q[1:] if re.fullmatch(r"-?\d+\.?\d*(e-?\d+)?", z)]
                if q[0] == "RECT":
                    v = v[-4:]
                out[l].append((min(v[0::2]), min(v[1::2]), max(v[0::2]), max(v[1::2])))
        LEFS[path_] = out
    return LEFS[path_]


def supply(core, box, d, k, roots, top):
    """free tracks per um in bin k across direction d (0 = horizontal wires), None = unknown"""
    lef = core.get("free_test") or next((os.path.join(r, core["lef"]) for r in roots if core.get("lef") and os.path.isfile(os.path.join(r, core["lef"]))), None)
    o = core.get("orient") or "R0"
    if lef is None or o not in ("R0", "MX", "MY", "R180"):
        return None
    ax = 1 if d == 0 else 0
    L = box[ax + 2] - box[ax]
    lo, hi = k * BIN, min((k + 1) * BIN, L)
    if o == "R180" or o == ("MX" if ax else "MY"):
        lo, hi = L - hi, L - lo
    sh, s = lef if isinstance(lef, dict) else lef_shapes(lef), 0.0
    for m in range(6, top + 1):
        if m % 2 != d:
            continue
        iv, used, at = sorted((max(r[ax], lo), min(r[ax + 2], hi)) for r in sh.get(m, []) if r[ax] < hi and r[ax + 2] > lo), 0.0, lo
        for a, b in iv:
            if b > at:
                used += b - max(a, at)
                at = b
        s += (1 - STRAP.get(m, 0)) / PITCH[m] * (1 - used / (hi - lo))
    return s


def check_type(t, roots=(), top=11, use=.5, e=0.5):
    """-> findings, legs, legs checked bit by bit, chains without coordinates, cores"""
    bx = boxes(t)
    box = {b[0]: b for b in bx}
    rep, n, nbit, skip, dem = [], 0, 0, [], collections.defaultdict(float)
    for bus, pts, lab, w in chains(t):
        if len(pts) < 2:
            skip.append(bus)
            continue
        for i, (P, Q) in enumerate(zip(pts, pts[1:])):
            n += 1
            if len(P) > 1 and len(Q) > 1 and len(P) != len(Q):
                raise SystemExit("%s: %s and %s of one chain have %d and %d bit places" % (bus, lab[i], lab[i + 1], len(P), len(Q)))
            m = max(len(P), len(Q))
            nbit += m > 1
            A = P + Q
            x0, x1, y0, y1 = min(p[0] for p in A), max(p[0] for p in A), min(p[1] for p in A), max(p[1] for p in A)
            near = [b for b in bx if b[1][0] < x1 and b[1][2] > x0 and b[1][1] < y1 and b[1][3] > y0] if m > 1 else bx
            near = near or [b for b in bx if b[1][0] <= x1 and b[1][2] >= x0 and b[1][1] <= y1 and b[1][3] >= y0]
            if not near:
                continue
            fuzzy = any(l in ("source", "sink") and len(p) == 1 and not face_pin(t, p[0]) for l, p in ((lab[i], P), (lab[i + 1], Q)))
            half = [(w * CELL) ** .5 / 2 if len(p) == 1 and w > 1 else 0 for p in (P, Q)]
            g = dict(fuzzy=fuzzy, bus=bus, width=w, leg="%s -> %s" % (lab[i], lab[i + 1]), cores=set(), bits=[], of=m, length=0, span=0, at=set())
            for k in range(m):
                p, q = P[k] if len(P) > 1 else P[0], Q[k] if len(Q) > 1 else Q[0]
                ways = [[p, (p[0], q[1]), q], [p, (q[0], p[1]), q]]
                h = [path(y, near, e) for y in ways]
                if not (h[0] and h[1]):
                    continue
                y = ways[0] if len(h[0]) <= len(h[1]) else ways[1]
                g["bits"].append(k)
                l = abs(p[0] - q[0]) + abs(p[1] - q[1])
                if l >= g["length"]:
                    g.update(length=l, frm=p, to=q)
                for j_, (u, v) in enumerate(zip(y, y[1:])):
                    fan = FAN + half[j_]                                             # piece 1 runs at the place of p, piece 2 at that of q
                    d = 0 if u[1] == v[1] else 1                                     # 0 horizontal wires, 1 vertical wires
                    for c in hits(u, v, near, e):
                        b = box[c][1]
                        g["cores"].add(c)
                        g["span"] = max(g["span"], min(max(u[d], v[d]), b[d + 2]) - max(min(u[d], v[d]), b[d]))
                        r = u[1 - d] - b[1 - d]
                        L = b[3 - d] - b[1 - d]
                        for j in range(max(0, int((r - fan) // BIN)), int(min(r + fan, L - 1e-6) // BIN) + 1):
                            lo, hi = max(j * BIN, r - fan), min((j + 1) * BIN, L, r + fan)
                            if hi > lo:
                                dem[c, d, j, fuzzy] += (w if m == 1 else 1) * (hi - lo) / (2 * fan) / (min((j + 1) * BIN, L) - j * BIN)
                                g["at"].add((c, d, j, fuzzy))
            if g["bits"]:
                rep.append(g)
    sup = {a: supply(box[a[0]][2], box[a[0]][1], a[1], a[2], roots, top) for a in dem}
    for a in [a for a in dem if a[3]]:                                               # region centres see all wires, exact legs only exact ones
        dem[a] += dem.get(a[:3] + (False,), 0)
    for g in rep:
        un = [a for a in g["at"] if sup[a] is None]
        a = un[0] if un else max(g["at"], key=lambda a: dem[a] / max(sup[a], 1e-9))
        g.update(need=dem[a], free=sup[a], where=a, kind="UNSURE" if g["fuzzy"] else "STOP" if un or dem[a] > use * sup[a] else "NOTE", cores=sorted(g["cores"]))
    return rep, n, nbit, skip, len(bx)


def selftest():
    def mk(regs, frm, to, core=(300, 100, 100, 100), w=64, shapes=None, win=None, orient="R0", **k):
        c = dict(inst="u_x", origin_um=core[:2], outline_um=core[2:], orient=orient, free_test=shapes if shapes is not None else {0: []})
        if shapes == "none":
            del c["free_test"]
        return dict(outline_um=[800, 400], hard_cores=[c], buses=[dict(name="b", width=w, face="E", window_um=win)],
                    internal_stations=[dict(conn="bus:b", regs_um=regs, from_um=frm, to_um=to, **k)])
    st, ed = ([[250, 150], [450, 150]], [5, 150]), [795, 150]
    full = {m: [(0, 0, 100, 100)] for m in PITCH}
    far = mk([[320, 50], [320, 300]], [320, 5], [320, 400], w=2, bit_sites_um=[[[320, 50], [280, 50]], [[320, 300], [280, 300]]])
    half = {m: [(0, 0, 100, 30)] for m in (6, 8, 10)}                                 # lower 30 um blocked for horizontal wires
    low = ([[250, 125], [450, 125]], [5, 125], [795, 125])
    want = [("clear of the core", mk([[250, 250], [450, 250]], [100, 250], [700, 250]), []),
            ("L way free", mk([[250, 50], [450, 150]], [100, 50], ed), []),
            ("few wires over the core", mk(*st, ed), ["NOTE"]),
            ("too many wires", mk(*st, ed, w=3000), ["STOP"]),
            ("metal above the core used up", mk(*st, ed, shapes=full), ["STOP"]),
            ("no view", mk(*st, ed, shapes="none"), ["STOP"]),
            ("one bit over the core, centre too", far, ["NOTE"]),
            ("only the outer pins cross", mk([[250, 210]], [5, 220], [800, 210], w=100, win=[110, 310], bit_sites_um=[[[250, 111 + 2 * i] for i in range(100)]]), ["NOTE"]),
            ("lower half blocked, wires low", mk(*low, w=600, shapes=half), ["STOP"]),
            ("same, core mirrored in y", mk(*low, w=600, shapes=half, orient="MX"), ["NOTE"]),
            ("source is a region centre", mk([[450, 150]], [100, 150], ed, w=3000), ["UNSURE"]),
            ("rotation not known", mk(*st, ed, orient="R90"), ["STOP"])]
    two = mk(*st, ed, w=900)
    one = [r["kind"] for r in check_type(two)[0]]
    two["internal_stations"].append(dict(two["internal_stations"][0]))
    want.append(("two buses together too many (one alone: %s)" % one, two, ["STOP", "STOP"]))
    bad = [(n, [r["kind"] for r in check_type(t)[0]], w) for n, t, w in want if [r["kind"] for r in check_type(t)[0]] != w]
    if one != ["NOTE"]:
        bad.append(("one bus alone", one, ["NOTE"]))
    print("SELFTEST", "FAIL %s" % bad if bad else "PASS %d cases" % len(want))
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan", nargs="?")
    ap.add_argument("--types")
    ap.add_argument("--lefroot", action="append", default=[])
    ap.add_argument("--top", type=int, default=11)
    ap.add_argument("--max-use", type=float, default=.5)
    ap.add_argument("--max-way", type=float, default=350.0)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.plan:
        ap.error("plan missing")
    P = json.load(open(a.plan))
    P = P.get("partition_types") or P
    stop = note = legs = lbit = uns = 0
    for x in a.types.split(",") if a.types else sorted(P):
        if x not in P:
            print("%s: not in the plan" % x)
            return 2
        if not isinstance(P[x], dict) or not P[x].get("outline_um"):
            continue
        rep, n, nbit, skip, nb = check_type(P[x], a.lefroot, a.top, a.max_use)
        legs, lbit = legs + n, lbit + nbit
        s = sum(r["kind"] == "STOP" for r in rep)
        u = sum(r["kind"] == "UNSURE" for r in rep)
        stop, note, uns = stop + s, note + len(rep) - s - u, uns + u
        print("%s: legs %d (bit by bit %d, centre only %d), cores %d, STOP %d, UNSURE %d, NOTE %d%s" % (x, n, nbit, n - nbit, nb, s, u, len(rep) - s - u,
              ", NOT-CHECKED (no coordinates) %d: %s" % (len(skip), ",".join(sorted(set(skip))[:6])) if skip else ""))
        for r in sorted(rep, key=lambda r: ("STOP UNSURE NOTE".index(r["kind"]), -r["need"])):
            c, d = r["where"][:2]
            print("  %s%s %s width %d %s, %s, worst (%.0f,%.0f) -> (%.0f,%.0f) %.0f um, %.0f um over %s; need %.1f of free %s %s tracks/um over %s" % (
                r["kind"], " LONG" if r["length"] > a.max_way else "", r["bus"], r["width"], r["leg"],
                "bits %d of %d" % (len(r["bits"]), r["of"]) if r["of"] > 1 else "centre only", r["frm"][0], r["frm"][1], r["to"][0], r["to"][1], r["length"],
                r["span"], ",".join(r["cores"][:4]), r["need"], "UNKNOWN" if r["free"] is None else "%.1f" % r["free"], "vertical" if d else "horizontal", c))
    print("LEG-CHECK v2", "STOP %d UNSURE %d NOTE %d" % (stop, uns, note), "in %d legs, %d bit by bit, %d with the centre of the bus only" % (legs, lbit, legs - lbit))
    return 2 if not legs else 1 if stop or uns else 0


if __name__ == "__main__":
    sys.exit(main())
