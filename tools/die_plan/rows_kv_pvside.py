#!/usr/bin/env python3
"""rows_kv_pvside.py PLAN_IN PLAN_OUT EVENT.json --repo ROOT [--types T1,T2] [--jobs N]

KV-AREA-PVTILE 12-08: in a kv3_pv* type that has already been widened in x (1080 -> 2160 per block, die step of KV-AREA-C1) the two
pairs of each half-group stand SIDE BY SIDE instead of behind each other, so no net of an outer pair crosses a pair macro.  y outline,
join position and die pin windows are unchanged.  Targets only; positions / mirrors only, never a core shape:
  P1 a group is a join and its four pair cores (by the conns links, else by x overlap); two groups per 2160 um block.  The group is
     MARGIN from its block edge, its two pair columns are INGAP apart, the join is centred in x on the group;
  P2 the two lower pairs of a group stand in one row CLEAR below the join with the pin face up, the two upper pairs in one row CLEAR
     above it with the pin face down; in a row the pair on the join's W face stands west, the pair on the E face east;
  P3 a landing core (cl_*) on a type face keeps its place; one beside a join / pair keeps its offset to it; then every landing core
     goes to the nearest lattice site that is off every core and PIN_CLEAR from every pair / join pin face, with its own pin faces PIN_CLEAR from every
     pair / join / landing core.
Everything else follows through the street_rule legalize pipeline (as rows_kv_pvreseat.py: core_place.write_type riding coordinates
and stations, free_remap, re-site of points under moved cores, ft / station register adds, clock tap repair, reset re-select, G0).
"""
import argparse
import copy
import hashlib
import math
import re
import sys
from pathlib import Path

GX, GY = 8.64, 4.32
BLOCK_W = 2160.0
MARGIN = 95.04
INGAP = 120.96
CLEAR = 241.92
PIN_CLEAR = 43.2
VPORT = "rtl/qwen_sys/kv_bootage_20261019/qkd_pv16_vport_b.sv"
VPORT_BASE_SHA = "277d6a312fd0acd4aa7658818f7f7245b5340fc8a1df118d136268bf190e28fc"       # the bind tree's own file
VPORT_PIPE_SHA = "7b0f9022f4eb7dc72fd4c3948afa661f1857bbf5eac376400f6cd846b1b8173e"       # KV-PV drop-in: base + SELPIPE hunk
SIDE_CLEAR = 15.12
RIDE_NEAR = 60.0
EDGE_NEAR = 20.0
FACE_KEEP = 16.0           # PD-GATE IO-PINS-BOXED: >= 15 um in front of die pins
EDGE_KEEP = 45.0          # a free point this close to the outline belongs to the die pin windows: it does not move
NARROW = 30.0


def _snap(v, g):
    return round(round(v / g) * g, 4)


def _box(h, org=None):
    x, y = org or h["origin_um"]
    w, hh = h["outline_um"]
    return (x, y, x + w, y + hh)


def _dist(a, b):
    """rectilinear gap of two boxes (0 when they touch / overlap)"""
    return max(a[0] - b[2], b[0] - a[2], 0.0) + max(a[1] - b[3], b[1] - a[3], 0.0)


def pin_faces(h, orient):
    """faces of a pair / join core that carry signal pins, in the type frame"""
    if h.get("module") == "kv3_pv_pair":          # the LEF signal face is the bottom one in R0
        return "N" if orient in ("MX", "R180") else "S"
    return "NSEW"


def keepout(box, faces, clear=PIN_CLEAR, side=SIDE_CLEAR):
    x0, y0, x1, y1 = box
    return (x0 - (clear if "W" in faces else side), y0 - (clear if "S" in faces else side),
            x1 + (clear if "E" in faces else side), y1 + (clear if "N" in faces else side))


def _hit(a, b):
    return a[0] < b[2] - 1e-6 and b[0] < a[2] - 1e-6 and a[1] < b[3] - 1e-6 and b[1] < a[3] - 1e-6


def groups_of(cores, links=None):
    """[(join, [pairs])] sorted by join x.  links: {pair inst: (join inst, join face)}"""
    pairs = [h for h in cores if h.get("module") == "kv3_pv_pair"]
    joins = sorted((h for h in cores if "pv_join" in h.get("module", "")), key=lambda h: h["origin_um"][0])
    out = []
    for j in joins:
        jb = _box(j)
        if links:
            mine = [p for p in pairs if links.get(p["inst"], (None,))[0] == j["inst"]]
        else:
            mine = [p for p in pairs if _box(p)[0] < jb[2] and jb[0] < _box(p)[2]]
        if len(mine) != 4:
            raise SystemExit(f"{j['inst']}: {len(mine)} pair cores in the group (want 4)")
        out.append((j, mine))
    if sum(len(m) for _, m in out) != len(pairs):
        raise SystemExit("pair cores without a join group")
    return out


