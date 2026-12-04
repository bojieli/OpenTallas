#!/usr/bin/env python3
"""S81-LEAF-GEN (12-03): move S81 leaf hard cores BY CONSTRUCTION -- every record that rides a core is re-sited with it,
and `check` fails on a site left stale.

Measured causes (S81-LEAF-FP private place + GRT pairs, same kit, only the floorplan changed):
  court  t74 10000 -> 2412, t75 (place DB GRT) 6822 -> 672: lane cores in front of the vn lane-side face (58-67 um strip)
  strip  t60 45514 -> 13798: feedthrough registers in a 17 um strip between a die pin face and a core
  court  the generator `court`: no lane core in [vn.u_a lane-side face, face + COURT] x [vn.u_a y -/+ MARGIN]
         (COURT 210, MARGIN 60 reproduce the moved lane sets of both probes: t74 ln0 ln3, t75 ln1 ln0)
  move   the generator `move TYPE:INST:DX,DY` (any hard core: the strip / vn-gap forms)

Re-sited with a moved core: lane clock / landing records and core taps (s81_hi_corridor.move_lanes), the hi / ho station
registers of a moved lane (equal arc on the shortest free path, one clean site per lane stage), every other over-reach
station row (leaf_regrid.fix_hops), relay / station / clock START sites (leaf_regrid.seat), clock.soft_reg_banks (each
lane bank keeps its offset from its own station stage; other banks ride the core they stand by; then the nearest legal
translate on the site grid), ft_slots bit sites and registers under a new core box, explicit clock sink sites, and
(--reach-fix) the clock taps / reset reach through reach_fix.py fix classes 1,2,4,5.  A type that fails any step keeps its
base rows (REFUSED); 0 cycles are added by the lane re-site (a lane path needing a hop over 405 um refuses).

  survey PLAN [--types RE] --json OUT                        per type: intruding lanes, in-outline slots, growth needed
  court  PLAN PLAN_OUT REPORT --types T,.. [--root TREE]     row-script form ({in} {out} {report}); --anywhere = tier 2
  move   PLAN PLAN_OUT REPORT --move TYPE:INST:DX,DY ...     rigid moves of any hard cores
  check  PLAN --base BASE [--types RE] [--json OUT] [--root TREE] [--reach]   exit 1 on any stale / worse item
"""
import argparse, copy, json, math, os, re, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
if os.environ.get("OT_RESITE_TOOLS"):
    HERE = Path(os.environ["OT_RESITE_TOOLS"])
if not (HERE / "s81_hi_corridor.py").exists():      # run as a row script from outside the tree: the launch tree's tools
    HERE = Path.cwd() / "tools/die_plan"
sys.path[:0] = [str(HERE), str(HERE.parents[1])]
import s81_hi_corridor as H  # noqa: E402
import leaf_regrid as LR     # noqa: E402
import kit_istations as KI   # noqa: E402

COURT, MARGIN = 210.0, 60.0
G = LR.G
HOP = LR.HOP
SX, SY = 2.16, 2.16              # legalise lattice: 40 sites x 8 rows (keeps the 0.054 x 0.27 site grid and row parity)
HALO = 2.16
BANK_REACH = 80.0                # a bank moves at most this far from its target to find a legal spot
RIDE = 30.0                      # a non-lane bank this close to a moved core rides it
DRIFT = 40.0                     # a lane bank further than this (and 20 um further than in the base) from its station is stale
BANK_RE = re.compile(r"g_ln_(\d+)_u_cst_(h[io])_gd_s_(\d+)_u$")
md = LR.md


LEAF_TYPE = re.compile(r"^ot_s81sl_(kv_)?leaf__")


def sel(P, rex):
    """leaf and kv_leaf types with hard cores; rex = a regex, or a comma list of names (t74, kv_leaf__t4, full name)"""
    if any(c in rex for c in "^$*["):
        ok = lambda n: re.search(rex, n)                                      # noqa: E731
    else:
        want = {x for t in rex.split(",") for x in (t, "ot_s81sl_" + t, "ot_s81sl_leaf__" + t)}
        ok = lambda n: n in want                                              # noqa: E731
    return [(n, t) for n, t in sorted(P["partition_types"].items()) if LEAF_TYPE.match(n) and ok(n) and t.get("hard_cores")]


def corebox(t):
    return {b[0]: b[1:] for b in H.boxes(t)}


def hit(r, b, halo=0.0):
    return r[0] < b[2] + halo and b[0] - halo < r[2] and r[1] < b[3] + halo and b[1] - halo < r[3]


def lanes_of(t):
    return {h["inst"]: h for h in t["hard_cores"] if H.LN.search(h["inst"])}


def vn_a(t):
    B = corebox(t)
    return next((v for k, v in B.items() if k.endswith("u_vn.u_a")), None)


def court_rect(t, court=COURT, margin=MARGIN):
    a = vn_a(t)
    L = lanes_of(t)
    if a is None or not L:
        return None
    cx = sum(h["origin_um"][0] + h["outline_um"][0] / 2 for h in L.values()) / len(L)
    if cx > (a[0] + a[2]) / 2:
        return (a[2], a[1] - margin, a[2] + court, a[3] + margin)
    return (a[0] - court, a[1] - margin, a[0], a[3] + margin)


