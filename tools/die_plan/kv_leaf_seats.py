#!/usr/bin/env python3
"""kv_leaf_seats.py DRAFTROW CHAINS.json OUT.json [--only REGEX] [--rs 2] [--y0 4.32] [--taplimit] [--regs FILE] [--bits-per-um 23]

One seat per register of the kv_leaf t2 relay chains (successor of the lane script kvseat3.py 92d43bbe8006).
CHAINS: [{"inst","W","depth","reset":0/1,"bits":[b..],"places":[[x,y] per stage],"src":[[x,y] per bit],"dst":[[x,y] per bit]}..]
Seat = lower left corner of the register, on the kit's station grid x = 4.32 + c*2.16, y = Y0 + r*0.27 (every RS-th row).

Changes against kvseat3 (REVIEW-KVLEAF-GUNIT, 28 Dec):
  B  stage centres: a centre is only taken when the bank-to-bank route (either L of the Manhattan path) from the previous
     stage centre to it, and from it to the next given place, clears every hard-core halo and every channel under 60 um.
     After seating, every route between consecutive stage centres is checked again; a blocked one fails the run.
  D  ribbons: each stage is a bit-ordered ribbon laid ACROSS the travel direction (previous centre -> next place),
     about bits / BITS_PER_UM um wide (default 23 bits per um).  The station grid keeps 3 of 4 grid places free, which is
     the repeater space.  Bit order is kept from stage to stage; the ribbon end that gives the shorter wires takes bit 0.
  names: a depth-1 chain (RTL g_one) is a plain register `<inst>.q[b]` in the netlist, not `<inst>.genblk1.g_one.line[b]`.
     With --regs (netlist register list, one name per line, or a geom dump with "I\t...\tNAME" lines) every key is
     looked up: the first existing name of its aliases is written; a key with no existing register is DROPPED (not written,
     listed in OUT.dropped.tsv).  Without --regs depth-1 keys are written as `.q[b]` and nothing is checked.
Single-seat repair (--repair-cells, default 2500 nearest free cells, about +-40 um): a register with a leg over the limit
moves to the nearest free cell that keeps both legs under it AND both of its routes clear (B).
Fails closed (exit 1): a bit without a free seat, a hop over 405 um, a double key, or a blocked bank-to-bank route;
with --regs also when no key is written or more than --max-dropped (default 0.01) of the keys are dropped.
"""
import collections
import json
import math
import re
import sys

A = sys.argv
if len(A) < 4:
    sys.exit(__doc__)
D = json.load(open(A[1])); CH = json.load(open(A[2]))
opt = lambda k, dflt=None: A[A.index(k) + 1] if k in A else dflt
RS = int(opt("--rs", 2)); only = re.compile(opt("--only")) if "--only" in A else None
BPU = float(opt("--bits-per-um", 23)); RN = int(opt("--repair-cells", 2500))
X0, Y0, PX, PY = 4.32, float(opt("--y0", 4.32)), 2.16, .27 * RS
W, H = D["outline_um"]; CW = 1.08; LIM = 405.; HALO = 1.08 + .02
B = [(c["origin_um"][0], c["origin_um"][1], c["origin_um"][0] + c["outline_um"][0], c["origin_um"][1] + c["outline_um"][1], c["inst"]) for c in D["hard_cores"]]
no = [(b[0] - HALO - CW, b[1] - HALO - .27, b[2] + HALO, b[3] + HALO) for b in B]
nar = []   # channels under 60 um between two blocks or a block and the edge: no bank there, no bank route through
E = [(-9, 0, 0, H, "W"), (W, 0, W + 9, H, "E"), (0, -9, W, 0, "S"), (0, H, W, H + 9, "N")]
for i, a in enumerate(B):
    for b in B + E:
        if b is a:
            continue
        lo, hi = max(a[1], b[1]), min(a[3], b[3])
        if hi - lo > 0 and 0 < b[0] - a[2] < 60: nar.append((a[2] - CW, lo, b[0], hi))
        if b in E and hi - lo > 0 and 0 < a[0] - b[2] < 60: nar.append((b[2] - CW, lo, a[0], hi))
        lo, hi = max(a[0], b[0]), min(a[2], b[2])
        if hi - lo > 0 and 0 < b[1] - a[3] < 60: nar.append((lo - CW, a[3] - .27, hi, b[1]))
        if b in E and hi - lo > 0 and 0 < a[1] - b[3] < 60: nar.append((lo - CW, b[3] - .27, hi, a[1]))