def targets(t, links=None):
    """-> ({inst: [x, y]}, {inst: 'MX'}, records) of the (already x-widened) pv type t"""
    W, H = (float(v) for v in t["outline_um"])
    cores = t["hard_cores"]
    G = groups_of(cores, links)
    nblk = len(G) // 2
    if len(G) % 2 or abs(W - nblk * BLOCK_W) > 1e-3:
        raise SystemExit(f"outline {W} x {H}: want {len(G) // 2} blocks of {BLOCK_W} um (widen the pv slot first)")
    new, flip, recs = {}, {}, []
    for k, (j, mine) in enumerate(G):
        pw, ph = mine[0]["outline_um"]
        jw, jh = j["outline_um"]
        ingap = _snap(pw + INGAP, GX) - pw
        gw = 2 * pw + ingap
        blk = (k // 2) * BLOCK_W
        x0 = blk + (MARGIN if k % 2 == 0 else _snap(BLOCK_W - MARGIN - gw, GX))
        x0 = _snap(x0, GX)
        xs = [x0, _snap(x0 + pw + ingap, GX)]
        jx, jy = _snap(x0 + (xs[1] - x0 + pw - jw) / 2, GX), j["origin_um"][1]
        new[j["inst"]] = [jx, jy]
        order = sorted(mine, key=lambda p: (p["origin_um"][1], p["inst"]))
        rows = (("lower", order[:2], _snap(jy - CLEAR - ph, GY)), ("upper", order[2:], _snap(jy + jh + CLEAR, GY)))
        for name, row, y in rows:
            if (name == "lower") != all(p["origin_um"][1] < jy for p in row):
                raise SystemExit(f"{j['inst']}: {name} row is not on one side of the join")
            if y < 0 or y + ph > H:
                raise SystemExit(f"{j['inst']}: {name} pair row y {y} leaves the outline")

            def rank(p):
                f = (links or {}).get(p["inst"], (None, None))[1]
                return {"W": 0, "E": 2}.get(f, 1)
            row = sorted(row, key=lambda p: (rank(p), p["origin_um"][0], p["inst"]))
            for p, x in zip(row, xs):
                new[p["inst"]] = [x, y]
                face_up = p.get("orient", "R0") in ("MX", "R180")
                if face_up != (name == "lower"):
                    flip[p["inst"]] = "MX"
                recs.append(dict(core=p["inst"], row=name, join_face=(links or {}).get(p["inst"], (None, None))[1], origin=[x, y]))
    land(t, new, flip, recs)
    move = {h["inst"]: new[h["inst"]] for h in cores
            if h["inst"] in new and [round(v, 4) for v in h["origin_um"]] != new[h["inst"]]}
    return move, flip, recs


def _orient_after(h, flip):
    o = h.get("orient", "R0")
    if flip.get(h["inst"]) != "MX":
        return o
    return {"R0": "MX", "MX": "R0", "MY": "R180", "R180": "MY"}[o]


# demand rule of PD-AUDIT (CHANNEL-TABLE.md): gap >= max(15, 1.25 x pins in span / tracks per um); a vertical channel (x gap) has
# 52 usable tracks per um, a horizontal one (y gap) 33
TRK = dict(x=52.0, y=33.0)


def need_um(pins, axis):
    return max(15.0, 1.25 * pins / TRK[axis])


def landing_need(c, axis):
    """pins of one face of a landing core ~ its bus width (module kv_cland_w<N>_...), +4 %"""
    m = re.search(r"_w(\d+)_", c.get("module", ""))
    return need_um(1.04 * int(m.group(1)), axis) if m else PIN_CLEAR


def landing_pair_need(c, other_module, axis):
    n = [re.search(r"_w(\d+)_", m) for m in (c.get("module", ""), other_module)]
    return need_um(1.04 * sum(int(m.group(1)) for m in n if m), axis)


def pin_fronts(cores, new):
    """the area in front of every pair pin face, up to the far edge of its join row: no landing core stands between a pair and its loads"""
    joins = [_box(h, new[h["inst"]]) for h in cores if h["inst"] in new and "pv_join" in h.get("module", "")]
    if not joins:
        return []
    lo, hi = min(j[1] for j in joins), max(j[3] for j in joins)
    mid = (lo + hi) / 2
    out = []
    for h in cores:
        if h["inst"] in new and h.get("module") == "kv3_pv_pair":
            x0, y0, x1, y1 = _box(h, new[h["inst"]])
            out.append((x0, y1, x1, hi) if y1 <= mid else (x0, lo, x1, y0))
    return out


def streets(cores, new, W):
    """[(x0, x1)] of the free street between the two groups of every block"""
    out = []
    for blk in range(int(round(W / BLOCK_W))):
        mine = [_box(h, new[h["inst"]]) for h in cores if h["inst"] in new
                and (h.get("module") == "kv3_pv_pair" or "pv_join" in h.get("module", ""))]
        mine = [b for b in mine if blk * BLOCK_W <= b[0] < (blk + 1) * BLOCK_W]
        mid = (blk + 0.5) * BLOCK_W
        out.append((max(b[2] for b in mine if b[0] < mid), min(b[0] for b in mine if b[0] >= mid)))
    return out


def free_map(R0, R1, WH0, WH1, flipped=()):
    """free-space points after a re-arrangement (replaces street_rule.make_free_map, whose rubber sheet assumes the cores keep their
    order): a point at the die pin windows stays; a point within RIDE_NEAR of a core keeps its offset to that core (mirrored with a
    mirrored core); every other point stays; nothing is left inside a core"""
    W, H = WH1

    def f(x, y):
        nx, ny = x, y
        if EDGE_KEEP <= x <= W - EDGE_KEEP and EDGE_KEEP <= y <= H - EDGE_KEEP and R0:
            d, i = min((_dist((x, y, x, y), r), i) for i, r in enumerate(R0))
            if d <= RIDE_NEAR:
                a, b = R0[i], R1[i]
                v = y - a[1]
                if i in flipped:
                    v = (a[3] - a[1]) - v
                nx, ny = b[0] + (x - a[0]), b[1] + v
        for _ in range(4):
            hit = [r for r in R1 if r[0] + 1e-6 < nx < r[2] - 1e-6 and r[1] + 1e-6 < ny < r[3] - 1e-6]
            if not hit:
                break
            x0, y0, x1, y1 = hit[0]
            c = sorted([(nx - x0, x0 - .54, ny), (x1 - nx, x1 + .54, ny), (ny - y0, nx, y0 - .54), (y1 - ny, nx, y1 + .54)])
            nx, ny = next(((p, q) for _d, p, q in c if 0 <= p <= W and 0 <= q <= H), (nx, ny))
        return [round(min(max(nx, 0.0), W), 4), round(min(max(ny, 0.0), H), 4)]
    return f


def _free_spot(want, w, h, W, H, blocks, step=(GX, GY), span=40):
    """nearest lattice lower-left of a w x h box, inside the outline and off every box of blocks"""
    i0, j0 = round(want[0] / step[0]), round(want[1] / step[1])
    best = None
    for di in range(-span, span + 1):
        for dj in range(-2 * span, 2 * span + 1):
            x, y = round((i0 + di) * step[0], 4), round((j0 + dj) * step[1], 4)
            d = abs(x - want[0]) + abs(y - want[1])
            if (best is None or d < best[0]) and x >= 0 and y >= 0 and x + w <= W and y + h <= H \
                    and not any(_hit((x, y, x + w, y + h), b) for b in blocks):
                best = (d, [x, y])
    return best and best[1]


def _core_boxes(t):
    return [_box(h) for h in t["hard_cores"]]


def _windows(t):
    """die pin windows of a type, which the row must not move"""
    out = [("bus", b["name"], b.get("face"), str(b.get("window_um"))) for b in t.get("buses") or []]
    out += [("ft", f["name"], f.get("in_face"), str(f.get("in_window_um")), f.get("out_face"), str(f.get("out_window_um")))
            for f in t.get("ft_slots") or []]
    W, H = t["outline_um"]

    def edge(p):
        return p[0] < 6 or p[1] < 6 or W - p[0] < 6 or H - p[1] < 6
    for p in (((t.get("clock") or {}).get("landing_contract") or {}).get("pins")) or []:
        out.append(("pin", p["name"], str(p.get("xy_um"))))
    for s in t.get("internal_stations") or []:
        for k in ("from_um", "to_um"):
            if s.get(k) and edge(s[k]):
                out.append(("st", s.get("conn"), k, str([round(v, 3) for v in s[k]])))
    return out


def audit(t0, t1, taps=None, reach=405.0):
    """counts of what must live inside the abutted block: (total, violating) per class"""
    W, H = t1["outline_um"]
    R = _core_boxes(t1)

    def under(p, m=0.0):
        return any(r[0] - m + 0.01 < p[0] < r[2] + m - 0.01 and r[1] - m + 0.01 < p[1] < r[3] + m - 0.01 for r in R)

    def narrow(p):
        """between two cores (or a core and the outline) closer than NARROW"""
        for ax, o in ((0, 1), (1, 0)):
            lo = [r[ax + 2] for r in R if r[o] < p[o] < r[o + 2] and r[ax + 2] <= p[ax] + 0.01]
            hi = [r[ax] for r in R if r[o] < p[o] < r[o + 2] and r[ax] >= p[ax] - 0.01]
            if (lo or hi) and min(hi or [(W, H)[ax]]) - max(lo or [0.0]) < NARROW:
                return True
        return False

    def man(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    out = {}
    bad_ft, hop_max = set(), 0.0
    for k, f in enumerate(t1.get("ft_slots") or []):
        pts = [r[:2] for r in f.get("regs_um") or [] if isinstance(r, list)]
        for st in f.get("bit_sites_um") or []:
            pts += [p[:2] for p in st] if st and isinstance(st[0], list) else [st[:2]]
        if any(under(p) for p in pts):
            bad_ft.add(k)
    out["ft_slots"] = dict(total=len(t1.get("ft_slots") or []), under_core=len(bad_ft))
    st_bad, st_hop, nreg = 0, 0, 0
    for s in t1.get("internal_stations") or []:
        regs = [r[:2] for r in s.get("regs_um") or []]
        nreg += len(regs)
        if any(under(p) for p in regs):
            st_bad += 1
        if regs:
            ch = [s["from_um"]] + regs + [s["to_um"]]
            if max(man(a, b) for a, b in zip(ch, ch[1:])) > reach + 0.01:
                st_hop += 1
    out["stations"] = dict(total=len(t1.get("internal_stations") or []), regs=nreg, under_core=st_bad, hop_over_405=st_hop)
    rs = list((t1.get("relay_sites") or {}).values())
    cnt = {}
    for v in rs:
        key = (round(v[0], 3), round(v[1], 3))
        cnt[key] = cnt.get(key, 0) + 1
    out["relay_sites"] = dict(total=len(rs), under_core=sum(under(v) for v in rs), narrow_gap=sum(narrow(v) for v in rs),
                              coincident=sum(n - 1 for n in cnt.values() if n > 1))
    rc = [c[1:3] for c in (t1.get("reset") or {}).get("consumer_sites_um") or []]
    out["reset_consumer_sites"] = dict(total=len(rc), narrow_gap=sum(narrow(v) for v in rc))
    if taps is not None:
        out["clock_taps"] = dict(total=len(taps), on_core=sum(under(p) for p in taps))
    w0, w1 = _windows(t0), _windows(t1)
    out["face_windows"] = dict(total=len(w0), moved=len(set(w0) - set(w1)))
    new = {h["inst"]: h["origin_um"] for h in t1["hard_cores"]}
    out["street"] = [dict(x=[round(a, 3), round(b, 3)], cores_in=sum(r[0] < b - 0.01 and a + 0.01 < r[2] for r in R))
                     for a, b in streets(t1["hard_cores"], new, W)]
    return out


def port_of(t, c):
    """die entry point of the bus a landing core serves: its forwarded-clock face pin (None when the plan has no such pin)"""
    bus = c["inst"][3:] if c["inst"].startswith("cl_") else None
    pins = (((t.get("clock") or {}).get("landing_contract") or {}).get("pins")) or []
    for p in pins:
        if bus and p.get("name") == "fclk_in_" + bus:
            return [float(v) for v in p["xy_um"][:2]]
    return None


def land(t, new, flip, recs):
    """P3: landing cores.  new is extended in place."""
    W, H = (float(v) for v in t["outline_um"])
    cores = t["hard_cores"]
    big = [h for h in cores if h["inst"] in new]
    small = [h for h in cores if h["inst"] not in new]
    kos = [keepout(_box(h, new[h["inst"]]), pin_faces(h, _orient_after(h, flip))) for h in big]
    kos += [(a, 0.0, b, H) for a, b in streets(cores, new, W)]          # the street between the groups stays free, full height
    kos += pin_fronts(cores, new)
    for p in (t.get("reset") or {}).get("local_taps_um") or []:      # a local reset tap is never covered
        kos.append((p[0] - 6.0, p[1] - 6.0, p[0] + 6.0, p[1] + 6.0))
    placed, placed_mod = [], []
    bigbox = [_box(h, new[h["inst"]]) for h in big]
    for c in sorted(small, key=lambda h: -h["outline_um"][0] * h["outline_um"][1]):
        b = _box(c)
        cw, ch = c["outline_um"]
        x, y = c["origin_um"]
        # the join a ring feeds comes first: a ring within reach of a join belongs to it even when a pair is a little closer
        port = port_of(t, c)
        near = min(big, key=lambda h: (_dist(b, _box(h)) > RIDE_NEAR, "pv_join" not in h["module"], _dist(b, _box(h)), h["inst"]))
        if port is not None:                  # beside the face its bus enters by (PD-AUDIT rule b, port reach <= 405 um)
            why = "port"
            px, py = port
            want = [min(max(px - cw / 2, 17.28), W - cw - 17.28), min(max(py - ch / 2, 17.28), H - ch - 17.28)]
        elif x < EDGE_NEAR or W - b[2] < EDGE_NEAR or y < EDGE_NEAR or H - b[3] < EDGE_NEAR:
            why, want = "face", [x, y]
        elif _dist(b, _box(near)) <= RIDE_NEAR:
            why = near["inst"]
            want = [x + new[near["inst"]][0] - near["origin_um"][0], y + new[near["inst"]][1] - near["origin_um"][1]]
        else:
            why, want = "kept", [x, y]

        def legal(q):
            r = (q[0], q[1], q[0] + cw, q[1] + ch)
            m = FACE_KEEP                                    # the face pins stay uncovered and not boxed in
            if r[0] < m or r[1] < m or r[2] > W - m or r[3] > H - m:
                return False
            if any(_hit(r, k) for k in kos):
                return False
            # the landing core's own pin faces keep PIN_CLEAR to every pair / join / landing core too
            ew = "_ew" in c.get("module", "")
            own = keepout(r, "WE" if ew else "NS", clear=landing_need(c, "x" if ew else "y"), side=0.0)
            if any(_hit(own, b) for b in bigbox + placed):
                return False
            # two landing cores: the gap carries the pins of both facing faces
            both = []
            for p, o in zip(placed, placed_mod):
                gx = gy = SIDE_CLEAR
                if ew and "_ew" in o:
                    gx = max(gx, landing_pair_need(c, o, "x"))
                if not ew and "_ew" not in o:
                    gy = max(gy, landing_pair_need(c, o, "y"))
                both.append((p[0] - gx, p[1] - gy, p[2] + gx, p[3] + gy))
            return not any(_hit(r, k) for k in both)

        moved_want = why not in ("face", "kept") or not legal(want)
        q = list(want) if not moved_want else [_snap(want[0], GX), _snap(want[1], GY)]
        if not legal(q):
            best = None
            i0, j0 = round(want[0] / GX), round(want[1] / GY)
            for di in range(-150, 151):
                for dj in range(-300, 301):
                    p = (round((i0 + di) * GX, 4), round((j0 + dj) * GY, 4))
                    d = abs(p[0] - want[0]) + abs(p[1] - want[1])
                    if (best is None or d < best[0]) and legal(p):
                        best = (d, p)
            if best is None:
                raise SystemExit(f"{c['inst']}: no legal landing site near {want}")
            q = list(best[1])
        new[c["inst"]] = [round(q[0], 4), round(q[1], 4)]
        placed.append((q[0], q[1], q[0] + cw, q[1] + ch))
        placed_mod.append(c.get("module", ""))
        rec = dict(core=c["inst"], anchor=why, want=[round(want[0], 3), round(want[1], 3)], origin=new[c["inst"]])
        if port is not None:
            r = (q[0], q[1], q[0] + cw, q[1] + ch)
            rec["port_um"] = round(_dist(r, (port[0], port[1], port[0], port[1])) + 0.0, 1)
            rec["port_far_um"] = round(max(abs(port[0] - r[0]), abs(port[0] - r[2])) + max(abs(port[1] - r[1]), abs(port[1] - r[3])), 1)
        recs.append(rec)


def type_face(u, v, w, h, orient):
    """type-frame face of a point given in the core's R0 frame"""
    f = min([(u, "W"), (w - u, "E"), (v, "S"), (h - v, "N")])[1]
    if orient in ("MY", "R180"):
        f = {"W": "E", "E": "W"}.get(f, f)
    if orient in ("MX", "R180"):
        f = {"N": "S", "S": "N"}.get(f, f)
    return f


def links_of(M, conns=None):
    """{pair inst: (join inst, join face)} from the model's direct core links.  An east piece (name ...e) has no conns row of its own
    in plans before KV-PV-RXLOCAL: the join port -> face relation is then read from the uncut type's row (same join master, R0)"""
    if not M.Lname and conns:
        return _links_from_conns(M, conns)
    join = {h["inst"] for h in M.C if "pv_join" in h.get("module", "")}
    pair = {h["inst"] for h in M.C if h.get("module") == "kv3_pv_pair"}
    acc = {}
    for q, (inst, bus, val, _mate) in M.Lname.items():
        if inst not in join or val not in pair:
            continue
        a = M.L[q][0]
        i = a[0]
        u, v = a[1]
        w, h = M.dim[i]
        face = type_face(u, v, w, h, M.ori0[i])
        key = (val, inst, face)
        acc[key] = acc.get(key, 0.0) + M.L[q][2]
    out = {}
    for (p, j, f), n in sorted(acc.items(), key=lambda kv: kv[1]):
        out[p] = (j, f)                       # the face with the most bits wins
    if pair - set(out):
        raise SystemExit(f"{M.name}: pair cores without a join link: {sorted(pair - set(out))}")
    return out


def _links_from_conns(M, conns):
    cc = conns.get(M.name[:-1]) if M.name.endswith("e") else None
    join = {h["inst"] for h in M.C if "pv_join" in h.get("module", "")}
    pair = {h["inst"] for h in M.C if h.get("module") == "kv3_pv_pair"}
    if not cc:
        raise SystemExit(f"{M.name}: no core conns for this type nor for its uncut type")
    acc = {}
    for j in join:
        i = M.idx[j]
        for bus, dl in (cc.get(j) or {}).items():
            pg = M.lpins[i].get(bus)
            if not pg:
                continue
            bits, u, v = pg
            w, h = M.dim[i]
            face = type_face(u, v, w, h, M.ori0[i])
            for d in dl:
                k, _, val = str(d).partition(":")
                val = val if val in pair else val.rpartition(".")[0]
                if k == "core" and val in pair:
                    acc[(val, j, face)] = acc.get((val, j, face), 0) + bits
    out = {}
    for (p, j, f), _n in sorted(acc.items(), key=lambda kv: kv[1]):
        out[p] = (j, f)
    if pair - set(out):
        raise SystemExit(f"{M.name}: pair cores without a join link: {sorted(pair - set(out))}")
    return out


def st_hop(s):
    regs = [r[:2] for r in s.get("regs_um") or []]
    if not regs:
        return 0.0
    ch = [s["from_um"]] + regs + [s["to_um"]]
    return max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(ch, ch[1:]))


def passthrough_outputs(sv_text):
    """{output bus: [(input bus, bits)]} of the face output registers of a bound type that are driven only by face input registers
    (pure face-to-face pass-throughs)"""
    out = {}
    for m in re.finditer(r"\bu_bout_(o_[A-Za-z0-9_]+) \(\.clk\(clk\), \.rst_n\(rst_n\), \.d\((\{[^}]*\}|[^()]*)\), \.ea\(", sv_text):
        bus, expr = m.group(1), m.group(2).strip("{}")
        acc, pure = {}, True
        for term in (x.strip() for x in expr.split(",")):
            q = re.fullmatch(r"(i_[A-Za-z0-9_]+?)_q(?:\[(\d+)(?::(\d+))?\])?", term)
            if not q:
                pure = False
                break
            n = 1 if q.group(3) is None else abs(int(q.group(2)) - int(q.group(3))) + 1
            acc[q.group(1)] = acc.get(q.group(1), 0) + n
        if pure and acc:
            out[bus] = sorted(acc.items(), key=lambda kv: (-kv[1], kv[0]))
    return out


def face_point(W, H, face, lo, hi):
    mid = round((lo + hi) / 2, 3)
    return {"W": [0.0, mid], "E": [W, mid], "S": [mid, 0.0], "N": [mid, H]}[face]


def passthrough_stations(t, windows, passthrough, reach=405.0, hop=390.0):
    """new internal_stations rows for pass-through outputs that have none and whose input / output windows are further apart than
    reach.  The outputs of one bus family (name without the _p / _p_<k> suffix) get the SAME number of stages, so their bits stay
    aligned.  Stages stand on an L path, off the cores.  windows: {face: [[lo, hi, bits, bus]]}.  -> [(bus, stages)]"""
    W, H = (float(v) for v in t["outline_um"])
    at = {}
    for face, rows in (windows or {}).items():
        for lo, hi, _bits, bus in rows:
            at.setdefault(bus, face_point(W, H, face, lo, hi))
    have = {str(s.get("conn", ""))[4:] for s in t.get("internal_stations") or [] if str(s.get("conn", "")).startswith("bus:")}
    want = {}
    for bus, srcs in (passthrough or {}).items():
        if bus in have or bus not in at:
            continue
        pts = [at[i] for i, _n in srcs if i in at]
        if not pts:
            continue
        far = max(pts, key=lambda p: abs(p[0] - at[bus][0]) + abs(p[1] - at[bus][1]))
        d = abs(far[0] - at[bus][0]) + abs(far[1] - at[bus][1])
        if d > reach:
            fam = re.sub(r"_p(_\d+)?$", "", bus)
            want[bus] = (fam, far, at[bus], int(math.ceil(d / hop)) - 1, srcs)
    depth = {}
    for fam, _a, _b, n, _s in want.values():
        depth[fam] = max(depth.get(fam, 0), n)
    boxes = physical_boxes(t)

    def clear(p):
        x, y = p
        for a, b, c, d in boxes:
            if a - 2.0 < x < c + 2.0 and b - 2.0 < y < d + 2.0:
                x, y = min(((x - a, (a - 2.16, y)), (c - x, (c + 2.16, y)), (y - b, (x, b - 2.16)), (d - y, (x, d + 2.16))))[1]
        return [round(min(max(x, 0.0), W), 3), round(min(max(y, 0.0), H), 3)]
    out = []
    for bus, (fam, a, b, _n, srcs) in sorted(want.items()):
        n = depth[fam]
        corner = [a[0], b[1]] if (a[1] in (0.0, H)) else [b[0], a[1]]
        l1 = abs(corner[0] - a[0]) + abs(corner[1] - a[1])
        total = l1 + abs(b[0] - corner[0]) + abs(b[1] - corner[1])
        regs = []
        for k in range(1, n + 1):
            d = total * k / (n + 1)
            p0, p1, r = (a, corner, d) if d <= l1 else (corner, b, d - l1)
            L = abs(p1[0] - p0[0]) + abs(p1[1] - p0[1])
            f = r / L if L else 0.0
            regs.append(clear([p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f]))
        t.setdefault("internal_stations", []).append(dict(
            conn="bus:" + bus, launch="bus " + srcs[0][0], capture="face bus " + bus, from_um=list(a), to_um=list(b),
            regs_um=regs, note="KV-AREA-PVTILE face-to-face pass-through: sources " + ", ".join("%s[%d]" % s for s in srcs)))
        out.append((bus, n))
    return out


def die_port_windows(SR, raw, plan_path, n):
    """pin windows of every BUS of type n from the die ports (street_rule skips a type that has ft slot windows of its own)"""
    keep, SR.type_face_windows = SR.type_face_windows, lambda t: {}
    try:
        return SR.plan_face_windows(raw, plan_path, [n]).get(n) or {}
    finally:
        SR.type_face_windows = keep


def landing_station_sources(t):
    """a station that launches from a landing ring starts AT the ring's hard core (its face towards the destination).  The x
    widening and the re-arrangement move the core with its port but not the station's from_um, which left a ~1.5 mm unregistered
    leg between ring and first stage.  -> station indices changed"""
    cores = {h["inst"]: h for h in t.get("hard_cores") or []}
    out = []
    for i, s in enumerate(t.get("internal_stations") or []):
        launch = str(s.get("launch", ""))
        h = cores.get("cl_" + launch[len("landing ring "):].strip()) if launch.startswith("landing ring ") else None
        if h is None or not s.get("to_um"):
            continue
        a, b, c, d = _box(h)
        tx, ty = s["to_um"][:2]
        if "_ew" in h.get("module", ""):
            q = [a - 0.54 if tx < (a + c) / 2 else c + 0.54, round((b + d) / 2, 3)]
        else:
            q = [round((a + c) / 2, 3), b - 0.54 if ty < (b + d) / 2 else d + 0.54]
        q = [round(q[0], 3), round(q[1], 3)]
        if q != [round(v, 3) for v in s["from_um"][:2]]:
            s["from_um"] = q
            out.append(i)
    return out


def install(SR, record):
    import numpy as np
    import rows_kv_pvreseat as R0
    state = {}
    base_load = SR.RS.load_conns

    def load_conns(*a, **k):
        state["conns"] = base_load(*a, **k)
        return state["conns"]

    SR.RS.load_conns = load_conns
    # every pv core is placed by its own target: no abutment clusters (landing cores that stand close would be glued)
    base_clusters = SR.CP.TypeModel._clusters

    def _clusters(self):
        eps, SR.CP.EPS = SR.CP.EPS, 1e9
        try:
            base_clusters(self)
        finally:
            SR.CP.EPS = eps

    SR.CP.TypeModel._clusters = _clusters

    def edge_flips(M, cores, W, H, cfg, windows=None):
        t = M.t
        try:
            move, flip, recs = targets(t, links_of(M, state.get("conns")))
        except SystemExit as e:             # a SystemExit in a pool worker would hang the pool: record it per type
            raise ValueError(str(e))
        print("PVSIDE-TARGETS", M.name, recs, flush=True)
        pos = M.cbb[:, :2].copy()
        flips = {}
        for inst in set(move) | set(flip):
            i = M.idx[inst]
            k = M.cid[i]
            if len(M.CL[k]) != 1 or M.cfix[k]:
                raise SystemExit(f"{M.name}: {inst} is in a multi-core or fixed cluster")
            if inst in move:
                pos[k] = np.array(move[inst], float)
            flips[k] = dict(inst=inst, rel=flip.get(inst, "R0"))
        state["pos"] = pos
        state["hops"] = SR.ft_hops(t)
        state["flipped"] = {M.idx[n] for n in flip}
        return flips, None

    def one_pass(M, items, axis, W, H, cfg, partners, fixed_k, windows=None, fix_ft=False, grow=True):
        one_pass.relaxed = 0
        return state["pos"].copy(), (W if axis == "x" else H), [0.0] * len(items), []

    one_pass.relaxed = 0
    base_resite = SR.resite_under_cores

    def resite_under_cores(t, cfg):
        out = base_resite(t, cfg)
        return out + R0.rebalance(SR, t, state["hops"], float(cfg.get("reach_limit_um", 405.0)), rounds=40, span=480.0, step=8.64)

    SR.resite_under_cores = resite_under_cores
    base_ft = SR.add_ft_regs

    def add_ft_regs(M, t0, tnew, reach, add_max, *a, **k):
        # points under moved cores leave them BEFORE the ft register count is decided, so a re-site never leaves a hop over reach
        base_resite(tnew, dict(resite_margin_um=0.5))
        R0.rebalance(SR, tnew, state["hops"], float(reach), rounds=40, span=480.0, step=8.64)
        return base_ft(M, t0, tnew, reach, add_max, *a, **k)

    SR.add_ft_regs = add_ft_regs
    base_st = SR.add_station_regs

    def add_station_regs(M, tnew, idx, reach, add_max, *a, **k):
        # every station with a hop over reach gets registers, also one the move did not touch (the x stretch left face-to-face
        # forward legs with a single hop of ~1,450 um)
        src = landing_station_sources(tnew)
        over = [i for i, st in enumerate(tnew.get("internal_stations") or []) if st_hop(st) > 405.0 + 0.01]
        over += src
        return base_st(M, tnew, sorted(set(idx) | set(over)), reach, add_max, *a, **k)

    SR.add_station_regs = add_station_regs
    base_remap = SR.free_remap

    def free_remap(t0, tnew, M, WH0, WH1, cfg, repo):
        base_remap(t0, tnew, M, WH0, WH1, cfg, repo)
        # relay_sites is keyed by register name, so no walk sees it: a bank beside a moved core (landing receiver banks, relay
        # banks above a pair) keeps its offset to that core like every other free point; banks ON a core already rode with it
        f = free_map(SR._core_rects(t0), SR._core_rects(tnew), WH0, WH1, state.get("flipped", ()))
        R0_ = SR._core_rects(t0)
        base = t0.get("relay_sites") or {}
        for key, v in (tnew.get("relay_sites") or {}).items():
            if base.get(key) == v and not SR._inside(v, R0_):
                v[:2] = f(v[0], v[1])

    SR.free_remap = free_remap
    SR.make_free_map = lambda R0_, R1_, WH0, WH1: free_map(R0_, R1_, WH0, WH1, state.get("flipped", ()))
    SR.edge_flips = edge_flips
    SR.one_pass = one_pass
    SR.legalize_type = SR._legalize_type          # one pass: the targets are relative to the base type


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in")
    ap.add_argument("plan_out")
    ap.add_argument("event")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--types", help="default: every kv3_pv* type of the plan")
    ap.add_argument("--jobs", default="8")
    ap.add_argument("--bins-dir")
    ap.add_argument("--add-regs", default="12")
    ap.add_argument("--bind-rtl", help="rtl/ directory of the bind of record: adds stations on face-to-face pass-through outputs")
    ap.add_argument("--tap-base", help="landing-remap base plan (frame-shifted as normalize uses it): check every named tap has a successor")
    ap.add_argument("--tap-check-only", action="store_true", help="no row: check PLAN_IN against --tap-base, report to PLAN_OUT")
    ap.add_argument("--plan-dir", help="directory of the files referenced beside the plan (core_conns, pins files); default: PLAN_IN's")
    ap.add_argument("--selpipe", help="KV-PV SELPIPE qkd_pv16_vport_b.sv to install into the (private) --repo fork")
    ap.add_argument("--set", action="append", default=[], help="extra street_rule --set KEY=VALUE")
    ap.add_argument("--tools", help="die_plan tools directory holding street_rule.py (default: this file's directory)")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(a.tools or Path(__file__).resolve().parent)))
    sys.path.insert(1, str(Path(__file__).resolve().parent))
    import json
    if a.selpipe:
        print("PVSIDE selpipe file", selpipe_install(a.repo, a.selpipe), flush=True)
    import street_rule as SR
    install(SR, {})
    if a.plan_dir:
        a.plan_in = stage_plan(a.plan_in, a.plan_dir)
    raw = json.loads(Path(a.plan_in).read_text())
    types = a.types or ",".join(t for t in raw["partition_types"] if t.startswith("kv3_pv"))
    if a.tap_check_only:
        if not a.tap_base:
            raise SystemExit("--tap-check-only needs --tap-base")
        res = tap_check(a.tap_base, a.plan_in, a.types.split(",") if a.types else None)
        Path(a.plan_out).write_text(json.dumps(res, indent=1) + "\n")
        bad = sorted(n for n, v in res.items() if "error" in v)
        print("PVSIDE tap-follow", len(res), "types checked,", len(bad), "failed", bad, flush=True)
        return 1 if bad else 0
    require_inputs(a.plan_in, raw, types.split(","), a.repo, a.bind_rtl)
    filled = fill_windows(raw, types.split(","))
    plan_filled = str(Path(a.plan_in).resolve()) + ".filled.json"
    Path(plan_filled).write_text(json.dumps(raw))
    cmd = ["legalize", plan_filled, "--types", types, "--die", "qwen_kvsys", "--repo", a.repo, "--out-plan", a.plan_out,
           "--event", a.event, "--out", a.event + ".rows.json", "--rs-halving", "off", "--jobs", a.jobs,
           "--set", "rounds=1", "--set", "attempts=1", "--set", "face_passes=0", "--set", "resite_under=1",
           "--set", "add_regs=" + a.add_regs,
           "--bins-dir", a.bins_dir or str(Path(a.plan_out).resolve().parent / "street_rule_bins")]
    for kv in a.set:
        cmd += ["--set", kv]
    rc = SR.main(cmd)
    Q = json.loads(Path(a.plan_out).read_text())
    for n, k, key, had in filled:
        f = Q["partition_types"][n]["ft_slots"][k]
        if had:
            f[key] = None
        else:
            f.pop(key, None)
    Path(a.plan_out).write_text(json.dumps(Q, indent=1) + "\n")
    finish(a.plan_in, a.plan_out, a.event, types.split(","), a.repo, a.bind_rtl)
    if a.tap_base:
        applied = [r["type"] for r in json.loads(Path(a.event).read_text())["rows"] if r.get("applied")]
        bad = [n for n, v in tap_check(a.tap_base, a.plan_out, applied).items() if "error" in v]
        if bad:
            raise SystemExit(f"PVSIDE tap-follow check failed: {bad}")
    return rc