def lbox_of(h):
    w, hh = h["outline_um"]
    if h.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
        w, hh = hh, w
    return (h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + w, h["origin_um"][1] + hh)


def intruders(t, rect):
    return sorted((n for n, h in lanes_of(t).items() if hit(lbox_of(h), rect, -0.01)),
                  key=lambda n: lbox_of(lanes_of(t)[n])[1])


def court_slots(t, rect, moving, extra_w=0.0, anywhere=False, banned=None):
    """greedy nearest legal origin for each moving lane; -> ({inst: (x, y)}, [lanes without a slot]).  Tier 1 (the
    probed form): lane side of the vn face only.  anywhere=True (tier 2, a lane with no tier-1 slot): any legal origin
    outside the court.  extra_w: outline growth on the lane side (die re-floor sizing).  banned {inst: [(x, y)]}: origins
    within 100 um of one are skipped (a slot the re-site refused)."""
    W, Ht = t["outline_um"]
    a = vn_a(t)
    east = rect[0] >= a[2] - 0.01
    face = rect[0] if east else rect[2]
    xmin = LR.EDGE if east else LR.EDGE - extra_w
    if east:
        W += extra_w
    L = lanes_of(t)
    fixed = [lbox_of(h) for n, h in L.items() if n not in moving]
    other = [b[1:] for b in H.boxes(t) if not H.LN.search(b[0])]
    bands = H.band_rects(t)
    ft = LR.ft_points(t)
    taken, out, left = list(fixed), {}, []
    for n in moving:
        h = L[n]
        b0 = lbox_of(h)
        w, hh = b0[2] - b0[0], b0[3] - b0[1]
        best = None
        ban = (banned or {}).get(n, [])
        for i in range(int(math.ceil(xmin / G - 1e-6)), int((W - w - LR.EDGE) / G) + 1):
            x = round(i * G, 3)
            if x + w > W - LR.EDGE + 1e-6:
                continue
            for j in range(1, int((Ht - hh - LR.EDGE) / G) + 1):
                y = round(j * G, 3)
                d = abs(x - b0[0]) + abs(y - b0[1])
                if best is not None and d >= best[0]:
                    continue
                r = (x, y, x + w, y + hh)
                if not anywhere and (x < face - 1e-6 if east else x + w > face + 1e-6):     # tier 1: lane side of the vn face
                    continue
                if any(abs(x - bx) + abs(y - by) < 100.0 for bx, by in ban):
                    continue
                if y + hh > Ht - LR.EDGE + 1e-6 or hit(r, rect) or any(hit(r, o, LR.OBS_GAP - 1e-6) for o in other) or any(hit(r, o, LR.BAND_GAP - 1e-6) for o in bands):
                    continue
                if any(not (x >= o[2] + LR.COL_GAP - 1e-6 or o[0] >= x + w + LR.COL_GAP - 1e-6 or y >= o[3] + LR.ROW_GAP - 1e-6 or o[1] >= y + hh + LR.ROW_GAP - 1e-6) for o in taken):
                    continue
                if any(r[0] - 2.16 < p[0] < r[2] + 2.16 and r[1] - 2.16 < p[1] < r[3] + 2.16 for p in ft):
                    continue
                best = (d, x, y)
        if best is None:
            left.append(n)
            continue
        out[n] = (best[1], best[2])
        taken.append((best[1], best[2], best[1] + w, best[2] + hh))
    return out, left


# ------------------------------------------------------------------------------------------------- station registers
def lane_groups(t):
    """(class, lane inst) -> hi / ho station rows with registers, classed by the kit's own rule (kit_istations.core_class)"""
    names = {int(re.search(r"g_ln\[(\d+)\]", n)[1]): n for n in lanes_of(t)}
    out = {}
    for e in t.get("internal_stations") or []:
        try:
            c, _, lane = KI.core_class(e)
        except Exception:
            continue
        if c in ("hi", "ho") and lane is not None and e.get("regs_um") and int(lane) in names:
            out.setdefault((c, names[int(lane)]), []).append(e)
    return out