res = []   # taps and reserved places of the draft
for t in D.get("taps") or []: res.append((t["xy"][0] - 6 - CW, t["xy"][1] - 3, t["xy"][0] + 6, t["xy"][1] + 3))
for r in D.get("reserved_um") or []: res.append((r[0] - CW, r[1] - .27, r[2], r[3]))
S = 25.
G = collections.defaultdict(list); GR = collections.defaultdict(list)   # GR: blocks + narrow channels only (routes)
for L, grids in ((no, (G, GR)), (nar, (G, GR)), (res, (G,))):
    for q in L:
        for i in range(int(q[0] // S), int(q[2] // S) + 1):
            for j in range(int(q[1] // S), int(q[3] // S) + 1):
                for g in grids: g[i, j].append(q)
inside = lambda g, x, y: any(q[0] < x < q[2] and q[1] < y < q[3] for q in g.get((int(x // S), int(y // S)), ()))
bad = lambda x, y: inside(G, x, y)
badr = lambda x, y: inside(GR, x, y)


def seg_ok(a, b, skip=()):
    """Exact test of an axis-parallel segment against the block / narrow-channel boxes (open boxes, as `inside`).
    `skip`: boxes that hold an end of the whole route (a core pin sits in its core's halo; the route may leave it)."""
    x0, x1 = sorted((a[0], b[0])); y0, y1 = sorted((a[1], b[1]))
    for i in range(int(x0 // S), int(x1 // S) + 1):
        for j in range(int(y0 // S), int(y1 // S) + 1):
            for q in GR.get((i, j), ()):
                if q in skip: continue
                if q[0] < x1 and x0 < q[2] and q[1] < y1 and y0 < q[3]: return False
                if x0 == x1 and q[0] < x0 < q[2] and q[1] < y1 and y0 < q[3]: return False
                if y0 == y1 and q[1] < y0 < q[3] and q[0] < x1 and x0 < q[2]: return False
    return True


RC = {}
# in-core exemption guard: only a route END (a source / sink bit pin or the centre of a chain's source / sink bits) may
# sit inside a block halo and leave it; a seat or stage centre inside a box gets no exemption, so its route is blocked.
_pk = lambda p: (round(p[0], 1), round(p[1], 1))
PINS = set()
for _c in CH:
    _s = [tuple(p) for p in _c["src"]]; _d = [tuple(p) for q in _c["dst"] for p in (q if q and isinstance(q[0], list) else [q] if q else [])] or _s
    PINS.update(map(_pk, _s + _d)); PINS.update((_pk((sum(p[0] for p in L) / len(L), sum(p[1] for p in L) / len(L))) for L in (_s, _d) if L))
pin = lambda p: _pk(p) in PINS


def route_ok(a, b):
    """B: the bank-to-bank route clears blocks and narrow channels on at least one of the two L shapes."""
    k = (round(a[0], 1), round(a[1], 1), round(b[0], 1), round(b[1], 1))
    if k not in RC:
        sk = {q for p in (a, b) if pin(p) for q in GR.get((int(p[0] // S), int(p[1] // S)), ()) if q[0] < p[0] < q[2] and q[1] < p[1] < q[3]}
        RC[k] = (seg_ok(a, (b[0], a[1]), sk) and seg_ok((b[0], a[1]), b, sk)) or (seg_ok(a, (a[0], b[1]), sk) and seg_ok((a[0], b[1]), b, sk))
    return RC[k]


occ = set(); d = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1]); CM = int((W - X0 * 2 - CW) / PX); RM = int((H - 2 * Y0) / PY) - 1


def cells(x, y, n):   # n free cells nearest to (x,y); rows are finer than columns in um (single-seat repair only)
    c0, r0 = round((x - X0) / PX), round((y - Y0) / PY); out = []; rad = 0
    while len(out) < n and rad < 400:
        for dr in range(-rad, rad + 1):
            for dc in {rad - abs(dr), abs(dr) - rad}:
                c, r = c0 + dc, r0 + dr * 3
                for rr in (r, r + 1, r + 2):
                    if 0 <= c <= CM and 0 <= rr <= RM and (c, rr) not in occ:
                        p = (round(X0 + c * PX, 3), round(Y0 + rr * PY, 3))
                        if not bad(*p): out.append((c, rr, p))
        rad += 1
    return out


def dims(n, ax):
    """D: ribbon of n bits across travel axis ax (0 = travel in x): (grid cells across, grid cells along)."""
    wr = n / BPU
    if ax == 0:
        across = max(1, int(wr / PY)); along = int(math.ceil(n / across))
    else:
        across = max(1, int(wr / PX)); along = int(math.ceil(n / across))
    return across, along


def half(n, ax):
    across, along = dims(n, ax)
    return ((along * PX / 2, across * PY / 2) if ax == 0 else (across * PX / 2, along * PY / 2))


def ribbon(t, n, ax, xa=1):
    """Free grid cells of the ribbon centred at t; it grows along the travel direction (up to 3x) around blocked cells.
    xa > 1: xa times as many lanes across (a thicker, shorter ribbon where stacked stages took the cells near t)."""
    across, along = dims(n, ax); c0, r0 = round((t[0] - X0) / PX), round((t[1] - Y0) / PY)
    if xa > 1: across *= xa; along = int(math.ceil(n / across))
    for grow in range(0, 2 * along + 1):
        L = along + grow; out = []
        for u in range(-(across // 2), across - across // 2):
            for v in range(-(L // 2), L - L // 2):
                c, r = (c0 + v, r0 + u) if ax == 0 else (c0 + u, r0 + v)
                if 0 <= c <= CM and 0 <= r <= RM and (c, r) not in occ:
                    p = (round(X0 + c * PX, 3), round(Y0 + r * PY, 3))
                    if not bad(*p): out.append((c, r, p))
        if len(out) >= n:
            return out
    return out


tap = [(t["name"], t["xy"]) for t in D.get("taps") or [] if t.get("kind") != "early"]; T = collections.defaultdict(list)
for nm, p in tap: T[int(p[0] // 400), int(p[1] // 400)].append((nm, p))


def ntap(p):
    i, j = int(p[0] // 400), int(p[1] // 400); L = [t for a in range(i - 2, i + 3) for b in range(j - 2, j + 3) for t in T.get((a, b), ())]
    return min(((d(p, t[1]), t[0]) for t in L), default=(9e9, None))


OFF = sorted(((a * 8, b * 8) for a in range(-22, 23) for b in range(-22, 23)), key=lambda v: abs(v[0]) + abs(v[1]))
mid = lambda L: (sum(p[0] for p in L) / len(L), sum(p[1] for p in L) / len(L))
far_ = lambda a, L: max(d(a, p) for p in L)


def centre(t, prev, nx, rest, n, nxc, ax):
    """Nearest place to t whose ribbon keeps both hops, sits off blocks / narrow channels / tap pads, tap not over 1000,
    and (B) whose routes from the previous centre and to the next place clear blocks and narrow channels.
    Returns (place, route_clear)."""
    hx, hy = half(n, ax); best = None; bestb = None; pm = mid(prev)
    for ox, oy in OFF:
        p = (t[0] + ox, t[1] + oy)
        if not (8 < p[0] < W - 8 and 8 < p[1] < H - 8) or any(bad(p[0] + a, p[1] + b) for a, b in ((0, 0), (-hx, -hy), (hx, -hy), (-hx, hy), (hx, hy), (0, -hy), (0, hy), (-hx, 0), (hx, 0))):
            continue
        if not (route_ok(pm, p) and route_ok(p, nxc)):
            if bestb is None: bestb = (0, p)   # nearest place, kept only when no place has a clear route
            continue
        a = far_(p, prev); b = far_(p, nx) / rest; u = ntap(p); over_ = max(0, a - 385) + max(0, b - 385)
        v = over_ * 20 + abs(ox) + abs(oy) + (400 if TAPL and load[u[1]] + n > 1000 else 0)
        if best is None or v < best[0]: best = (v, p)
        if v - over_ * 20 <= abs(ox) + abs(oy) or (best and best[0] < abs(ox) + abs(oy)): break
    if best: return best[1], True
    return (bestb[1] if bestb else t), False


TAPL = '--taplimit' in A; O = {}; noend = []; mvn = []; over = []; nofree = []; dbl = 0; mv = []; load = collections.Counter(); far = []; leg = []
KEY = lambda c, k, b: c["inst"] + ".genblk1." + ("g_line.line[%d]" % (c["W"] * k + b) if c["depth"] > 1 else "g_one.line[%d]" % b)
CH = [c for c in CH if not only or only.search(c["inst"])]
CH.sort(key=lambda c: -len(c["bits"]) * c["depth"])
cent = {}   # inst -> [source centre, stage centres.., sink centre]
for c in CH:
    n = len(c["bits"]); prev = [tuple(p) for p in c["src"]]; dst = [[tuple(p) for p in q] if q and isinstance(q[0], list) else [tuple(q)] if q else [] for q in c["dst"]]; dfl = [p for q in dst for p in q] or prev
    cent[c["inst"]] = [mid(prev)]; rank = None
    for k in range(c["depth"]):
        t0 = c["places"][k]; rest = c["depth"] - k
        nxc = tuple(c["places"][k + 1]) if k + 1 < c["depth"] else mid(dfl)
        pm = mid(prev); ax = 0 if abs(nxc[0] - pm[0]) >= abs(nxc[1] - pm[1]) else 1
        t, _ = centre(t0, prev, dfl, rest, n, nxc, ax)
        cr = 1 - ax   # D: lanes across the travel direction, in bit order
        order = sorted(range(n), key=lambda i: (prev[i][cr], prev[i][ax])) if rank is None else sorted(range(n), key=lambda i: rank[i])

        def pick(t, xa=1):
            F = ribbon(t, n, ax, xa)
            if len(F) < n:
                F = cells(t[0], t[1], n)
                if len(F) < n: return None
                F = sorted(F, key=lambda f: d(f[2], t))[:n]
            else:
                F = sorted(F, key=lambda f: (abs(f[2][ax] - t[ax]), abs(f[2][1 - ax] - t[1 - ax])))[:n]   # the n nearest the ribbon centre line
            F.sort(key=lambda f: (f[2][cr], f[2][ax]))
            fw = sum(d(prev[i], F[z][2]) for z, i in enumerate(order)); bw = sum(d(prev[i], F[n - 1 - z][2]) for z, i in enumerate(order))
            return F[::-1] if bw < fw else F
        F = pick(t)
        if F is None: nofree.append((c["inst"], k)); break
        # a ribbon grown along the travel direction (stacked stages, blocked cells) can put its end registers past the leg
        # limit although the centre is within it (29 Dec: u_sid st0, 405-407 um): a thicker ribbon (2-6x the lanes across) at
        # the same centre, else shift the centre back by the excess
        exf = lambda F: max(d(prev[i], F[z][2]) for z, i in enumerate(order)) - (LIM - 2)
        exs = lambda F: max((max(d(F[z][2], q) for q in dst[i]) for z, i in enumerate(order) if dst[i]), default=0) - (LIM - 2) if rest == 1 else -1
        if exf(F) > 0:
            for xa in (2, 3, 4, 6):
                F2 = pick(t, xa)
                if F2 is not None and exf(F2) <= 0 and exs(F2) <= 0: F = F2; break
        for _ in range(4):
            ex = exf(F); exn = exs(F)
            if ex <= 0 or exn > -ex: break
            j = 0 if abs(pm[0] - t[0]) >= abs(pm[1] - t[1]) else 1; s_ = 1 if pm[j] > t[j] else -1
            t2 = (t[0] + s_ * (ex + 1) * (j == 0), t[1] + s_ * (ex + 1) * (j == 1))
            if bad(*t2) or not (route_ok(pm, t2) and route_ok(t2, nxc)): break
            F2 = pick(t2)
            if F2 is None: break
            t, F = t2, F2
        # B on the seated ribbon: free cells can sit off the centre (29 Dec: a 1-bit stage 17 um off its clear centre, into a
        # core halo where both L routes from its source are blocked); retry the nearest centres whose ribbon keeps B and the legs
        cp = cent[c["inst"]][-1]
        rclear = lambda F: route_ok(cp, mid([f[2] for f in F])) and route_ok(mid([f[2] for f in F]), nxc)
        if not rclear(F):
            for o in OFF[1:300]:
                t2 = (t[0] + o[0], t[1] + o[1])
                if bad(*t2) or not (8 < t2[0] < W - 8 and 8 < t2[1] < H - 8): continue
                F2 = pick(t2)
                if F2 is not None and rclear(F2) and exf(F2) <= 2 and exs(F2) <= 2: t, F = t2, F2; break
        rank = {i: z for z, i in enumerate(order)}; cur = [None] * n
        for z, i in enumerate(order): cur[i] = F[z][2]; occ.add(F[z][:2])
        for i, b in enumerate(c["bits"]):
            key = KEY(c, k, b)
            if key in O: dbl += 1
            O[key] = list(cur[i]); g = d(prev[i], cur[i]); leg.append(g)
            if g > LIM: over.append((round(g), c["inst"][-34:], k, b))
            a = ntap(cur[i]); load[a[1]] += 1; far.append(a[0])
        mvn.append((d(t0, t), c['inst'][-34:] + ' st%d' % k)); mv.append(d(t0, mid(cur))); prev = cur; cent[c["inst"]].append(mid(cur))
    else:
        cent[c["inst"]].append(mid(dfl))
        for i, b in enumerate(c["bits"]):
            if not dst[i]: noend.append((c["inst"][-34:], b)); continue
            g = max(d(prev[i], q) for q in dst[i]); leg.append(g)
            if g > LIM: over.append((round(g), c["inst"][-34:], "end", b))
# single seats: every register with a leg over the limit goes to the nearest free cell that keeps both of its legs
fixed = 0
CI = {c["inst"][-34:]: [] for c in CH}; [CI[c["inst"][-34:]].append(c) for c in CH]


def legs(c, i, p, k, routes=False):
    """longest leg of register (c, bit i, stage k) when seated at p; with routes=True, 9e9 when a leg's route is blocked (B)."""
    b = c["bits"][i]; q = c["dst"][i]; q = [tuple(z) for z in q] if q and isinstance(q[0], list) else [tuple(q)] if q else []
    pr = tuple(c["src"][i]) if k == 0 else O[KEY(c, k - 1, b)]; nx = [O[KEY(c, k + 1, b)]] if k + 1 < c["depth"] else q
    if routes and not (route_ok(tuple(pr), tuple(p)) and all(route_ok(tuple(p), tuple(z)) for z in nx)): return 9e9
    return max([d(pr, p)] + [d(p, z) for z in nx])


for rnd in range(3):
    for g, nm_, k, b in over:
        for c in CI[nm_]:
            if b not in c["bits"]: continue
            i = c["bits"].index(b)
            for kk in ([c["depth"] - 1] if k == "end" else [k, k - 1]):
                if kk < 0 or KEY(c, kk, b) not in O or legs(c, i, O[KEY(c, kk, b)], kk) <= LIM: continue
                p = O[KEY(c, kk, b)]; L = [f for f in cells(p[0], p[1], RN) if legs(c, i, f[2], kk, True) <= LIM - .5]
                if L: f = min(L, key=lambda f: d(f[2], p)); occ.add(f[:2]); O[KEY(c, kk, b)] = list(f[2]); fixed += 1
over = []; leg = []; load = collections.Counter(); far = []; near = []
for c in CH:
    if any(z[0] == c["inst"] for z in nofree): continue
    for i, b in enumerate(c["bits"]):
        pr = tuple(c["src"][i])
        for k in range(c["depth"]):
            p = O[KEY(c, k, b)]; g = d(pr, p); leg.append(g); a_ = ntap(p); load[a_[1]] += 1; far.append(a_[0]); pr = p
            if g > LIM: over.append((round(g), c["inst"][-34:], k, b))
        q = c["dst"][i]; q = [tuple(z) for z in q] if q and isinstance(q[0], list) else [tuple(q)] if q else []
        for z in q:
            g = d(pr, z); leg.append(g)
            if g > LIM: over.append((round(g), c["inst"][-34:], "end", b))
        h = c.get("hops_um") or []
        if q and h: near.append((round(min(d(pr, z) for z in q)), round(h[-1]), c["inst"][-34:], b))
        if h: near.append((round(d(tuple(c["src"][i]), O[KEY(c, 0, b)])), round(h[0]), c["inst"][-34:], "first %d" % b))
# B: every route between consecutive bank centres (source, stages, sink) after the single-seat repair
blocked = []
for c in CH:
    if c["inst"] not in cent or any(z[0] == c["inst"] for z in nofree): continue
    pts = cent[c["inst"]]
    for k in range(1, len(pts) - 1):
        if not route_ok(pts[k - 1], pts[k]): blocked.append((c["inst"][-34:], "into st%d" % (k - 1)))
    if len(pts) > 2 and not route_ok(pts[-2], pts[-1]): blocked.append((c["inst"][-34:], "to sink"))
# names: alias depth-1 keys to the netlist's `.q[b]`, drop keys whose register is absent
REGS = None
if "--regs" in A:
    REGS = set()
    for l in open(opt("--regs")):
        l = l.rstrip("\n")
        if not l: continue
        nm = l.split("\t")[-1] if l.startswith("I\t") else l.strip()
        REGS.add(re.sub(r"\$_[A-Za-z0-9_]+$", "", nm.replace("\\", "")))
ALIAS = re.compile(r"^(.*)\.genblk1\.g_one\.line\[(\d+)\]$")


def names(key):
    m = ALIAS.match(key)
    return ["%s.q[%s]" % m.groups(), key] if m else [key]


OUT = {}; dropped = []; aliased = 0
for key, p in O.items():
    al = names(key)
    nm = al[0] if REGS is None else next((a for a in al if a in REGS), None)
    if nm is None: dropped.append(key); continue
    if nm in OUT: dbl += 1
    aliased += nm != key; OUT[nm] = p
bn = [z for z in near if z[0] < 100 and z[1] >= 100]
print("single seats moved", fixed, "| first or last hops under 100 um although the box centre gives >= 100:", len(bn), "of", len(near), collections.Counter(z[2] for z in bn).most_common(6), "smallest", min(bn, default=None))
mm = [tuple(p) for p in O.values()]; print("seats used twice", len(mm) - len(set(mm)), "| seats in a blocked area", sum(bool(bad(*p)) for p in mm))
print("registers per nearest tap over 900:", sum(v > 900 for v in load.values()), "over 1000:", sum(v > 1000 for v in load.values()), "highest", load.most_common(3))
json.dump({"relay_sites": OUT}, open(A[3], "w"), separators=(",", ":")); q = sorted(leg)
with open(A[3] + ".dropped.tsv", "w") as f:
    for k in dropped: f.write(k + "\n")
gd = collections.Counter(re.sub(r"\[\d+\]", "[#]", k) for k in dropped)
print("NAMES written %d | aliased to .q[b] %d | dropped (no register in --regs) %d %s | checked against the netlist: %s" % (len(OUT), aliased, len(dropped), gd.most_common(6), "yes" if REGS is not None else "NO (pass --regs)"))
fill = collections.Counter((int(p[0] // 50), int(p[1] // 50)) for p in O.values()); ff = max(fill.values(), default=0) * .2916 / 2500
print("KVSEAT slices %d seats %d | hops %d longest %.0f median %.0f over 405: %d %s | no free seat %d | double keys %d | bank moved: max %.0f um, over 60 um %d | area use of the fullest 50x50 um window %.0f %% | taps used %d, most registers %d, over 1000: %d, farthest %.0f um" % (len(CH), len(O), len(leg), q[-1] if q else 0, q[len(q) // 2] if q else 0, len(over), sorted(over, key=lambda v: -v[0])[:5], len(nofree), dbl, max(mv, default=0), sum(m > 60 for m in mv), 100 * ff, len(load), max(load.values(), default=0), sum(v > 1000 for v in load.values()), max(far, default=0)))
print("bank-to-bank routes over a block or a channel under 60 um: %d %s" % (len(blocked), blocked[:8]))
bx = collections.Counter()
for c in CH:
    for k, t in enumerate(c["places"]):
        for nm, L in (("block", no), ("channel under 60", nar), ("tap pad", res)):
            if any(z[0] < t[0] < z[2] and z[1] < t[1] < z[3] for z in L): bx[nm] += 1
print("box centres given inside:", dict(bx), "of", sum(len(c["places"]) for c in CH))
print("moved over 30 um:", [(round(v), c) for v, c in sorted(mvn, reverse=True)[:12]])
print("bits without an end pin in the list", len(noend), noend[:3], "| connections over 405:", len({(o[1], o[2]) for o in over}))
# a wrong --regs list (other block, other netlist, empty file) drops (almost) every key: that is a failure, not a PASS
MAXDROP = float(opt("--max-dropped", 0.01))
badregs = REGS is not None and (not OUT or len(dropped) > MAXDROP * max(len(O), 1))
if badregs:
    print("REGS FAIL: --regs %s matched %d of %d keys, dropped %d (over %.1f %% allowed by --max-dropped %g): wrong or stale register list?" % (
        opt("--regs"), len(OUT), len(O), len(dropped), 100 * MAXDROP, MAXDROP))
fail = bool(over or nofree or dbl or blocked or badregs)
print("KVSEAT", "FAIL" if fail else "PASS"); sys.exit(int(fail))