def clear_ft_cells(t):
    """every explicit ft bit-site CELL (not only its origin) stands off every hard core: the whole stage (its cells and register)
    moves out by the smallest step on the site grid.  -> stages moved"""
    W, H = t["outline_um"]
    boxes = physical_boxes(t)
    moved = 0
    for f in t.get("ft_slots") or []:
        sites = f.get("bit_sites_um") or []
        if not sites or not isinstance(sites[0], list) or not sites[0] or not isinstance(sites[0][0], list):
            for r in (f.get("regs_um") or [])[1:]:                 # register points of a slot without explicit cells
                hit = [b for b in boxes if b[0] - 0.5 < r[0] < b[2] + 0.5 and b[1] - 0.5 < r[1] < b[3] + 0.5]
                if hit:
                    a, b, c, d = hit[0]
                    opts = sorted([(r[0] - a, a - 1.08, r[1]), (c - r[0], c + 1.08, r[1]), (r[1] - b, r[0], b - 1.08), (d - r[1], r[0], d + 1.08)])
                    q = next(((x, y) for _d, x, y in opts if 0 <= x <= W and 0 <= y <= H
                              and not any(e[0] < x < e[2] and e[1] < y < e[3] for e in boxes)), None)
                    if q:
                        r[0], r[1] = round(q[0], 4), round(q[1], 4)
                        moved += 1
            continue
        cw, ch = (f.get("bit_site_cell_um") or [1.404, 0.27])[:2]
        regs = f.get("regs_um") or []
        off = len(regs) - len(sites)
        for j, st in enumerate(sites):
            def bad(dx, dy):
                for q in st:
                    r = (q[0] + dx, q[1] + dy, q[0] + dx + cw, q[1] + dy + ch)
                    if r[0] < 0 or r[1] < 0 or r[2] > W or r[3] > H or any(_hit(r, b) for b in boxes):
                        return True
                return False
            if not bad(0, 0):
                continue
            x0, y0 = min(q[0] for q in st), min(q[1] for q in st)
            x1, y1 = max(q[0] for q in st) + cw, max(q[1] for q in st) + ch
            cands = []
            for a, b, c, d in boxes:
                for dx, dy in ((a - x1 - 1.08, 0), (c - x0 + 1.08, 0), (0, b - y1 - 0.54), (0, d - y0 + 0.54)):
                    cands.append((round(dx / 0.054) * 0.054, round(dy / 0.27) * 0.27))
            ok = [(abs(dx) + abs(dy), dx, dy) for dx, dy in cands if not bad(dx, dy)]
            if not ok:
                continue
            _d, dx, dy = min(ok)
            for q in st:
                q[0], q[1] = round(q[0] + dx, 4), round(q[1] + dy, 4)
            if 0 <= j + off < len(regs):
                regs[j + off][0], regs[j + off][1] = round(regs[j + off][0] + dx, 4), round(regs[j + off][1] + dy, 4)
            moved += 1
    return moved