def resite_lane_rows(t, moved):
    """hi / ho registers of every moved lane: equal arc on the free path between the lane group's mean end pins, one
    clean-footprint site per lane stage.  -> (report rows, refusal or None)"""
    RT = LR.Router(t)
    B = H.boxes(t)
    rep = []
    for (c, inst), es in sorted(lane_groups(t).items()):
        if inst not in moved:
            continue
        es = [e for e in es if e.get("regs_um")]
        if not es:
            continue
        a = [sum(e["from_um"][i] for e in es) / len(es) for i in (0, 1)]
        b = [sum(e["to_um"][i] for e in es) / len(es) for i in (0, 1)]
        vn, lp = (a, b) if c == "hi" else (b, a)
        pts = RT.path(vn, lp)
        if pts is None:
            return rep, f"no free path for {c} {inst}"
        if c == "ho":
            pts = pts[::-1]
        D = max(len(e["regs_um"]) for e in es)
        Lp = LR.plen(pts)
        sites = []
        for j in range(D):
            p = LR.at(pts, Lp * (j + 1) / (D + 1))
            n = H.lane_flops(es)
            q = None
            for r in range(0, 20):
                ring = [(p[0] + dx * G, p[1] + dy * G) for dx in range(-r, r + 1) for dy in {-(r - abs(dx)), r - abs(dx)}]
                for s in sorted(ring, key=lambda s: md(s, p)):
                    W, Ht = t["outline_um"]
                    if LR.EDGE <= s[0] <= W - LR.EDGE and LR.EDGE <= s[1] <= Ht - LR.EDGE and H.clear(s, B) >= 4.32 and H.seat_bank(s, n, B, t["outline_um"])["ok"]:
                        q = [round(s[0], 3), round(s[1], 3)]
                        break
                if q:
                    break
            if q is None:
                return rep, f"no clean bank site for {c} {inst} stage {j}"
            sites.append(q)
        worst = 0.0
        for e in es:
            e["regs_um"] = [list(sites[min(j, D - 1)]) for j in range(len(e["regs_um"]))]
            chain = [e["from_um"]] + e["regs_um"] + [e["to_um"]]
            worst = max(worst, max(md(p, q) for p, q in zip(chain, chain[1:])))
            e["note"] = (e.get("note") or "") + f" | S81-LEAF-GEN {c} re-sited for the moved lane"
        rep.append(dict(cls=c, lane=inst, rows=len(es), stages=D, path_um=round(Lp, 1), worst_hop_um=round(worst, 1)))
        if worst > HOP + 1e-6:
            return rep, f"hop {worst:.0f} um > {HOP:g} on {c} {inst} with {D} stages"
    return rep, None


# ------------------------------------------------------------------------------------------------- soft register banks
def bank_box(b, dx=0.0, dy=0.0):
    cw, ch = b["bit_site_cell_um"]
    xs = [p[0] for p in b["bit_sites_um"]]
    ys = [p[1] for p in b["bit_sites_um"]]
    return (min(xs) + dx, min(ys) + dy, max(xs) + cw + dx, max(ys) + ch + dy)


def centroid(b):
    s = b["bit_sites_um"]
    return (sum(p[0] for p in s) / len(s), sum(p[1] for p in s) / len(s))


def station_site(t, ln, c, stage, nstage=None):
    """mean register of bank stage `stage` of lane ln's class c station rows (ho banks count from the vn end)"""
    inst = next((n for n in lanes_of(t) if n.endswith("g_ln[%d].u_l" % ln)), None)
    es = [e for e in lane_groups(t).get((c, inst), []) if e.get("regs_um")]
    if not es:
        return None
    D = max(len(e["regs_um"]) for e in es)
    i = stage if c == "hi" else D - 1 - stage
    if not 0 <= i < D:
        return None
    p = [e["regs_um"][min(i, len(e["regs_um"]) - 1)] for e in es]
    return (sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p))


