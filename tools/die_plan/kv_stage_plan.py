#!/usr/bin/env python3
"""kv_stage_plan.py ROW CHAINS OUT_CHAINS.json OUT_GROUPS.tsv [--hop 370] [--grid 5] [--margin 8] [--jobs 16] [--cpq 3] [--vlat 4]

REVIEW-KVLEAF-GUNIT 28 Dec (COORD: add the stages the blocked chains need and move banks_full places; rule B unchanged).
For every chain of CHAINS (banks_full schema) the bank route source -> places.. -> sink is checked with the SAME rule as
kv_leaf_seats.py (B: one of the two L shapes clears every hard-core halo and every channel under 60 um).
A chain with a blocked route gets new places: the shortest Manhattan grid path from its source centre to its sink centre
that keeps `margin` um off every B box, cut greedily into hops (each the farthest path point whose L route is clear and
whose hop stays under `hop` um; first / last hop measured to the farthest source / sink bit).
The depth of a chain is set by an RTL parameter shared with other chains (equal-depth groups of ot_s81sl_kv_bank):
every chain of a group gets the group's largest depth; extra stages of a chain that needs fewer are made by splitting its
longest hop at the middle of its clear L route (both halves stay on the clear L, so B still holds).
Writes OUT_CHAINS (same schema, plus depth_was / places_was / plan) and a table of groups: parameter, old, new, added cycles.
"""
import collections, json, math, re, sys
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.ndimage import distance_transform_cdt

A = sys.argv
if len(A) < 5: sys.exit(__doc__)
opt = lambda k, d=None: A[A.index(k) + 1] if k in A else d
RM = float(opt("--route-margin", 15)); HOP = float(opt("--hop", 370)); EHOP = float(opt("--end-hop", 395)); GS = float(opt("--grid", 5)); MG = float(opt("--margin", 20))
D = json.load(open(A[1])); CH = json.load(open(A[2]))
W, H = D["outline_um"]; CW = 1.08; HALO = 1.08 + .02; S = 25.
B = [(c["origin_um"][0], c["origin_um"][1], c["origin_um"][0] + c["outline_um"][0], c["origin_um"][1] + c["outline_um"][1]) for c in D["hard_cores"]]
no = [(b[0] - HALO - CW, b[1] - HALO - .27, b[2] + HALO, b[3] + HALO) for b in B]
nar = []
E = [(-9, 0, 0, H), (W, 0, W + 9, H), (0, -9, W, 0), (0, H, W, H + 9)]
for a in B:            # identical to kv_leaf_seats.py
    for b in B + E:
        if b is a: continue
        lo, hi = max(a[1], b[1]), min(a[3], b[3])
        if hi - lo > 0 and 0 < b[0] - a[2] < 60: nar.append((a[2] - CW, lo, b[0], hi))
        if b in E and hi - lo > 0 and 0 < a[0] - b[2] < 60: nar.append((b[2] - CW, lo, a[0], hi))
        lo, hi = max(a[0], b[0]), min(a[2], b[2])
        if hi - lo > 0 and 0 < b[1] - a[3] < 60: nar.append((lo - CW, a[3] - .27, hi, b[1]))
        if b in E and hi - lo > 0 and 0 < a[1] - b[3] < 60: nar.append((lo - CW, b[3] - .27, hi, a[1]))