def physical_boxes(t):
    """hard core boxes as placed: the plan box plus the box shifted by the master's track offset"""
    out = []
    for h in t["hard_cores"]:
        a, b, c, d = _box(h)
        tx, ty = (h.get("track_offset_um") or [0.0, 0.0])[:2]
        tx, ty = abs(float(tx)), abs(float(ty))
        out.append((a - tx, b - ty, c + tx, d + ty))
    return out


def legal_local_taps(t):
    """a local reset tap the re-arrangement left on / at a core goes to the nearest site the reset tree accepts.  -> n moved"""
    taps = (t.get("reset") or {}).get("local_taps_um") or []
    if not taps:
        return 0
    import reset_leg_plan as RLP
    n = 0
    for p in taps:
        q = RLP.legal_tap(t, p)
        if q != [round(float(p[0]), 3), round(float(p[1]), 3)]:
            p[0], p[1] = q
            n += 1
    return n


def trim_ft_hops(t, reach=404.0, slack=12.0):
    """ft register hops left a few um over reach by the cell clearing / snapping: the later register (and its cells) steps back
    toward the earlier one by the excess.  -> stages moved"""
    boxes = physical_boxes(t)
    n = 0
    for f in t.get("ft_slots") or []:
        regs = [r for r in f.get("regs_um") or [] if isinstance(r, list)]
        sites = f.get("bit_sites_um") or []
        off = len(regs) - len(sites)
        for i in range(len(regs) - 1):
            a, b = regs[i], regs[i + 1]
            over = abs(a[0] - b[0]) + abs(a[1] - b[1]) - reach
            if not 0 < over <= slack:
                continue
            ax = 0 if abs(a[0] - b[0]) >= abs(a[1] - b[1]) else 1
            step = (0.054, 0.27)[ax]
            d = math.ceil((over + 0.01) / step) * step * (1 if a[ax] > b[ax] else -1)
            row = sites[i + 1 - off] if sites and 0 <= i + 1 - off < len(sites) else []
            pts = [b] + [q for q in row if isinstance(q, list)]
            if any(e[0] - 1.5 < q[ax] + d < e[2] and e[1] < q[1 - ax] < e[3] if ax == 0 else
                   e[1] - 0.3 < q[ax] + d < e[3] and e[0] < q[1 - ax] < e[2] for q in pts for e in boxes):
                continue
            for q in pts:
                q[ax] = round(q[ax] + d, 4)
            n += 1
    return n