class Occ:
    """closed rectangles in 10 um buckets"""

    def __init__(self, rects=()):
        self.d = {}
        for r in rects:
            self.add(r)

    def keys(self, r):
        return ((i, j) for i in range(int(r[0] // 10), int(r[2] // 10) + 1) for j in range(int(r[1] // 10), int(r[3] // 10) + 1))

    def add(self, r):
        for k in self.keys(r):
            self.d.setdefault(k, []).append(r)

    def hit(self, r):
        return any(r[0] < o[2] - 1e-6 and o[0] < r[2] - 1e-6 and r[1] < o[3] - 1e-6 and o[1] < r[3] - 1e-6 for k in self.keys(r) for o in self.d.get(k, ()))


def cells(sites, cell, dx=0.0, dy=0.0):
    cw, ch = cell
    return [(x + dx, y + dy, x + dx + cw, y + dy + ch) for x, y in sites]


def legalise(t, sites, cell, target, hard, occ, reach=BANK_REACH):
    """nearest (L1) lattice translate (dx, dy) of a flop group, starting at `target`, with every cell inside the outline,
    clear of the `hard` rects and of the `occ` cells.  -> (dx, dy) or None"""
    W, Ht = t["outline_um"]
    tx, ty = round(target[0] / 0.054) * 0.054, round(target[1] / 0.27) * 0.27
    xs = [p[0] for p in sites]
    ys = [p[1] for p in sites]
    box = (min(xs), min(ys), max(xs) + cell[0], max(ys) + cell[1])
    n = int(reach / SX)
    for r in range(0, n + 1):
        for i in range(-r, r + 1):
            for j in {-(r - abs(i)), r - abs(i)}:
                dx, dy = round(tx + i * SX, 3), round(ty + j * SY, 3)
                b = (box[0] + dx, box[1] + dy, box[2] + dx, box[3] + dy)
                if b[0] < 0 or b[1] < 0 or b[2] > W or b[3] > Ht:
                    continue
                near = [h for h in hard if hit(b, h)]
                cs = cells(sites, cell, dx, dy)
                if near and any(hit(c, h) for c in cs for h in near):
                    continue
                if any(occ.hit(c) for c in cs):
                    continue
                return dx, dy
    return None


def shift_sites(sites, dx, dy):
    return [[round(x + dx, 4), round(y + dy, 4)] for x, y in sites]


def hard_rects(t, halo=HALO):
    return [(b[1] - halo, b[2] - halo, b[3] + halo, b[4] + halo) for b in H.boxes(t)] + [tuple(r) for r in H.band_rects(t)]


def ft_groups(t):
    """(slot dict, stage index, flat list of [x, y]) for every ft bit-site stage"""
    for f in t.get("ft_slots") or []:
        bs = f.get("bit_sites_um") or []
        for j, row in enumerate(bs):
            if row and isinstance(row[0], (list, tuple)):
                yield f, j, row


def resite_banks(t, base, moved):
    """moved: {inst: (old box, (dx, dy))}.  Re-sites clock.soft_reg_banks and ft bit-site stages of t (base = the type
    before the move).  -> (report, refusal or None)"""
    rep = dict(banks=0, ft=0, max_um=0.0)
    banks = (t.get("clock") or {}).get("soft_reg_banks") or []
    bbase = {b["id"]: b for b in (base.get("clock") or {}).get("soft_reg_banks") or []}
    hard = hard_rects(t)
    new_boxes = [corebox(t)[n] for n in moved]
    new_boxes = [(a - HALO, b - HALO, c + HALO, d + HALO) for a, b, c, d in new_boxes]
    todo = []
    for b in banks:
        m = BANK_RE.search(b["id"])
        target = None
        if m:
            ln, c, j = int(m[1]), m[2], int(m[3])
            inst = next((n for n in lanes_of(t) if n.endswith("g_ln[%d].u_l" % ln)), None)
            new, old = station_site(t, ln, c, j), station_site(base, ln, c, j)
            if new and old and md(new, old) > 0.5:
                bc = centroid(bbase.get(b["id"], b))
                off = (bc[0] - old[0], bc[1] - old[1])
                if abs(off[0]) + abs(off[1]) > DRIFT:      # already stale in the base: heal onto its station
                    off = (0.0, 0.0)
                cur = centroid(b)
                target = (new[0] + off[0] - cur[0], new[1] + off[1] - cur[1])
            elif inst in moved and not new:
                if station_site(t, ln, c, 0) is None:
                    return rep, f"lane bank {b['id']} has no station rows to follow"
                target = moved[inst][1]                   # a stage past the station depth stands at the lane end
        else:
            bb = bank_box(b)
            for n, (ob, d) in moved.items():
                if hit(bb, ob, RIDE):
                    target = d
                    break
        if target is None and any(hit(bank_box(b), h) for h in new_boxes) and any(hit(c, h) for h in new_boxes for c in cells(b["bit_sites_um"], b["bit_site_cell_um"])):
            target = (0.0, 0.0)
        if target is not None:
            todo.append((b, target))
    ftodo = []
    for f, j, row in ft_groups(t):
        cell = f.get("bit_site_cell_um") or [1.404, 0.27]
        cs = cells(row, cell)
        if any(hit(c, h) for c in cs for h in new_boxes):
            ftodo.append((f, j, row, cell))
    ids = {id(b) for b, _ in todo}
    fids = {(id(f), j) for f, j, _, _ in ftodo}
    occ = Occ()
    for b in banks:
        if id(b) not in ids:
            for c in cells(b["bit_sites_um"], b["bit_site_cell_um"]):
                occ.add(c)
    for f, j, row in ft_groups(t):
        if (id(f), j) not in fids:
            for c in cells(row, f.get("bit_site_cell_um") or [1.404, 0.27]):
                occ.add(c)
    for f, j, row, cell in ftodo:            # ft stages first: their reach is the tighter rule
        d = legalise(t, row, cell, (0.0, 0.0), hard, occ, reach=160.0)
        if d is None:
            return rep, f"no legal spot for ft {f.get('name')} stage {j} within 160 um"
        new = shift_sites(row, *d)
        row[:] = new
        regs = f.get("regs_um")
        if regs and j < len(regs) and isinstance(regs[j], (list, tuple)):
            regs[j] = [round(regs[j][0] + d[0], 4), round(regs[j][1] + d[1], 4)] + list(regs[j][2:])
        for c in cells(row, cell):
            occ.add(c)
        rep["ft"] += 1
        rep["max_um"] = max(rep["max_um"], round(abs(d[0]) + abs(d[1]), 1))
    for b, target in sorted(todo, key=lambda x: -len(x[0]["bit_sites_um"])):
        d = legalise(t, b["bit_sites_um"], b["bit_site_cell_um"], target, hard, occ)
        if d is None:
            return rep, f"no legal spot for bank {b['id']} within {BANK_REACH:g} um of its target"
        b["bit_sites_um"] = shift_sites(b["bit_sites_um"], *d)
        for c in cells(b["bit_sites_um"], b["bit_site_cell_um"]):
            occ.add(c)
        rep["banks"] += 1
        rep["max_um"] = max(rep["max_um"], round(abs(d[0] - target[0]) + abs(d[1] - target[1]), 1))
    return rep, None


def seat_sinks(t, moved_boxes):
    """explicit clock sink points under a moved core -> nearest free point"""
    B = H.boxes(t)
    W, Ht = t["outline_um"]
    n = 0
    for key in ("sink_sites_um", "reach_fix_sinks"):
        for r in (t.get("clock") or {}).get(key) or []:
            if any(b[0] < r[0] < b[2] and b[1] < r[1] < b[3] for b in moved_boxes):
                for k in range(1, 200):
                    q = next(((r[0] + dx * G / 2, r[1] + dy * G / 2) for dx in range(-k, k + 1) for dy in (-(k - abs(dx)), k - abs(dx))
                              if 0 <= r[0] + dx * G / 2 <= W and 0 <= r[1] + dy * G / 2 <= Ht and H.clear((r[0] + dx * G / 2, r[1] + dy * G / 2), B) >= 4.32), None)
                    if q:
                        r[0], r[1] = round(q[0], 3), round(q[1], 3)
                        n += 1
                        break
    return n


# ------------------------------------------------------------------------------------------------- apply
def apply_moves(P, tn, moves, root=None):
    """moves = {inst: (x, y) new origin}.  Edits P type tn in place; on refusal the base type is restored."""
    t = P["partition_types"][tn]
    base = copy.deepcopy(t)
    hc = {h["inst"]: h for h in t["hard_cores"]}
    r = dict(type=tn, moves={n: [list(hc[n]["origin_um"]), list(v)] for n, v in moves.items()})
    try:
        old = {n: lbox_of(hc[n]) for n in moves}
        delta = {n: (v[0] - hc[n]["origin_um"][0], v[1] - hc[n]["origin_um"][1]) for n, v in moves.items()}
        sd = {n: dict(origin_um=list(v), orient=hc[n].get("orient", "R0")) for n, v in moves.items()}
        r["rigid"] = H.move_lanes(t, sd, 0, budgets=P.get("budgets"), root=root)
        ov = [(a, b) for i, (a, *ra) in enumerate(H.boxes(t)) for b, *rb in H.boxes(t)[i + 1:] if hit(ra, rb, -0.001) and (a in moves or b in moves)]
        if ov:
            raise ValueError(f"core overlap after the move: {ov[:3]}")
        lanes = set(moves) & set(lanes_of(t))
        bare = sorted(n for n in lanes if not all((c, n) in lane_groups(base) for c in ("hi", "ho")))
        if bare:
            raise ValueError(f"lane(s) without hi and ho station rows (the vn link is not re-sitable, its hop unchecked): {bare}")
        r["lane_rows"], why = resite_lane_rows(t, lanes)
        if why:
            raise ValueError(why)
        r["seated"] = len(LR.seat(t))
        hf = LR.fix_hops(t, base.get("internal_stations") or [])
        r["hop_fix"] = dict(resited=len(hf["resited"]), grown=len(hf["grown"]), left=len(hf["left"]))
        if hf["grown"] or hf["left"]:
            raise ValueError(f"station rows need a new stage or stay over reach: {(hf['grown'] + hf['left'])[:3]}")
        r["banks"], why = resite_banks(t, base, {n: (old[n], delta[n]) for n in moves})
        if why:
            raise ValueError(why)
        r["sinks_seated"] = seat_sinks(t, [corebox(t)[n] for n in moves])
        r["check"] = check_type(tn, t, base)
        if not r["check"]["pass"]:
            raise ValueError("check: " + "; ".join(r["check"]["fail"][:6]))
        t["note"] = t.get("note", "") + f" | S81-LEAF-GEN 12-03: {len(moves)} core(s) moved with every rider re-sited (leaf_resite.py)"
        r["result"] = "moved"
    except (ValueError, SystemExit) as e:
        t.clear()
        t.update(base)
        r["result"] = f"REFUSED {e}"
    return r


def apply_court(P, tn, rect, mv, root=None, anywhere=False, tries=8):
    """slots for the intruding lanes, applied; a slot whose re-site refuses is banned and the search repeats"""
    banned, r = {}, None
    for _ in range(tries):
        t = P["partition_types"][tn]
        sl, left = court_slots(t, rect, mv, banned=banned)
        tier = 1
        if left and anywhere:
            more, left = court_slots(t, rect, mv, banned=banned, anywhere=True)
            sl, tier = more, 2
        if left:
            return r or dict(type=tn, result=f"REFUSED no slot for {left} (tier {2 if anywhere else 1}; outline growth)")
        r = apply_moves(P, tn, sl, root)
        r["tier"] = tier
        if r["result"] == "moved":
            return r
        m = re.search(r"(g_ln\[\d+\]|ln_\d+_|g_ln_\d+_)", r["result"])
        if not m:
            return r
        k = int(re.search(r"\d+", m[1])[0])
        bad = next((n for n in sl if n.endswith("g_ln[%d].u_l" % k)), None)
        if bad is None:                                  # a lane that did not move: nothing to ban
            return r
        banned.setdefault(bad, []).append(sl[bad])
    return r


# ------------------------------------------------------------------------------------------------- check
def stale_items(t):
    """{family: set of keys} of sites standing inside a core box, and rows over reach: what a move leaves behind"""
    B = [b[1:] for b in H.boxes(t)]
    inn = lambda p: any(b[0] + 1e-6 < p[0] < b[2] - 1e-6 and b[1] + 1e-6 < p[1] < b[3] - 1e-6 for b in B)    # noqa: E731
    out = {k: set() for k in ("bank_in_core", "ft_in_core", "station_in_core", "relay_in_core", "sink_in_core", "start_in_core", "hop_over", "bank_overlap")}
    seen = Occ()
    for b in (t.get("clock") or {}).get("soft_reg_banks") or []:
        cs = cells(b["bit_sites_um"], b["bit_site_cell_um"])
        bb = bank_box(b)
        if any(hit(bb, k) for k in B) and any(hit(c, k, -1e-6) for c in cs for k in B):
            out["bank_in_core"].add(b["id"])
        if any(seen.hit(c) for c in cs):
            out["bank_overlap"].add(b["id"])
        for c in cs:
            seen.add(c)
    for f, j, row in ft_groups(t):
        cs = cells(row, f.get("bit_site_cell_um") or [1.404, 0.27])
        if any(hit(c, k, -1e-6) for c in cs for k in B):
            out["ft_in_core"].add("%s.%d" % (f.get("name"), j))
        if any(seen.hit(c) for c in cs):
            out["bank_overlap"].add("ft %s.%d" % (f.get("name"), j))
    for i, e in enumerate(t.get("internal_stations") or []):
        if not e.get("regs_um"):
            continue
        if any(inn(p) for p in e["regs_um"]):
            out["station_in_core"].add(i)
        if e.get("from_um") and e.get("to_um") and max(LR._hops(e)) > HOP + 1e-6:
            out["hop_over"].add(i)
    for k, v in (t.get("relay_sites") or {}).items():
        if isinstance(v, list) and len(v) >= 2 and isinstance(v[0], (int, float)) and inn(v):
            out["relay_in_core"].add(k)
    ck = t.get("clock") or {}
    for key in ("sink_sites_um", "reach_fix_sinks"):
        for i, r in enumerate(ck.get(key) or []):
            if inn(r):
                out["sink_in_core"].add((key, i))
    for key in LR.CLOCK_SITE_KEYS:
        def walk(o, path):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in LR.SITE_KEYS and isinstance(v, list) and len(v) >= 2 and isinstance(v[0], (int, float)):
                        if inn(v):
                            out["start_in_core"].add(path + "/" + k)
                    else:
                        walk(v, path + "/" + k)
            elif isinstance(o, list):
                for i, v in enumerate(o):
                    walk(v, "%s[%d]" % (path, i))
        walk(ck.get(key), key)
    return out


def bank_drift(t):
    out = {}
    for b in (t.get("clock") or {}).get("soft_reg_banks") or []:
        m = BANK_RE.search(b["id"])
        if m:
            s = station_site(t, int(m[1]), m[2], int(m[3]))
            if s:
                out[b["id"]] = md(centroid(b), s)
    return out


def check_type(tn, t, base):
    """every item must be no worse than the base type, and nothing of a moved core may be left behind"""
    fail = []
    a, b = stale_items(t), stale_items(base)
    for k in a:
        new = a[k] - b[k]
        if new:
            fail.append(f"{k}: {len(new)} new ({sorted(map(str, new))[:3]})")
    d, d0 = bank_drift(t), bank_drift(base)
    stale = sorted(k for k, v in d.items() if v > DRIFT and v > d0.get(k, 0.0) + 20.0)
    if stale:
        fail.append(f"bank_stale: {len(stale)} soft banks off their station ({stale[:3]}, worst {max(d[k] for k in stale):.0f} um)")
    moved = {h["inst"] for h in t["hard_cores"] for o in base["hard_cores"] if o["inst"] == h["inst"] and o["origin_um"] != h["origin_um"]}
    if moved:
        # core clock pins: the tap of a moved lane is legal and near the moved core
        bad = H.core_tap_errors(t, moved)
        if bad:
            fail.append(f"core_tap: {bad[:3]}")
        for tp in (t.get("clock") or {}).get("taps") or []:
            if tp.get("kind") == "core" and tp.get("name", "").rsplit(".", 1)[0] in moved:
                bx = corebox(t)[tp["name"].rsplit(".", 1)[0]]
                dist = max(bx[0] - tp["xy"][0], 0, tp["xy"][0] - bx[2]) + max(bx[1] - tp["xy"][1], 0, tp["xy"][1] - bx[3])
                if dist > 60.0:
                    fail.append(f"core_tap_stale: {tp['name']} {dist:.0f} um from its core")
        n, n0 = set(H.added_tap_errors(t)), set(H.added_tap_errors(base))
        if n - n0:
            fail.append(f"added_tap: {sorted(n - n0)[:3]}")
        L = [lbox_of(h) for h in lanes_of(t).values()]
        bands = H.band_rects(t)
        if any(hit(lbox_of(h), r) for n_, h in lanes_of(t).items() if n_ in moved for r in bands):
            fail.append("lane_on_band")
    return dict(type=tn, **{"pass": not fail}, fail=fail, moved=sorted(moved),
                counts={k: [len(b[k]), len(a[k])] for k in a}, bank_drift_max_um=[round(max(d0.values(), default=0), 1), round(max(d.values(), default=0), 1)])


def plan_env(plan, root):
    """a temporary plan copy resolves its side files (core pin tables, sink bins) where the ORIGINAL plan did"""
    os.environ.setdefault("OT_PLAN_ROOT", str(Path(plan).resolve().parent))
    if root:
        os.environ.setdefault("OT_REPO_ROOT", str(Path(root).resolve()))


def reach_run(mode, plan, types, root, out_dir, extra=()):
    rex = "^(%s)$" % "|".join(map(re.escape, types))
    j = Path(out_dir) / f"reach_{mode}_{Path(plan).stem}.json"
    cmd = [sys.executable, "-B", str(HERE / "reach_fix.py"), mode, str(plan), "--types", rex, "-j", "4"] + (["--repo", root] if root else [])
    cmd += (["--json", str(j)] if mode == "check" else ["--event", str(j)]) + list(extra)
    p = subprocess.run(cmd, capture_output=True, text=True)      # OT_PLAN_ROOT / OT_REPO_ROOT: set by plan_env (the temp plans stand outside the tree)
    if not j.exists():
        raise SystemExit(f"reach_fix {mode} rc {p.returncode}: {p.stderr[-2000:]}")
    return json.loads(j.read_text()), p.returncode


def reach_compare(base_plan, new_plan, types, root, tmp):
    """reach_fix classes 1 (tap radius), 2 (tap sinks), 4 (signal hop), 5 (reset reach) no worse than the base"""
    a, _ = reach_run("check", base_plan, types, root, tmp)
    b, _ = reach_run("check", new_plan, types, root, tmp)
    A = {r["type"]: r for r in a["rows"]}
    fail, tab = [], {}
    for r in b["rows"]:
        o = A[r["type"]]
        tab[r["type"]] = {c: [o.get(c), r.get(c)] for c in ("c1", "c2", "c4", "c5")}
        w = [c for c in ("c1", "c2", "c4", "c5") if (r.get(c) or 0) > (o.get(c) or 0)]
        if w or (r.get("error") and not o.get("error")):
            fail.append(f"{r['type']}: worse {w} {r.get('error', '')} {(r.get('reset') or {}).get('raw_detail', [])[:3]}")
    return fail, tab


def anchor_check(plan, types, root):
    """every reset_tree_anchor name resolves on the tree the new plan builds (stale anchors fail closed)"""
    import reach_fix as RF, reset_anchor as RA, reset_tree as RT
    RF.set_repo(root)
    raw, _ = RF.load_raw(plan)
    P = RF.plan_obj(raw, plan)
    fail = []
    for tn in types:
        t = copy.deepcopy(raw["partition_types"][tn])
        if (t.get("clock") or {}).get(RA.KEY):
            try:
                RA.resolve(tn, t, RT.for_type(P, tn), root)
            except (RA.AnchorError, OSError) as e:
                fail.append(str(e)[:300])
    return fail


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("survey", "court", "move", "check"))
    ap.add_argument("plan")
    ap.add_argument("out", nargs="?")
    ap.add_argument("report", nargs="?")
    ap.add_argument("--types", default=r"^ot_s81sl_(kv_)?leaf__t")
    ap.add_argument("--move", action="append", default=[])
    ap.add_argument("--root", default=None)
    ap.add_argument("--base")
    ap.add_argument("--anywhere", action="store_true", help="court: tier 2 slots (outside the court, any side of vn) when no lane-side slot exists")
    ap.add_argument("--json")
    ap.add_argument("--court", type=float, default=COURT)
    ap.add_argument("--margin", type=float, default=MARGIN)
    ap.add_argument("--reach", action="store_true", help="check: also reach_fix classes 1,2,4,5 and the reset anchors; court/move: run reach_fix fix first")
    a = ap.parse_args()
    P = json.load(open(a.plan))
    if a.root is None and (Path.cwd() / "physical/die_plan").is_dir():
        a.root = str(Path.cwd())
    if a.cmd == "survey":
        rep = []
        for tn, t in sel(P, a.types):
            rect = court_rect(t, a.court, a.margin)
            if rect is None:
                rep.append(dict(type=tn, result="no vn.u_a / lanes"))
                continue
            mv = intruders(t, rect)
            sl, left = court_slots(t, rect, mv)
            r = dict(type=tn, court=[round(v, 2) for v in rect], intruders=len(mv), placed=len(sl), outline=t["outline_um"], grow_x_um=0.0)
            if left:
                east = rect[0] >= vn_a(t)[2] - 0.01
                r["tier2_fits"] = not court_slots(t, rect, mv, anywhere=True)[1]
                for k in range(1, 4):
                    g = k * math.ceil((LR.LW + LR.COL_GAP) / G) * G
                    if not court_slots(t, rect, mv, g)[1]:
                        r["grow_x_um"] = round(g, 2)
                        break
                else:
                    r["grow_x_um"] = None
                r["grow_side"] = "E" if east else "W"
            r["result"] = "clean" if not mv else ("fits" if not left else "needs room")
            rep.append(r)
            print("SURVEY", tn.split("__", 1)[1], r["result"], "intruders", len(mv), "placed", len(sl), "grow", r["grow_x_um"], r.get("grow_side", ""))
        from collections import Counter
        print(Counter(r["result"] for r in rep))
        json.dump(rep, open(a.json, "w"), indent=1) if a.json else None
        return 0
    if a.cmd == "check":
        B = json.load(open(a.base))
        rep, types = [], []
        for tn, t in sel(P, a.types):
            r = check_type(tn, t, B["partition_types"][tn])
            rep.append(r)
            types.append(tn)
            print("LEAF_RESITE_CHECK", tn, "PASS" if r["pass"] else "FAIL", r["fail"][:6])
        fail = [r for r in rep if not r["pass"]]
        if a.reach:
            plan_env(a.base, a.root)
            with tempfile.TemporaryDirectory() as tmp:
                f, tab = reach_compare(a.base, a.plan, types, a.root, tmp)
            f += anchor_check(a.plan, types, a.root)
            print("LEAF_RESITE_REACH", "PASS" if not f else "FAIL", json.dumps(tab), f[:6])
            rep.append(dict(reach=tab, fail=f))
            fail += f
        json.dump(rep, open(a.json, "w"), indent=1) if a.json else None
        return 1 if fail else 0
    plan_env(a.plan, a.root)
    base = copy.deepcopy(P)
    jobs = {}
    if a.cmd == "court":
        for tn, t in sel(P, a.types):
            rect = court_rect(t, a.court, a.margin)
            if not intruders(t, rect):
                jobs[tn] = "clean"
            else:
                jobs[tn] = ("court", rect, intruders(t, rect))
    else:
        for m in a.move:
            tn, inst, d = m.split(":")
            tn = tn if tn.startswith("ot_") else "ot_s81sl_leaf__" + tn
            t = P["partition_types"][tn]
            h = next(h for h in t["hard_cores"] if h["inst"].endswith(inst))
            dx, dy = map(float, d.split(","))
            jobs.setdefault(tn, {})[h["inst"]] = (round(h["origin_um"][0] + dx, 4), round(h["origin_um"][1] + dy, 4))
    rep = []
    for tn, j in jobs.items():
        if isinstance(j, str):
            r = dict(type=tn, result=j)
        elif isinstance(j, tuple):
            r = apply_court(P, tn, j[1], j[2], a.root, anywhere=a.anywhere)
        else:
            r = apply_moves(P, tn, j, a.root)
        rep.append(r)
        print("LEAF_RESITE", tn, r["result"], {n.split(".")[-2] + "." + n.split(".")[-1] if "." in n else n: v[1] for n, v in r.get("moves", {}).items()},
              "banks", r.get("banks"), "lane_rows", len(r.get("lane_rows") or []))
    moved = [r["type"] for r in rep if r["result"] == "moved"]
    if moved and a.reach:
        with tempfile.TemporaryDirectory() as tmp:
            mid, fixed, bp = Path(tmp) / "mid.json", Path(tmp) / "fixed.json", Path(tmp) / "base.json"
            json.dump(P, open(mid, "w"))
            json.dump(base, open(bp, "w"))
            ev, rc = reach_run("fix", mid, moved, a.root, tmp, ["--out-plan", str(fixed), "--classes", "1,2,4,5", "--ref-plan", str(bp)])
            P = json.load(open(fixed))
            f, tab = reach_compare(bp, fixed, moved, a.root, tmp)
            f += anchor_check(fixed, moved, a.root)
        rep.append(dict(reach_fix=dict(applied=ev.get("applied"), rc=rc, cycles_added=ev.get("cycles_added")), reach=tab, reach_fail=f))
        print("LEAF_RESITE_REACH applied", ev.get("applied"), "cycles", ev.get("cycles_added"), "fail", f)
        for tn in moved:
            c = check_type(tn, P["partition_types"][tn], base["partition_types"][tn])
            if not c["pass"]:
                f.append(f"{tn}: after reach fix: {c['fail'][:3]}")
        if f:
            print("LEAF_RESITE_FAIL", f)
            json.dump(rep, open(a.report, "w"), indent=1)
            return 1
    json.dump(rep, open(a.report, "w"), indent=1)
    if not moved or any(r.get("result", "").startswith("REFUSED") for r in rep):
        return 1
    json.dump(P, open(a.out, "w"))
    if a.reach:         # row_gate COMPOSEDROP: what the re-solve of the reset tree drops from its published snapshot, declared
        Path(a.out + ".drop_list").write_text("".join(
            f"partition_types.{n}.clock.landing_contract.collector_tree* # leaf_resite: the reset tree is re-solved after the core move\n" for n in moved))
    return 0


if __name__ == "__main__":
    sys.exit(main())