GR = collections.defaultdict(list); GRI = collections.defaultdict(list)   # GRI: grown by RM, for planning only
for q in no + nar:
    g = (q[0] - RM, q[1] - RM, q[2] + RM, q[3] + RM, q)
    for i in range(int(g[0] // S), int(g[2] // S) + 1):
        for j in range(int(g[1] // S), int(g[3] // S) + 1): GRI[i, j].append(g)
for q in no + nar:
    for i in range(int(q[0] // S), int(q[2] // S) + 1):
        for j in range(int(q[1] // S), int(q[3] // S) + 1): GR[i, j].append(q)


def seg_ok(a, b, skip=(), grid=None):
    grid = GR if grid is None else grid
    x0, x1 = sorted((a[0], b[0])); y0, y1 = sorted((a[1], b[1]))
    for i in range(int(x0 // S), int(x1 // S) + 1):
        for j in range(int(y0 // S), int(y1 // S) + 1):
            for q in grid.get((i, j), ()):
                if q in skip or (len(q) > 4 and q[4] in skip): continue
                if q[0] < x1 and x0 < q[2] and q[1] < y1 and y0 < q[3]: return False
                if x0 == x1 and q[0] < x0 < q[2] and q[1] < y1 and y0 < q[3]: return False
                if y0 == y1 and q[1] < y0 < q[3] and q[0] < x1 and x0 < q[2]: return False
    return True


RC = {}
# in-core exemption guard: only a route END (a source / sink bit pin or the centre of a chain's source / sink bits) may
# sit inside a block halo and leave it; a stage place inside a box gets no exemption, so a route through it is blocked.
_pk = lambda p: (round(p[0], 1), round(p[1], 1))
PINS = set()
for _c in CH:
    _s = [tuple(p) for p in _c["src"]]; _d = [tuple(p) for q in _c["dst"] for p in (q if q and isinstance(q[0], list) else [q] if q else [])] or _s
    PINS.update(map(_pk, _s + _d)); PINS.update((_pk((sum(p[0] for p in L) / len(L), sum(p[1] for p in L) / len(L))) for L in (_s, _d) if L))
pin = lambda p: _pk(p) in PINS


def lroute(a, b):
    """None if blocked, else the corner of a clear L (a -> corner -> b)."""
    k = (round(a[0], 1), round(a[1], 1), round(b[0], 1), round(b[1], 1))
    if k not in RC:
        sk = {q for p in (a, b) if pin(p) for q in GR.get((int(p[0] // S), int(p[1] // S)), ()) if q[0] < p[0] < q[2] and q[1] < p[1] < q[3]}
        c1 = (b[0], a[1]); c2 = (a[0], b[1])
        RC[k] = c1 if seg_ok(a, c1, sk) and seg_ok(c1, b, sk) else c2 if seg_ok(a, c2, sk) and seg_ok(c2, b, sk) else None
    return RC[k]


route_ok = lambda a, b: lroute(a, b) is not None
RCI = {}; EXACT = [False]


def route_plan(a, b):
    """route_ok with every box grown by RM: a plan that passes keeps RM um to spare when the seat tool moves a centre."""
    k = (round(a[0], 1), round(a[1], 1), round(b[0], 1), round(b[1], 1))
    if k not in RCI:
        sk = {q for p in (a, b) if pin(p) for q in GR.get((int(p[0] // S), int(p[1] // S)), ()) if q[0] - RM < p[0] < q[2] + RM and q[1] - RM < p[1] < q[3] + RM}
        sk |= {g[4] for p in (a, b) if pin(p) for g in GRI.get((int(p[0] // S), int(p[1] // S)), ()) if g[0] < p[0] < g[2] and g[1] < p[1] < g[3]}
        c1 = (b[0], a[1]); c2 = (a[0], b[1])
        RCI[k] = (seg_ok(a, c1, sk, GRI) and seg_ok(c1, b, sk, GRI)) or (seg_ok(a, c2, sk, GRI) and seg_ok(c2, b, sk, GRI))
    return (EXACT[0] or RCI[k]) and route_ok(a, b)
RES = [(t["xy"][0] - 6 - CW, t["xy"][1] - 3, t["xy"][0] + 6, t["xy"][1] + 3) for t in D.get("taps") or []] + \
      [(r[0] - CW, r[1] - .27, r[2], r[3]) for r in D.get("reserved_um") or []]
GP = collections.defaultdict(list)   # places: no stage centre inside a block halo, a narrow channel or a tap pad (+ PM um)
PM = 6.
for q in no + nar + RES:
    for i in range(int((q[0] - PM) // S), int((q[2] + PM) // S) + 1):
        for j in range(int((q[1] - PM) // S), int((q[3] + PM) // S) + 1): GP[i, j].append(q)
inblk = lambda p: any(q[0] < p[0] < q[2] and q[1] < p[1] < q[3] for q in GR.get((int(p[0] // S), int(p[1] // S)), ()))   # inside a B box
badp = lambda p: any(q[0] - PM < p[0] < q[2] + PM and q[1] - PM < p[1] < q[3] + PM for q in GP.get((int(p[0] // S), int(p[1] // S)), ()))
d = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])
mid = lambda L: (sum(p[0] for p in L) / len(L), sum(p[1] for p in L) / len(L))
# grid: a cell is blocked when its centre is within MG of a B box
NX, NY = int(math.ceil(W / GS)), int(math.ceil(H / GS))
blk = np.zeros((NX, NY), bool)
for q in no + nar:
    i0 = max(0, int(math.floor((q[0] - MG) / GS))); i1 = min(NX - 1, int(math.ceil((q[2] + MG) / GS)))
    j0 = max(0, int(math.floor((q[1] - MG) / GS))); j1 = min(NY - 1, int(math.ceil((q[3] + MG) / GS)))
    blk[i0:i1 + 1, j0:j1 + 1] = True
blk[:2, :] = blk[-2:, :] = True; blk[:, :2] = blk[:, -2:] = True
_, ind = distance_transform_cdt(blk, metric="taxicab", return_indices=True)   # nearest free cell of every cell
idx = lambda i, j: i * NY + j
free = ~blk; rows = []; cols = []
for di, dj in ((1, 0), (0, 1)):
    a = free[:NX - di, :NY - dj] & free[di:, dj:]
    ii, jj = np.nonzero(a); rows.append(idx(ii, jj)); cols.append(idx(ii + di, jj + dj))
r = np.concatenate(rows); c = np.concatenate(cols)
G = csr_matrix((np.full(len(r) * 2, GS), (np.concatenate([r, c]), np.concatenate([c, r]))), shape=(NX * NY, NX * NY))


def cell(p):
    i = min(NX - 1, max(0, int(p[0] / GS))); j = min(NY - 1, max(0, int(p[1] / GS)))
    return int(ind[0][i, j]), int(ind[1][i, j])


def gpath(s, t):
    a = cell(s); b = cell(t)
    dist, pred = dijkstra(G, indices=idx(*a), return_predecessors=True, limit=3.0 * d(s, t) + 2000)
    n = idx(*b)
    if not np.isfinite(dist[n]): return None
    out = []
    while n >= 0:
        out.append(((n // NY) * GS + GS / 2, (n % NY) * GS + GS / 2)); n = pred[n]
    out.reverse()
    # keep only the corners
    cor = [out[0]]
    for k in range(1, len(out) - 1):
        if not ((out[k - 1][0] == out[k][0] == out[k + 1][0]) or (out[k - 1][1] == out[k][1] == out[k + 1][1])): cor.append(out[k])
    cor.append(out[-1])
    return [s] + cor + [t]


OCC = collections.Counter(); OB = 20.; CAP = float(opt("--bin-bits", 300))   # seats booked per 20x20 um bin
ob = lambda p: (int(p[0] // OB), int(p[1] // OB))
# tap load: stage bits booked on the nearest clock tap (kind != early); a place that would push its tap over --tap-max is
# avoided like a full bin.  Not met = named risk TAPLOAD in the output (exit 1 only with --tap-strict).
TMAX = float(opt("--tap-max", 1000)); TLOAD = collections.Counter(); NT = {}
_tp = [(t["name"], tuple(t["xy"])) for t in D.get("taps") or [] if t.get("kind") != "early"]
if _tp:
    from scipy.spatial import cKDTree
    _tk = cKDTree([xy for _, xy in _tp], leafsize=16)


def ntap(p):
    """name of the nearest non-early tap (L1), None without taps."""
    if not _tp: return None
    k = (round(p[0]), round(p[1]))
    if k not in NT: NT[k] = _tp[int(_tk.query(k, p=1)[1])][0]
    return NT[k]


room = lambda p, n: OCC[ob(p)] + n <= CAP and (ntap(p) is None or TLOAD[ntap(p)] + n <= TMAX)


def book(p, n):
    OCC[ob(p)] += n
    if ntap(p) is not None: TLOAD[ntap(p)] += n


def densify(P, step=10.):
    o = [P[0]]
    for a, b in zip(P, P[1:]):
        n = max(1, int(d(a, b) // step))
        for k in range(1, n + 1): o.append((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n))
    return o


def greedy(P, srcb, dstb, n=1):
    """stage centres along P; prefers cut points whose 20 um bin has seat room, else cuts without the room check."""
    return greedy_(P, srcb, dstb, n) or greedy_(P, srcb, dstb, 0)


def greedy_(P, srcb, dstb, n):
    """stage centres along path P (first point = source centre, last = sink centre)."""
    P = densify(P); cur = None; k0 = 0; st = []
    hop = lambda a, p: max(d(q, p) for q in srcb) - EHOP + HOP if a is None else d(a, p)
    while True:
        a = P[0] if cur is None else cur
        if (max(d(cur, q) for q in dstb) if cur is not None else max(d(x, y) for x in srcb for y in dstb)) <= EHOP and route_plan(a, P[-1]):
            return st
        best = None
        for j in range(len(P) - 2, k0, -1):
            if hop(cur, P[j]) <= HOP and not badp(P[j]) and (n == 0 or room(P[j], n)) and route_plan(a, P[j]): best = j; break
        if best is None: return None
        cur = P[best]; k0 = best; st.append(cur)
        if len(st) > 30: return None


SPIRAL = sorted(((u, v) for u in range(-50, 51) for v in range(-50, 51)), key=lambda t: abs(t[0]) + abs(t[1]))
far = lambda p, L: max(d(p, q) for q in L)


def legs(pts, srcb, dstb):
    """[(length, limit, k)] of the hops of pts (src centre, stages.., sink centre) as the seat tool measures them: the first
    hop to the FARTHEST source bit and the last hop to the FARTHEST sink bit (limit --end-hop), the others centre to centre."""
    n = len(pts); out = []
    for k in range(n - 1):
        if n == 2: out.append((max(far(x, dstb) for x in srcb), EHOP, k))
        elif k == 0: out.append((far(pts[1], srcb), EHOP, k))
        elif k == n - 2: out.append((far(pts[k], dstb), EHOP, k))
        else: out.append((d(pts[k], pts[k + 1]), HOP, k))
    return out


hop_over = lambda pts, srcb, dstb, slack=0.: [(round(g), k) for g, L, k in legs(pts, srcb, dstb) if g > L + slack + 1e-6]


def split(pts, n_add, srcb, dstb):
    """add n_add stages to the centre list pts (src centre, stages.., sink centre) by splitting the longest clear hop.
    The two new hops keep their limits measured as the seat tool does (an end hop to the farthest end bit, --end-hop)."""
    pts = list(pts)
    for _ in range(n_add):
        n = len(pts); best = None
        for k in range(n - 1):   # every hop: its clean cut nearest the middle; the cut whose longer new hop has the most room wins
            a, b = pts[k], pts[k + 1]; cor = lroute(a, b)
            if cor is None: continue
            la = (lambda q: far(q, srcb) / EHOP) if k == 0 else (lambda q: d(a, q) / HOP)
            lb = (lambda q: far(q, dstb) / EHOP) if k + 1 == n - 1 else (lambda q: d(q, b) / HOP)
            P = densify([a, cor, b], 1.0); h = len(P) // 2
            for o in sorted(range(-h + 1, h), key=abs):
                q = P[h + o]
                if not 0 < h + o < len(P) - 1 or badp(q): continue
                s_ = max(la(q), lb(q))
                if s_ <= 1 + 1e-9 and route_plan(a, q) and route_plan(q, b):
                    if best is None or s_ < best[0]: best = (s_, k, q)
                    break
        if best is not None:
            pts.insert(best[1] + 1, best[2])
        else:   # no clean point on any hop: double the interior centre with the longest hop next to it (a 0 um hop)
            if len(pts) < 3:   # no stage yet: the nearest clean place around the middle that keeps both routes clear
                a, b = pts; mm = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                q = next((p for p in ((mm[0] + u * 4., mm[1] + v * 4.) for u, v in SPIRAL) if 8 < p[0] < W - 8 and 8 < p[1] < H - 8
                          and not badp(p) and far(p, srcb) <= EHOP and far(p, dstb) <= EHOP and route_plan(a, p) and route_plan(p, b)), None)
                if q is None: return None
                pts.insert(1, q); continue
            lg = legs(pts, srcb, dstb)
            k = max(range(1, len(pts) - 1), key=lambda k: max(lg[k - 1][0] - lg[k - 1][1], lg[k][0] - lg[k][1]))
            pts.insert(k, pts[k])
    return pts


def fix_end(pts, srcb, dstb):
    """last hop over --end-hop (farthest sink pin; 29 Dec g_kvq[*].u_rd: sinks of one bit up to 630 um apart, a last stage
    cut toward the sink centre reached the far pins at 440-610 um): move the last stage to the clean point nearest it,
    within 200 um of the sinks' L1 minimax centre, that reaches every sink pin within --end-hop with a clear route to the
    sink centre and keeps the hop from the stage before; else add that point as one more stage.  None when no point works."""
    if len(pts) < 3 or far(pts[-2], dstb) <= EHOP + 1e-9: return pts
    us = [p[0] + p[1] for p in dstb]; vs = [p[0] - p[1] for p in dstb]; u, v = (min(us) + max(us)) / 2, (min(vs) + max(vs)) / 2
    tm = ((u + v) / 2, (u - v) / 2); t = pts[-1]
    C = [p for p in ((tm[0] + a * 4., tm[1] + b * 4.) for a, b in SPIRAL) if 8 < p[0] < W - 8 and 8 < p[1] < H - 8
         and not badp(p) and far(p, dstb) <= EHOP and route_plan(p, t)]
    C0 = [p for p in ((tm[0] + a * 4., tm[1] + b * 4.) for a, b in SPIRAL) if 8 < p[0] < W - 8 and 8 < p[1] < H - 8 and far(p, dstb) <= EHOP]
    if not C: ENDWHY.append(("no clean point reaching every sink", round(tm[0]), round(tm[1]), len(C0), sum(not badp(p) for p in C0))); return None
    pv = pts[-3]; inp = (lambda q: far(q, srcb) <= EHOP) if len(pts) == 3 else (lambda q: d(pv, q) <= HOP)
    R = [q for q in C if inp(q) and route_plan(pv, q)]
    if R: return pts[:-2] + [min(R, key=lambda q: d(q, pts[-2])), t]
    I = [q for q in C if d(pts[-2], q) <= HOP and route_plan(pts[-2], q)]
    if I: return pts[:-1] + [min(I, key=lambda q: d(q, pts[-2])), t]
    # no clear L to any such point: a cut on the grid detour, from the stage before the last (last stage replaced: one more
    # stage) or from the last stage (two more)
    for a, keep in ((pv, -2), (pts[-2], -1)):
        ina = inp if keep == -2 else (lambda m: d(a, m) <= HOP)
        for q in sorted(C, key=lambda q: d(q, a))[:40]:
            P = gpath(a, q)
            if not P: continue
            for m in densify(P, 2.0)[1:-1]:
                if ina(m) and d(m, q) <= HOP and not badp(m) and route_plan(a, m) and route_plan(m, q): return pts[:keep] + [m, q, t]
    ENDWHY.append(("no hop from the stage before", len(C), round(min(d(q, pts[-2]) for q in C)), [round(x) for x in pts[-2]]))
    return None


ENDWHY = []


PFX = "u_bound.u_g_kv_u_kv."


def group(inst):
    s = inst[len(PFX):] if inst.startswith(PFX) else inst
    m = re.match(r"u_bank\.g_kve\[(\d+)\]\.(u_id|u_iv|u_ic)$", s)
    if m: return ("KST", int(m.group(1)) // 4)
    if re.match(r"u_bank\.g_kve\[\d+\]\.(g_pik\.g_r\.)?(u_pv|u_pd)$", s): return ("XP", "")
    if re.match(r"u_bank\.g_kve\[\d+\]\.(u_rv|u_rd)$", s): return ("XR", "")
    if re.match(r"u_bank\.g_kve\[\d+\]\.g_r?pc\.u_cs$", s): return ("XCS", "")
    m = re.match(r"u_bank\.g_kvq\[(\d+)\]\.(u_od|u_ov|u_oc|g_cn\.u_xv|g_cn\.g_ikr\.u_xi)$", s)
    if m: return ("XST", int(m.group(1)))
    if re.match(r"u_bank\.(g_kvq\[\d+\]\.(u_sm|u_so)|u_sf)$", s): return ("STD", "")
    if re.match(r"u_bank\.g_kvq\[\d+\]\.g_gl\.(u_ge|u_gv)$", s): return ("XG", "")
    if re.match(r"u_bank\.g_kvr\.(u_gd|u_gv|g_kvh\[\d+\]\.g_gr\.u_gv)$", s): return ("XGO", "")
    if re.match(r"u_bank\.g_kvr\.(u_hxd|u_hxv)$", s): return ("XH", "")
    if re.match(r"u_bank\.g_kvq\[\d+\]\.(u_rd|u_rv)$", s): return ("YBASE", "")
    if re.match(r"u_bank\.g_kvq\[\d+\]\.(u_rid|u_riv)$", s): return ("XYI", "")
    if re.match(r"u_bank\.g_ct\[\d+\]\.g_r\.u_[dv]$", s): return ("CTD", "")
    if re.match(r"u_bank\.g_iks\.g_r\.u_[dv]$", s): return ("XD2.XIK", "")     # 1 + XIK
    if s == "u_bank.g_kvr.u_rf": return ("XD2.XRF", "")                       # ERL + XRF
    # ot_s81sl_kv_leaf KV_SEAM nibbles
    if s in ("u_sid", "u_siv"): return ("SEAM.SIN", "")
    if s in ("u_sod", "u_sov"): return ("SEAM.SOUT", "")
    if s in ("g_dnx.u_d", "g_dnx.u_f"): return ("SEAM.DNX", "")
    if s in ("g_dnx.u_v", "g_dnx.u_w"): return ("SEAM.DNX-CTD", "")
    if re.match(r"g_rdx\.g_q\[\d+\]\.u_qd$", s): return ("SEAM.RDX-1", "")
    if s in ("g_cp.u_pid", "g_cp.u_piv"): return ("SEAM.PIN", "")
    if s in ("g_cp.u_pod", "g_cp.u_pov"): return ("SEAM.POUT", "")
    return ("FIXED:" + re.sub(r"\[\d+\]", "[#]", s), "")


def ends(c):
    srcb = [tuple(p) for p in c["src"]]
    dstb = [tuple(p) for q in c["dst"] for p in (q if q and isinstance(q[0], list) else [q] if q else [])] or srcb
    return srcb, dstb


plan = {}; need = {}; least = {}; why = collections.Counter(); fail = []
# a chain is only kept as given when its hops (farthest end bits) are within --kept-hop (default --end-hop): kept places were
# never cut by this planner, and a kept 395 um first hop became a 406 um register leg in the seat tool (29 Dec, g_cp.u_pod)
KHOP = float(opt("--kept-hop", EHOP))
khop_ok = lambda pts, srcb, dstb: all(g <= KHOP + 1e-6 for g, _, _ in legs(pts, srcb, dstb))


def kept_first(n_):
    c = CH[n_]; srcb, dstb = ends(c); pts = [mid(srcb)] + [tuple(p) for p in c["places"]] + [mid(dstb)]
    ok = all(route_ok(pts[k], pts[k + 1]) and route_plan(pts[k], pts[k + 1]) for k in range(len(pts) - 1)) and not any(inblk(p) for p in pts[1:-1]) \
        and khop_ok(pts, srcb, dstb)
    return (0 if ok else 1, -len(c["bits"]) * c["depth"])


for n_ in sorted(range(len(CH)), key=kept_first):
    c = CH[n_]
    srcb, dstb = ends(c); s, t = mid(srcb), mid(dstb)
    pts = [s] + [tuple(p) for p in c["places"]] + [t]
    # a place inside a block would exempt that block from B (route ends may sit in their own box): such a chain is not clear
    exact_ok = all(route_ok(pts[k], pts[k + 1]) for k in range(len(pts) - 1)) and not any(inblk(p) for p in pts[1:-1]) and khop_ok(pts, srcb, dstb)
    if exact_ok and all(route_plan(pts[k], pts[k + 1]) for k in range(len(pts) - 1)):
        plan[n_] = ("kept", pts); need[n_] = c["depth"]; [book(p, len(c["bits"])) for p in pts[1:-1]]; continue
    P = gpath(s, t)
    nb_ = len(c["bits"])
    st = greedy(P, srcb, dstb, nb_) if P else None
    if P and st is None:   # no cut with the margin: the exact rule B
        EXACT[0] = True; st = greedy(P, srcb, dstb, nb_); EXACT[0] = False; why["exact cut"] += st is not None
    if exact_ok and (st is None or len(st) > c["depth"]):   # clear already; a margin is not worth a stage
        plan[n_] = ("kept", pts); need[n_] = c["depth"]; why["kept without margin"] += 1; continue
    if P and st is None:   # sink bits spread wider than one hop: a last stage at their L1 minimax centre reaches each bit
        us = [p[0] + p[1] for p in dstb]; vs = [p[0] - p[1] for p in dstb]; u, v = (min(us) + max(us)) / 2, (min(vs) + max(vs)) / 2
        tm = ((u + v) / 2, (u - v) / 2)
        if (max(us) - min(us)) / 2 <= EHOP and (max(vs) - min(vs)) / 2 <= EHOP:
            Pm = gpath(s, tm); stm = greedy(Pm, srcb, [tm], nb_) if Pm else None
            if badp(tm):   # the nearest clean point that still reaches every sink bit
                tm = next((p for p in ((tm[0] + u_ * 4., tm[1] + v_ * 4.) for u_, v_ in SPIRAL) if not badp(p)
                           and max(d(p, q) for q in dstb) <= EHOP), tm)
                Pm = gpath(s, tm); stm = greedy(Pm, srcb, [tm], nb_) if Pm else None
            if stm is not None and not badp(tm) and route_plan(stm[-1] if stm else s, tm) and route_plan(tm, t): st = stm + [tm]
        if st is None: st = greedy(P, srcb, [t], nb_)
        why["spread sink"] += st is not None
    if st is None:
        fail.append((c["inst"], "no clear path" if P is None else "no clear hop cut")); why["fail"] += 1; need[n_] = c["depth"]
        plan[n_] = ("fail", pts); continue
    pts2 = [s] + st + [t]
    fe = fix_end(pts2, srcb, dstb)
    if fe is not None and fe != pts2: pts2 = fe; st = pts2[1:-1]; why["end moved"] += 1
    if len(st) < c["depth"]:   # fewer stages on the new path than the RTL has: keep the depth, split the longest hops
        pts2 = split(pts2, c["depth"] - len(st), srcb, dstb) or pts2
    [book(p, nb_) for p in pts2[1:-1]]
    plan[n_] = ("rerouted", pts2); need[n_] = max(c["depth"], len(st)); why["rerouted"] += 1; least[n_] = len(st)
    if n_ % 100 == 0: print("..", n_, len(fail), flush=True)
grp = collections.defaultdict(list)
for n_, c in enumerate(CH): grp[group(c["inst"])].append((n_, c))
rows = []; OUT = []
# g_dnx.u_v / u_w are exactly DNX - CTD deep in the RTL, but the three groups are planned independently: raise DNX to
# (DNX-CTD need) + CTD and give DNX-CTD the difference, else words() reports DNX-CTD out of range.
_gn = {g: max(max(need[n_], CH[n_]["depth"]) for n_, _ in L) for g, L in grp.items()}
_c = _gn.get(("CTD", ""), 0); _d = max(_gn.get(("SEAM.DNX", ""), 0), _gn.get(("SEAM.DNX-CTD", ""), 0) + _c)
FLOOR = {("SEAM.DNX", ""): _d, ("SEAM.DNX-CTD", ""): _d - _c}
for g, L in sorted(grp.items(), key=lambda kv: str(kv[0])):
    old = sorted({c["depth"] for _, c in L}); new = max(max(need[n_] for n_, _ in L), FLOOR.get(g, 0)); fx = g[0].startswith("FIXED")
    nblk = sum(plan[n_][0] != "kept" for n_, _ in L); nf = sum(plan[n_][0] == "fail" for n_, _ in L)
    for n_, c in L:
        srcb, dstb = ends(c); kind, pts = plan[n_]
        nd = max(new, c["depth"])
        if fx and nd > c["depth"]: fail.append((c["inst"], "fixed depth %d, needs %d: RTL change" % (c["depth"], nd)))
        add = nd - (len(pts) - 2)
        if add > 0:
            p2 = split(pts, add, srcb, dstb)
            if p2 is None: fail.append((c["inst"], "split failed")); p2 = pts
            pts = p2
        z = dict(c); z["depth_was"] = c["depth"]; z["places_was"] = c["places"]; z["depth"] = nd
        z["places"] = [[round(p[0], 3), round(p[1], 3)] for p in pts[1:-1]]; z["plan"] = kind
        if len(z["places"]) != nd: fail.append((c["inst"], "%d places for depth %d" % (len(z["places"]), nd)))
        OUT.append(z)
    lst = max((least.get(n_, c["depth"]) for n_, c in L), default=0)
    rows.append((g[0], str(g[1]), ",".join(map(str, old)), new, (new - max(old)) if not fx or new <= max(old) else "%d NEEDS RTL" % (new - max(old)), len(L), nblk, nf, lst))
ERL = 3


def words(dep):
    """RTL words of ot_s81sl_kv_leaf / ot_s81sl_kv_bank that give the group depths dep {(param, group): depth}.
    XIN / XYQ / XYC / XO / XINS stay 0 (KST and XST give those depths); CTD != 0 and CNIK = 1 as in the t2 build."""
    g = lambda p, k="", dflt=None: dep.get((p, k), dflt)
    xik = g("XD2.XIK", "", 1) - 1; rsx = 1 + xik
    hi = [g("XST", kb, 0) for kb in range(12, 16)]; xhi = max(0, max(hi) - 15)
    kst = sum(g("KST", kb, 0) << (4 * kb) for kb in range(16))
    xst = sum((g("XST", kb, 0) - (xhi if kb >= 12 else 0)) << (4 * kb) for kb in range(16))
    nib = dict(XCS=g("XCS", "", ERL) - ERL, XP=g("XP", "", ERL) - ERL, XR=(g("XR", "") + rsx - ERL) if ("XR", "") in dep else 0, XYI=g("XYI", "", 0),
               XH=g("XH", "", 0), XG=g("XG", "", ERL) - ERL, XGO=g("XGO", "", ERL) - ERL)
    pos = dict(XIN=0, XCS=1, XP=2, XR=3, XYQ=4, XYC=5, XYI=6, XH=7, XG=8, XGO=9, XO=10, XINS=11)
    xd = sum(v << (4 * pos[k]) for k, v in nib.items())
    xd2 = (g("XD2.XRF", "", ERL) - ERL) | (xik << 4) | (xhi << 8)
    ctd = g("CTD", "", 0); dnx = g("SEAM.DNX", "", 0)
    sm = dict(SIN=g("SEAM.SIN", "", 0), SOUT=g("SEAM.SOUT", "", 0), DNX=dnx, RDX=g("SEAM.RDX-1", "", -1) + 1, PIN=g("SEAM.PIN", "", 0),
              POUT=g("SEAM.POUT", "", 0), CTD=ctd, STD=g("STD", "", 0))
    bad = [k for k, v in list(nib.items()) + list(sm.items()) if not 0 <= v <= 15] + [k for k, v in (("XRF", xd2 & 15), ("XIK", xik)) if not 0 <= v <= 15]
    bad += ["XST%d" % kb for kb in range(16) if not 0 <= g("XST", kb, 0) - (xhi if kb >= 12 else 0) <= 15] + ["KST%d" % kb for kb in range(16) if not 0 <= g("KST", kb, 0) <= 15]
    if g("SEAM.DNX-CTD", "", dnx - ctd) != dnx - ctd: bad.append("DNX-CTD")
    seam = sum(v << (4 * i) for i, v in enumerate(sm.values()))
    return dict(KV_SEAM="32'h%08X" % seam, KV_XD="48'h%012X" % xd, KV_KST="64'h%016X" % kst, KV_XST="64'h%016X" % xst,
                KV_XD2="12'h%03X" % xd2, KV_YBASE=g("YBASE", "", 0)), bad


def gdepth(chains, key):
    out = {}
    for c in chains:
        gk = group(c["inst"]); out[gk] = max(out.get(gk, 0), c[key])
    return out


# CP pool tag queue (ot_s81sl_cmp_pool TQB = KV_CPQ): 2^KV_CPQ open reads must cover the pool's read round trip
# PIN + POUT + VLAT + 1 (bench 29 Dec: KV_CPQ 3, VLAT 4: PIN + POUT = 3 passes, POUT 1 -> 2 gives CP fault=1 on L2 / L14).
# The census-safe pool (pool_safe_main.sv) supports KV_CPQ 3 only, so the default budget is 3; more needs --cpq 4.
CPQ = int(opt("--cpq", 3)); VLAT = int(opt("--vlat", 4)); CPB = (1 << CPQ) - VLAT - 1
_gd = gdepth(OUT, "depth"); _pp = _gd.get(("SEAM.PIN", ""), 0) + _gd.get(("SEAM.POUT", ""), 0)
_gi = gdepth(CH, "depth"); _pi = _gi.get(("SEAM.PIN", ""), 0) + _gi.get(("SEAM.POUT", ""), 0)
print("CP tag queue: PIN + POUT %d -> %d, budget %d (KV_CPQ %d, VLAT %d)" % (_pi, _pp, CPB, CPQ, VLAT))
if _pp > CPB: fail.append(("SEAM.PIN+POUT", "CP tag queue: PIN + POUT = %d > %d (KV_CPQ %d): a shorter pool route or KV_CPQ 4 (not in the census-safe pool)" % (_pp, CPB, CPQ)))
w0, b0 = words(gdepth(CH, "depth")); w1, b1 = words(gdepth(OUT, "depth")); w0["KV_CPQ"] = 3; w1["KV_CPQ"] = CPQ
print("WORDS of the input depths:", " ".join("%s=%s" % kv for kv in w0.items()), "| out of range:", b0)
print("WORDS of the plan:        ", " ".join("%s=%s" % kv for kv in w1.items()), "| out of range:", b1)
if b1: fail.append(("words", "out of range: %s" % b1))
json.dump(OUT, open(A[3], "w"), separators=(",", ":"))
with open(A[4], "w") as f:
    f.write("param\tgroup\tdepth_was\tdepth_new\tadded_cycles\tchains\tchains_blocked\tchains_no_path\tleast_stages_on_new_paths\n")
    for r_ in rows: f.write("\t".join(map(str, r_)) + "\n")
for r_ in rows:
    if r_[6] or (isinstance(r_[4], int) and r_[4] > 0): print("GROUP", *r_)
print("chains", len(CH), dict(why), "fails", len(fail), fail[:10])
bad = [o for o in OUT if any(inblk(tuple(p)) for p in o["places"]) or any(not route_ok(a, b) for a, b in zip([mid(ends(o)[0])] + [tuple(p) for p in o["places"]], [tuple(p) for p in o["places"]] + [mid(ends(o)[1])]))]
print("chains with a blocked centre route after the plan:", len(bad), [o["inst"][-40:] for o in bad[:6]])
# hops as the seat tool measures them (farthest end bit); over --end-hop on any hop, or over --hop on an interior hop of a
# re-planned chain, fails: the seat tool adds about half a ribbon at each end and its limit is 405 um
hov = []
for o in OUT:
    sb, db = ends(o); P_ = [mid(sb)] + [tuple(p) for p in o["places"]] + [mid(db)]
    lim = KHOP if o["plan"] == "kept" else None
    for g, L_, k in legs(P_, sb, db):
        if g > (lim if lim is not None else L_) + 1e-6: hov.append((round(g), o["plan"], k, o["inst"][-40:]))
hov.sort(reverse=True)
print("hops over the limit after the plan (farthest end bit; kept %d, re-planned %d / %d interior): %d, longest %s, %s" % (KHOP, EHOP, HOP, len(hov), hov[0][0] if hov else 0, hov[:6]))
if ENDWHY: print("last stages that could not be moved within --end-hop of every sink:", len(ENDWHY), ENDWHY[:6])
if hov: fail.append(("hops", "%d hops over the limit, longest %d um" % (len(hov), hov[0][0])))
mx = [max(o["depth"] for o in OUT if group(o["inst"])[0] == p) for p in ("KST", "XST") if any(group(o["inst"])[0] == p for o in OUT)]
print("largest KST / XST nibble:", mx, "(4-bit fields: <= 15)")
TL = collections.Counter()
for o in OUT:
    for p in o["places"]:
        u = ntap(p)
        if u is not None: TL[u] += len(o["bits"])
tov = sorted(((v, k) for k, v in TL.items() if v > TMAX), reverse=True)
print("tap load (stage bits per nearest non-early tap, limit %d): taps used %d, most %d, over the limit %d %s" % (TMAX, len(TL), max(TL.values(), default=0), len(tov), tov[:5]))
if tov: print("TAPLOAD RISK: %d taps over %d bits (largest %d at %s); the plan could not keep them under the limit" % (len(tov), TMAX, tov[0][0], tov[0][1]))
if tov and "--tap-strict" in A: fail.append(("taps", "%d taps over %d" % (len(tov), TMAX)))
print("KVPLAN", "FAIL" if fail or bad else "PASS"); sys.exit(int(bool(fail or bad)))