SITE_X, ROW_Y, GRID0 = 0.054, 0.27, 4.32


def snap_ft_sites(t):
    """every explicit ft bit site on the block's row / site grid (core origin 4.32), cells not overlapping each other and off the
    cores.  -> (sites moved, sites total)"""
    boxes = physical_boxes(t)
    rows, pts = {}, []
    for f in t.get("ft_slots") or []:
        cw = (f.get("bit_site_cell_um") or [1.404, 0.27])[0]
        for st in f.get("bit_sites_um") or []:
            for q in (st if st and isinstance(st[0], list) else [st] if st else []):
                pts.append((q, cw))

    def idx(q):
        return (q[0] - GRID0) / SITE_X, (q[1] - GRID0) / ROW_Y

    def legal(i, j, cw):
        x, y = GRID0 + i * SITE_X, GRID0 + j * ROW_Y
        if any(a < x + cw - 1e-6 and x < c - 1e-6 and b < y + ROW_Y - 1e-6 and y < d - 1e-6 for a, b, c, d in boxes):
            return False
        n = int(math.ceil(cw / SITE_X - 1e-6))
        return all(i + n <= u or u + m <= i for u, m in rows.get(j, ()))

    def take(i, j, cw):
        rows.setdefault(j, []).append((i, int(math.ceil(cw / SITE_X - 1e-6))))
    off = []
    for q, cw in pts:                                   # sites already on the grid keep their place
        i, j = idx(q)
        if abs(i - round(i)) < 1e-3 and abs(j - round(j)) < 1e-3:
            take(round(i), round(j), cw)
        else:
            off.append((q, cw))
    for q, cw in off:
        i0, j0 = (round(v) for v in idx(q))
        for dj, di in sorted(((dj, di) for dj in range(-6, 7) for di in range(-60, 61)),
                             key=lambda v: (abs(v[0]) * ROW_Y + abs(v[1]) * SITE_X, v)):
            if legal(i0 + di, j0 + dj, cw):
                break
        else:
            di = dj = 0
        take(i0 + di, j0 + dj, cw)
        q[0], q[1] = round(GRID0 + (i0 + di) * SITE_X, 4), round(GRID0 + (j0 + dj) * ROW_Y, 4)
    return len(off), len(pts)


def pinface_bands(t, depth=20.0, density=35):
    """kit input: partial placement blockage bands in front of every pair / join pin face, carved around the soft landing bands
    (a kit refuses a landing band under a blockage).  -> [[x0, y0, x1, y1, density pct]]"""
    lands = [b["rect_um"] for b in ((((t.get("clock") or {}).get("landing_contract") or {}).get("bands")) or {}).values()
             if b.get("rect_um")]
    raw = []
    for h in t["hard_cores"]:
        a, b, c, d = _box(h)
        if h.get("module") == "kv3_pv_pair":
            raw.append((a, d, c, d + depth) if pin_faces(h, h.get("orient", "R0")) == "N" else (a, b - depth, c, b))
        elif "pv_join" in h.get("module", ""):
            raw += [(a, d, c, d + depth), (a, b - depth, c, b), (a - depth, b, a, d), (c, b, c + depth, d)]
    out = []
    for a, b, c, d in raw:
        x = a
        for u, v in sorted((r[0] - 1.0, r[2] + 1.0) for r in lands if r[0] < c and a < r[2] and r[1] < d and b < r[3]):
            if u > x:
                out.append((x, b, min(u, c), d))
            x = max(x, v)
        if x < c:
            out.append((x, b, c, d))
    return [[round(v, 3) for v in r] + [density] for r in out if r[2] - r[0] > 2.0]


def restore_collector_pins(t0, t1):
    """the collector pins (cland_*) are die infrastructure endpoints at fixed die positions: they keep the base position unless a
    core now stands there"""
    lc0 = ((t0.get("clock") or {}).get("landing_contract") or {}).get("pins") or []
    lc1 = ((t1.get("clock") or {}).get("landing_contract") or {}).get("pins") or []
    by = {p["name"]: p for p in lc0}
    boxes = _core_boxes(t1)
    n = 0
    for p in lc1:
        b = by.get(p["name"])
        if p["name"].startswith("cland_") and b and p["xy_um"] != b["xy_um"] \
                and not any(r[0] - 0.5 < b["xy_um"][0] < r[2] + 0.5 and r[1] - 0.5 < b["xy_um"][1] < r[3] + 0.5 for r in boxes):
            p["xy_um"] = list(b["xy_um"])
            n += 1
    return n


def fill_windows(raw, types):
    """ft slots without an in / out window would be measured from the face CENTRE: give them the coordinate of their own first /
    last register while the row runs.  -> [(type, slot index, key, key was present)] to clear again"""
    filled = []
    for n in types:
        for k, f in enumerate(raw["partition_types"][n].get("ft_slots") or []):
            regs = [r for r in f.get("regs_um") or [] if isinstance(r, list)]
            if not regs:
                continue
            for key, face, reg in (("in_window_um", f.get("in_face", "W"), regs[0]), ("out_window_um", f.get("out_face", "E"), regs[-1])):
                if f.get(key) is None:
                    v = reg[0] if face in ("N", "S") else reg[1]
                    filled.append((n, k, key, key in f))
                    f[key] = [round(v - 0.5, 4), round(v + 0.5, 4)]
    return filled


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest() if Path(p).is_file() else None


def selpipe_install(repo, dropin):
    """put KV-PV's SELPIPE vport file into a PRIVATE fork: only over the bind tree's own version, never through a symlinked
    directory, and never by writing into a hardlinked file (unlink first)"""
    tgt = Path(repo).resolve() / VPORT
    if _sha(dropin) != VPORT_PIPE_SHA:
        raise SystemExit(f"selpipe: {dropin} is not the KV-PV drop-in")
    if _sha(tgt) == VPORT_PIPE_SHA:
        return "already"
    if tgt.resolve() != tgt or tgt.parent.resolve() != tgt.parent:
        raise SystemExit(f"selpipe: {tgt} is reached through a symlink (not a private fork): refused")
    if _sha(tgt) != VPORT_BASE_SHA:
        raise SystemExit(f"selpipe: {tgt} is not the bind tree version: refused")
    data = Path(dropin).read_bytes()
    tgt.unlink()
    tgt.write_bytes(data)
    if _sha(tgt) != VPORT_PIPE_SHA:
        raise SystemExit("selpipe: sha after copy differs")
    return "installed"


def _fixed_cells(t):
    """small boxes of the plan-fixed registers (ft bit sites, station and relay seats): a die site must not be moved onto one"""
    out = []

    def add(q):
        out.append((q[0] - 0.054, q[1] - 0.02, q[0] + 1.404, q[1] + 0.25))
    for f in t.get("ft_slots") or []:
        for st in f.get("bit_sites_um") or []:
            for q in (st if st and isinstance(st[0], list) else [st] if st else []):
                add(q)
    for q in (t.get("relay_sites") or {}).values():
        add(q)
    for s in t.get("internal_stations") or []:
        for q in s.get("regs_um") or []:
            add(q)
    return out


def die_sites(t):
    """[(label, rect getter, mover)] of the die-level spots reserved inside a type: clock.die_islands_um rects and
    clock.reserved_sites_um rows (their stack_um windows move rigidly with them)"""
    ck = t.get("clock") or {}
    out = []
    for i, r in enumerate(ck.get("die_islands_um") or []):
        out.append(("die_island %d" % i, r, None))
    for i, row in enumerate(ck.get("reserved_sites_um") or []):
        out.append(("reserved %d %s" % (i, row.get("kind")), row["rect_um"], row))
    return out


def reseat_die_sites(t0, t1, boxes=None, margin=1.08):
    """the die spots keep their die position (base t0, i.e. after the die x map; they do not ride with a moved core).  One that the
    new floorplan puts under a hard macro moves to the nearest free place, in whole sites / rows, off every macro, the other die
    spots, the soft landing bands and the plan-fixed registers.  -> [(label, from, to)]; raises if one stays under a macro"""
    boxes = [tuple(b) for b in (boxes if boxes is not None else physical_boxes(t1))]
    W, H = t1["outline_um"]
    c0, c1 = t0.get("clock") or {}, t1.get("clock") or {}
    for key in ("die_islands_um", "reserved_sites_um"):
        if c0.get(key):
            c1[key] = copy.deepcopy(c0[key])
    sites = die_sites(t1)
    grown = [(a - margin, b - margin, c + margin, d + margin) for a, b, c, d in boxes]
    bands = [tuple(b["rect_um"]) for b in ((((c1.get("landing_contract") or {}).get("bands")) or {}).values())
             if isinstance(b, dict) and b.get("rect_um") and not b.get("hard_core")]
    cells = _fixed_cells(t1)
    moves = []
    for label, r, row in sites:
        if not any(_hit(r, b) for b in boxes):
            continue
        w, h = r[2] - r[0], r[3] - r[1]
        others = [tuple(q) for _l, q, _x in sites if q is not r]
        cands = []
        for a, b, c, d in grown:                       # flush against each side of each macro
            cands += [(a - w, r[1]), (c, r[1]), (r[0], b - h), (r[0], d), (a - w, b), (c, b), (a - w, d - h), (c, d - h),
                      (a, b - h), (a, d), (c - w, b - h), (c - w, d)]
        cands += [(r[0] + i * 4.32, r[1] + j * 2.16) for i in range(-60, 61) for j in range(-60, 61)]
        snapped = []
        for x, y in cands:
            dx, dy = x - r[0], y - r[1]
            dx = math.copysign(math.ceil(abs(dx) / SITE_X - 1e-6) * SITE_X, dx)
            dy = math.copysign(math.ceil(abs(dy) / ROW_Y - 1e-6) * ROW_Y, dy)
            snapped.append((abs(dx) + abs(dy), dx, dy))
        found = None
        for avoid in (grown + others + bands + cells, grown + others, grown):
            for _d, dx, dy in sorted(snapped):
                q = (r[0] + dx, r[1] + dy, r[2] + dx, r[3] + dy)
                if q[0] >= 0 and q[1] >= 0 and q[2] <= W and q[3] <= H and not any(_hit(q, o) for o in avoid):
                    found = (dx, dy)
                    break
            if found:
                break
        if not found:
            continue
        dx, dy = found
        old = [round(v, 4) for v in r]
        r[:] = [round(r[0] + dx, 4), round(r[1] + dy, 4), round(r[2] + dx, 4), round(r[3] + dy, 4)]
        if row is not None and row.get("stack_um"):
            row["stack_um"] = [[round(q[0] + dx, 4), round(q[1] + dy, 4), round(q[2] + dx, 4), round(q[3] + dy, 4)]
                               for q in row["stack_um"]]
        moves.append((label, old, list(r)))
    left = [label for label, r, _x in sites if any(_hit(r, b) for b in boxes)]
    if left:
        raise SystemExit("die sites still under a macro: %s" % left[:5])
    return moves


def die_obstacles(t, placement):
    """every macro body a die spot must stay off: the placement boxes (track offsets applied) AND the plan boxes of the hard cores
    and contents (the gate's spot check reads those)"""
    out = [tuple(b) for b in placement]
    for key in ("hard_cores", "contents"):
        for c in t.get(key) or []:
            if c.get("origin_um") and c.get("outline_um"):
                out.append(_box(c))
    return out


def require_inputs(plan_in, raw, types, repo, bind_rtl=None):
    """KV-AREA-SYSIO audit 12-08: without the files beside the plan the pipeline fell back silently (rc 0, a different result:
    v12e 2,199 chains / 7,846 regs in a bare dir against 2,203 / 7,931 in plan_of_record).  Fail and list every missing input."""
    here, repo = Path(plan_in).resolve().parent, Path(repo).resolve()
    miss = set()
    if not any((here / n).is_file() for n in ("core_conns.json", "core_conns.json.gz")):
        miss.add(f"core_conns.json[.gz] beside the plan ({here})")
    for tn in types:
        t = raw["partition_types"].get(tn) or {}
        for h in t.get("hard_cores") or []:
            if h.get("pins_file") and not (here / h["pins_file"]).is_file():
                miss.add(f"pins_file beside the plan: {h['pins_file']}")
            if h.get("lef") and not any((d / h["lef"]).is_file() for d in (repo, here)):
                miss.add(f"lef under --repo: {h['lef']}")
        bins = (t.get("clock") or {}).get("sink_bins_file")
        if bins and not any((d / bins).is_file() for d in (repo, here)):
            miss.add(f"sink_bins_file: {bins}")
    if bind_rtl and not Path(bind_rtl).is_dir():
        miss.add(f"--bind-rtl directory: {bind_rtl}")
    if miss:
        raise SystemExit(f"PVSIDE: {len(miss)} input(s) missing, refusing to run (put the plan in plan_of_record):\n  "
                         + "\n  ".join(sorted(miss)))


def stage_plan(plan_in, plan_dir):
    """--plan-dir: the directory that holds the files referenced beside the plan.  The pipeline resolves them from the plan's own
    directory, so a plan that lies elsewhere (a gate's work/) is copied there under a name made from its path; -> the path to read"""
    import hashlib
    import shutil
    src, d = Path(plan_in).resolve(), Path(plan_dir).resolve()
    if not d.is_dir():
        raise SystemExit(f"PVSIDE: --plan-dir {d} is not a directory")
    if src.parent == d:
        return str(src)
    out = d / ("pvside_in_%s_%s" % (hashlib.sha256(str(src).encode()).hexdigest()[:10], src.name))
    shutil.copyfile(src, out)
    return str(out)


def declare_tap_follow(t0, t1):
    """the declared image of a tap named by its old site: when this row moved cores of the type, the tap references (forwarded-clock
    source_clock_tap etc., any key) follow the cores their sinks stand on (landing_remap.follow_core_moves).  -> True when set"""
    old = {h["inst"]: (list(h["origin_um"]), h.get("orient", "R0")) for h in t0.get("hard_cores") or []}
    moved = any(h["inst"] in old and old[h["inst"]] != (list(h["origin_um"]), h.get("orient", "R0")) for h in t1.get("hard_cores") or [])
    if moved and t1.get("clock") is not None:
        t1["clock"]["tap_follow_cores"] = True
        return True
    return False


def tap_follow_check(LM, tn, t_base, t_new, g_base, g_new, taps_xy=None):
    """self-check on a copy: every tap reference of the type resolves by a stated rule (landing_remap.follow_remap); raises on a
    reference that only a nearest-site match would resolve, and when the type names taps but declares no image (no tap_follow_cores).
    -> dict(names, exports, over_reach)"""
    import copy
    ck = t_new.get("clock") or {}
    if not LM.tap_refs(t_new) or ck.get("tap_mode") != "density":
        return dict(names=0, exports=0, over_reach=0)
    t = copy.deepcopy(t_new)
    if not ck.get("tap_follow_cores"):
        old = {h["inst"]: list(h["origin_um"]) for h in t_base.get("hard_cores") or []}
        if any(old.get(h["inst"], list(h["origin_um"])) != list(h["origin_um"]) for h in t_new.get("hard_cores") or []):
            raise LM.RemapError(f"{tn}: cores moved and tap references have no declared image (clock.tap_follow_cores)")
    names = len({c[k] for c, k in LM.other_refs(t)})
    _rows, exports = LM.follow_remap(tn, t_base, t, g_base, g_new, taps_xy)
    return dict(names=names, exports=len(exports), over_reach=sum(1 for r in exports if r["hop_um"] > 300.0))


def tap_check(base_path, plan_path, types=None):
    """tap_follow_check over every kv3_pv* type of a plan (or `types`) against the landing-remap base; -> {type: result or error}"""
    import json
    import frame_shift as FS
    import landing_remap as LM
    import schema as SC
    Q = json.loads(Path(plan_path).read_text())
    B = FS.shifted_base(json.loads(Path(base_path).read_text()), Q, str(Path(base_path).resolve()))
    here = Path(plan_path).resolve().parent / "die_plan.json"
    PB, PQ = SC.Plan(B, here), SC.Plan(Q, here)
    out = {}
    for n in types or [t for t in Q["partition_types"] if t.startswith("kv3_pv")]:
        if n not in B["partition_types"] or not LM.tap_refs(Q["partition_types"][n]):
            continue
        try:
            at = LM.export_taps(PQ, n) if LM.export_pins(Q["partition_types"][n]) else None
            out[n] = tap_follow_check(LM, n, B["partition_types"][n], Q["partition_types"][n], LM.tap_groups(PB, n), LM.tap_groups(PQ, n), at)
        except LM.RemapError as e:
            out[n] = dict(error=str(e)[:300])
        print("PVSIDE tap-follow", n, out[n], flush=True)
    return out


def finish(plan_in, plan_out, event, types, repo, bind_rtl=None):
    """after the legalize pipeline: die clock islands / reserved die sites stay at their die positions unless a macro now stands
    there (count under a macro must be 0), and the per-type audit is written beside the event record"""
    import json
    import schema as SC
    import street_rule as SR
    P = json.loads(Path(plan_in).read_text())
    Q = json.loads(Path(plan_out).read_text())
    ev = json.loads(Path(event).read_text())
    applied = [r["type"] for r in ev["rows"] if r.get("applied")]
    rep = {}
    for n in applied:
        t0, t1 = P["partition_types"][n], Q["partition_types"][n]
        W, H = t1["outline_um"]
        defs = t1.get("verilog_defines") or []
        selpipe = "OT_PV_VPORT_SELREP32" in defs and _sha(Path(repo) / VPORT) == VPORT_PIPE_SHA
        if selpipe and "OT_PV_VPORT_SELPIPE" not in defs:    # only when the source tree of this plan implements it
            t1["verilog_defines"] = defs + ["OT_PV_VPORT_SELPIPE"]
        pins_kept = restore_collector_pins(t0, t1)
        cells_moved = clear_ft_cells(t1)
        legal_local_taps(t1)
        trim_ft_hops(t1)
        snapped = snap_ft_sites(t1)
        from placement_obstacles import placement_boxes
        die_moves = reseat_die_sites(t0, t1, die_obstacles(t1, [[float(v) for v in b] for b in placement_boxes(t1).values()]))
        added_pt = []
        if bind_rtl:
            sv = next((p for p in (Path(bind_rtl) / (n + "_part.sv"), Path(bind_rtl) / (n + ".sv")) if p.is_file()), None)
            if sv is None:
                raise SystemExit(f"--bind-rtl: no bound module file for {n} in {bind_rtl}")
            wins = die_port_windows(SR, Q, Path(plan_in).resolve(), n)
            if not wins:
                raise SystemExit(f"--bind-rtl: no die pin windows for {n}")
            added_pt = passthrough_stations(t1, wins, passthrough_outputs(sv.read_text()))
        try:
            grid = SC.tap_grid(SC.Plan(Q, Path(plan_in).resolve()), n)
            taps = [[v[1], v[2]] for v in grid]
        except Exception as e:  # noqa: BLE001
            taps = None
            rep.setdefault("_tap_grid_errors", {})[n] = str(e)[:300]
        au = audit(t0, t1, taps)
        au["tap_follow_cores"] = declare_tap_follow(t0, t1)
        au["collector_pins_kept"], au["ft_stages_cleared"] = pins_kept, cells_moved
        au["selpipe_define"] = bool(selpipe)
        au["ft_sites_snapped"], au["ft_sites"] = snapped
        au["pinface_bands_um"] = pinface_bands(t1)
        au["passthrough_station_rows"] = added_pt
        au["die_sites"] = dict(total=len(die_sites(t1)), moved_off_macro=len(die_moves), under_macro=0, moves=die_moves)
        rep[n] = au
    Path(plan_out).write_text(json.dumps(Q, indent=1) + "\n")
    Path(event + ".pvside.json").write_text(json.dumps(rep, indent=1) + "\n")
    for n, au in rep.items():
        if not n.startswith("_"):
            print("PVSIDE", n, json.dumps({k: v for k, v in au.items() if k not in ("pinface_bands_um", "die_sites")}), "die_sites_moved", au["die_sites"]["moved_off_macro"])


if __name__ == "__main__":
    sys.exit(main())
