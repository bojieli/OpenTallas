#!/usr/bin/env python3
"""LEAF-FTSTRIP 12-05 (COORD order, FABLE-STRATEGY C2 / FABLE-PD-S81 S4): feed-through registers in a core-free PERIMETER BAND.

Why: a leaf type whose ft bundles (t60 45,514 GRT overflow, t72 7,806 bits) cross the macro field puts its ft registers in the
narrow channels between cores and the die pin faces (t60: a 17-um strip beside ve_m / the W face; a lane court alone only moves
45,514 -> 13,798).  This option routes every ft bundle AROUND the cores: the bundle leaves its in pin, runs inward to a rail inside a
band along the leaf outline that holds no core, follows the rail (shorter way round the ring) and leaves at the out pin.  The k-1
internal stations sit on the rail at equal arc, each as a bit block across the band depth (bit order kept).  The leaf keeps its ft
pins on the same faces at the same windows, so the neighbour abuts unchanged; stations, cycles and RTL are unchanged (positions only).

Form:   partition_types.<t>.ft_band = {"width_um": 40, "sides": "WSEN", "slots": null | ["ft0", ..], "reach_um": 403 (hop budget; default 405 x .98 - 2)}   (default: key absent = off)
  * band side usable only when the core-free depth on that side (min core edge distance, incl. KEEPOFF) >= width + 2 x margin;
  * rail = ring inset margin + width/2 inside the outline over the usable sides (a ring leg is a usable side's run);
  * a slot is re-sited only when its in / out face sides are usable, a ring route exists on usable sides and every hop <= the reach
    budget (ft_spread: 405 x .98 - 2); otherwise the slot keeps its plan / spread form and the ledger says why (never a gen error).
Generator hook: gen_phys.py after ft_spread (default off).  Plan tool:  ft_band.py grow PLAN OUT --types RE --width UM [--sides WSEN]
  grows the outline by whole 8.64-um steps where a side lacks core-free depth (leaf_grow cuts at the core edge, pins stay) and writes ft_band.
"""
import argparse, json, math, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
if not (HERE / "schema.py").exists():      # run as a row script from outside the tree: the launch tree's tools
    HERE = Path.cwd() / "tools/die_plan"
for _p in (str(HERE), str(HERE.parents[1])):
    if _p not in sys.path:
        sys.path.insert(0, _p)

CELL = (1.404, .27)
KEEPOFF = 2.0
MARGIN = 4.32
STEP = 8.64
SIDES = "WSEN"
REACH = 405.0 * .98 - 2.0
RADIUS_SCALE = [1.0]          # allow_long_hops rows search station sites up to width x scale + 10 um (LEAF-REG2 12-06: t32 'only 0 legal sites within 110 um')


def boxes_of(t):
    import schema as S
    return list(S.placed_macro_boxes(t, halo=KEEPOFF).values())


def free_depth(t, boxes=None):
    """core-free depth per side (um): distance from the outline to the nearest macro keep-off box edge."""
    w, h = map(float, t["outline_um"])
    bx = boxes_of(t) if boxes is None else boxes
    if not bx:
        return dict(W=w, E=w, S=h, N=h)
    return dict(W=min(b[0] for b in bx), E=w - max(b[2] for b in bx), S=min(b[1] for b in bx), N=h - max(b[3] for b in bx))


def usable_sides(t, width, sides=SIDES, boxes=None):
    fd = free_depth(t, boxes)
    return "".join(s for s in SIDES if s in sides and fd[s] >= width + 2 * MARGIN - 1e-6)


def ring(w, h, d, use):
    """rail corners (clockwise from SW) and the leg list [(side, p0, p1)] of the inset ring, only usable-side legs kept."""
    c = [np.array(p, float) for p in ((d, d), (d, h - d), (w - d, h - d), (w - d, d))]   # SW, NW, NE, SE
    legs = dict(W=(c[0], c[1]), N=(c[1], c[2]), E=(c[2], c[3]), S=(c[3], c[0]))
    return {s: legs[s] for s in use}


def _face_pt(face, p, w, h, d):
    """point of the rail ring reached from pin p by the perpendicular inward leg."""
    x, y = p
    return {"W": (d, y), "E": (w - d, y), "S": (x, d), "N": (x, h - d)}[face]


def _clamp_to_leg(face, q, w, h, d):
    q = list(q)
    q[0] = min(max(q[0], d), w - d)
    q[1] = min(max(q[1], d), h - d)
    return np.array(q, float)


def _walk(corners_cw, i, j, step):
    """ring corner indices from i to j walking step (+1 cw / -1 ccw)"""
    out = [i]
    while out[-1] != j:
        out.append((out[-1] + step) % 4)
    return out


# ring corners: 0 SW 1 NW 2 NE 3 SE; side between corner k and k+1 (cw): 0 W, 1 N, 2 E, 3 S
_SIDE_OF_EDGE = ["W", "N", "E", "S"]
_CORNER_AFTER_FACE = dict(W=(0, 1), N=(1, 2), E=(2, 3), S=(3, 0))   # corners of the rail leg beside a face


def _entry(face, p, w, h, d, use):
    """(effective ring side, [points pin -> ring entry]).  A face whose band is unusable enters at the nearest usable adjacent
    side's rail corner: the bundle first runs along the face margin, then onto the rail (L route, no core crossed)."""
    p = np.asarray(p, float)
    if face in use:
        return face, [p, np.array(_face_pt(face, p, w, h, d))]
    best = None
    for s in use:
        if (s in "NS") == (face in "NS"):
            continue
        e = np.array({"W": (d, min(max(p[1], d), h - d)), "E": (w - d, min(max(p[1], d), h - d)),
                      "S": (min(max(p[0], d), w - d), d), "N": (min(max(p[0], d), w - d), h - d)}[s])
        elbow = np.array((p[0], e[1]) if face in "WE" else (e[0], p[1]))
        dist = float(np.abs(elbow - p).sum() + np.abs(e - elbow).sum())
        if best is None or dist < best[0]:
            best = (dist, s, [p, elbow, e])
    return (None, None) if best is None else (best[1], best[2])


def route(fin, fout, ca, cb, w, h, d, use):
    """centre polyline pin(in) -> rail -> ring -> rail -> pin(out) over usable sides; shorter ring direction, or None."""
    if not use:
        return None
    si, pin_in = _entry(fin, ca, w, h, d, use)
    so, pin_out = _entry(fout, cb, w, h, d, use)
    if si is None or so is None:
        return None
    corners = [np.array(c, float) for c in ((d, d), (d, h - d), (w - d, h - d), (w - d, d))]
    cand = []
    if si == so:
        cand.append(pin_in + pin_out[::-1])
    else:
        fi, fo = _SIDE_OF_EDGE.index(si), _SIDE_OF_EDGE.index(so)
        for step in (1, -1):
            edges, k = [fi], fi
            while k != fo:
                k = (k + step) % 4
                edges.append(k)
            if any(_SIDE_OF_EDGE[e] not in use for e in edges):
                continue
            mid = [corners[(a_ + 1) % 4] if step == 1 else corners[a_] for a_, b_ in zip(edges, edges[1:])]
            cand.append(pin_in + mid + pin_out[::-1])
    best = None
    for pts in cand:
        L = sum(float(np.abs(b_ - a_).sum()) for a_, b_ in zip(pts, pts[1:]))
        if best is None or L < best[0]:
            best = (L, pts)
    return None if best is None else best[1]


def _at(path, s):
    acc = 0.0
    for a, b in zip(path, path[1:]):
        L = float(np.abs(b - a).sum())
        if s <= acc + L or b is path[-1]:
            f = 0.0 if L < 1e-9 else min(max((s - acc) / L, 0.0), 1.0)
            dvec = (b - a) / max(L, 1e-9)
            return a + (b - a) * f, dvec
        acc += L
    return path[-1], np.zeros(2)


def _band_slot(slot, a, b, w, h, width, use, alloc, budget=REACH):
    """-> (sites [(k-1) x (n x 2) cell centres], ledger).  sites None + ledger.reason when the slot cannot be banded."""
    k = int(slot.get("stations", 1))
    d = MARGIN + width / 2.0
    ca, cb = a.mean(axis=0), b.mean(axis=0)
    path = route(slot.get("in_face", "W"), slot.get("out_face", "E"), ca, cb, w, h, d, use)
    if path is None:
        return None, dict(form="kept", reason="no ring route on usable sides %s" % use)
    L = sum(float(np.abs(q - p).sum()) for p, q in zip(path, path[1:]))
    nb = len(a)
    base = set(alloc.used)
    order = np.arange(nb)

    def place(fr):
        alloc.used = set(base)
        sites = []
        for f in fr:
            c, dv = _at(path, L * f)
            depth = np.array([abs(dv[1]), abs(dv[0])])
            if depth.sum() < 1e-9:
                depth = np.array([1.0, 0.0])
            frac = (np.arange(nb) / max(nb - 1, 1) - .5) * (width - 2.0)
            tgt = c[None] + frac[:, None] * depth[None]
            out = np.zeros((nb, 2))
            for bi in order:
                p, _ = alloc.allocate(tgt[bi], 1, max_radius_um=width * RADIUS_SCALE[0] + 10.0)
                out[bi] = p[0]
            sites.append(out)
        chain = [a] + sites + [b]
        return sites, [float(np.abs(q - p).sum(axis=1).max()) for p, q in zip(chain, chain[1:])]
    fr = [j / k for j in range(1, k)]
    try:
        sites, hops = place(fr)
        # the end hops carry the bundle's lateral spread: slide the stations so every hop is equal (ratio hop / arc), a few rounds
        for _ in range(6):
            if max(hops) <= budget + 1e-6:
                break
            arcs = np.diff([0.0] + fr + [1.0]) * L
            r = np.array(hops) / np.maximum(arcs, 1.0)
            new = 1.0 / r
            new = new / new.sum()
            fr = list(np.cumsum(new)[:-1])
            sites, hops = place(fr)
    except ValueError as ex:
        alloc.used = base
        return None, dict(form="kept", reason="station: %s" % (ex,))
    led = dict(form="band", len_um=round(L, 1), need_stations=int(math.ceil(L / max(budget - 20.0, 1.0))), hops_um=[round(x, 1) for x in hops], budget_um=round(budget, 1),
               path=[[round(float(v), 2) for v in p] for p in path])
    if max(hops) > budget + 1e-6:
        alloc.used = base
        led.update(form="kept", reason="hop %.1f um > budget %.1f" % (max(hops), budget))
        return None, led
    return sites, led


def band_slot(slot, a, b, w, h, width, use, alloc, budget=REACH, add_stations=False, max_stations=60):
    """_band_slot; add_stations (LEAF-REG2 12-06, COORD: hop budget advisory, latency last): a slot whose hops exceed the budget gets one more
    station (+1 cycle each, reported as added_stations in the ledger) until every hop fits or max_stations is reached."""
    k0 = int(slot.get("stations", 1))
    sites, led = _band_slot(slot, a, b, w, h, width, use, alloc, budget)
    if sites is not None or not add_stations or not str(led.get("reason", "")).startswith("hop "):
        return sites, led
    k = max(k0 + 1, int(led.get("need_stations", k0 + 1)))
    while k <= max_stations:
        sites, led = _band_slot(dict(slot, stations=k), a, b, w, h, width, use, alloc, budget)
        if sites is not None:
            led.update(stations_used=k, added_stations=k - k0)
            return sites, led
        if not str(led.get("reason", "")).startswith("hop "):
            return None, led
        k += 1
    return None, led


def reserved_rects(t):
    """(x0, y0, x1, y1) areas of the type the ft band must leave free: every clock landing / reader-start band rectangle of the plan
    (kit OT_CLAND reserves them for their flops; t60 u_cland_monitor_0 had no legal site under band ft registers) and the exact
    internal-station banks."""
    out = []

    def walk(o, key=""):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(v, str(k))
        elif isinstance(o, list):
            if "rect" in key and len(o) == 4 and all(isinstance(v, (int, float)) for v in o):
                out.append(tuple(map(float, o)))
            else:
                for v in o:
                    walk(v, key)
    walk(t.get("clock") or {})
    import ft_spread
    out += [(x, y, x + cw, y + ch) for x, y, cw, ch in ft_spread.exact_station_sites(t)]
    return out


def band_type(P, tn, t, slots=None, pins=None, reach=REACH):
    """-> (slots with the banded ones carrying regs_um / bit_sites_um, ledger).  Off (cfg absent / falsy) = slots unchanged."""
    slots = list(t.get("ft_slots", []) or []) if slots is None else list(slots)
    cfg = t.get("ft_band")
    if not cfg:
        return slots, []
    from tools.die_trial.legal_sites import RowAllocator
    width = float(cfg.get("width_um", 40.0))
    reach = float(cfg.get("reach_um", reach))
    w, h = map(float, t["outline_um"])
    boxes = boxes_of(t)
    use = usable_sides(t, width, cfg.get("sides", SIDES), boxes)
    if pins is None:
        import ft_spread
        pins = ft_spread._pins(P, tn)
    want = cfg.get("slots")
    alloc = RowAllocator((MARGIN, MARGIN, w - MARGIN, h - MARGIN), blocked=boxes, cell_size=CELL, column_pitch=2.16, row_pitch=.27,
                         origin=(MARGIN, MARGIN))
    for r in reserved_rects(t):
        alloc.reserve_rectangle(r)
    for s in slots:                                   # sites the plan fixed for slots we do not band stay reserved
        if s.get("bit_sites_um") and (want is not None and s["name"] not in want):
            cw, ch = s.get("bit_site_cell_um") or CELL
            for st in s["bit_sites_um"]:
                for x, y in st:
                    alloc.reserve_rectangle((x, y, x + cw, y + ch))
    ledger, out = [], []
    done = {}
    for s in sorted(slots, key=lambda s: -int(s["width"])):
        name = s["name"]
        if int(s.get("stations", 1)) < 2 or (want is not None and name not in want):
            continue
        wd = int(s["width"]) + 1
        try:
            a = np.array([pins[(name + "_i", i)] for i in range(wd)], float)
            b = np.array([pins[(name + "_o", i)] for i in range(wd)], float)
        except KeyError as ex:
            ledger.append(dict(slot=name, form="kept", reason="pin missing %s" % (ex,)))
            continue
        RADIUS_SCALE[0] = 4.0 if cfg.get("allow_long_hops") else 1.0
        sites, led = band_slot(s, a, b, w, h, width, use, alloc, reach, bool(cfg.get("allow_long_hops")))
        led.update(slot=name, width=int(s["width"]), stations=int(led.get("stations_used", s["stations"])), usable=use)
        ledger.append(led)
        if sites is not None:
            done[name] = ([a.mean(axis=0).round(4).tolist()] + [np.asarray(q)[np.argmin(np.abs(np.asarray(q) - np.asarray(q).mean(axis=0)).sum(axis=1))].round(4).tolist() for q in sites],
                          [(q - np.array([CELL[0] / 2, CELL[1] / 2])).round(6).tolist() for q in sites])
    for s in slots:
        if s["name"] in done:
            regs, bs = done[s["name"]]
            s = dict(s, regs_um=regs, bit_site_cell_um=list(CELL), bit_sites_um=bs, stations=len(regs))
        out.append(s)
    return out, ledger


def grow_needed(t, width, sides=SIDES):
    """per side the outline growth (whole STEP multiples) that gives the core-free depth width + 2 margin"""
    fd = free_depth(t)
    need = width + 2 * MARGIN
    return {s: (0.0 if fd[s] >= need - 1e-6 else math.ceil((need - fd[s]) / STEP - 1e-9) * STEP) for s in SIDES if s in sides}


def grow(t, width, sides=SIDES):
    """leaf_grow the type so every requested side has the band depth, then set ft_band.  -> growth dict.  Cores keep their
    place relative to the pins: the band is cut into the free run next to the cores (xcut / ycut at the core edge)."""
    import leaf_grow as LG
    g = grow_needed(t, width, sides)
    bx = boxes_of(t)
    for s in "WE":
        if g.get(s):
            xc = min(b[0] for b in bx) if s == "W" else max(b[2] for b in bx) + 0.01
            t.update(LG.grow_row(t, g[s], xcut=xc))
    for s in "SN":
        if g.get(s):
            yc = min(b[1] for b in bx) if s == "S" else max(b[3] for b in bx) + 0.01
            t.update(LG.grow_row(t, 0.0, dy=g[s], ycut=yc))
    t["ft_band"] = dict(width_um=float(width), sides="".join(s for s in SIDES if s in sides))
    return g


def shift_need(t, width):
    """(dx, dy) core-block shift that gives the W and S sides the core-free band depth width + 2 margins (2.16 um lattice)."""
    fd = free_depth(t)
    need = width + 2 * MARGIN
    return tuple(0.0 if fd[s] >= need - 1e-6 else round(math.ceil((need - fd[s]) / 2.16 - 1e-9) * 2.16, 4) for s in "WS")


def shift_room(t):
    """(E, N) room for an in-place shift of the core block (leaf_grow.shift_row margin rule)."""
    import leaf_grow as LG
    W, H = t["outline_um"]
    tc = (t.get("clock") or {}).get("tap_clear_um")
    m = max(8.0, 8.64 if tc is None else float(tc))
    b = LG.core_boxes(t).values()
    return W - m - max(x[2] for x in b), H - m - max(x[3] for x in b)


def grow_outline(t, gx, gy):
    """outline grows gx on E and gy on N (cores keep their place; E / N face points follow the face)."""
    import leaf_grow as LG
    b = LG.core_boxes(t).values()
    LG.FT_MODE[0] = True
    return LG.grow_row(t, gx, gy, ycut=max(x[3] for x in b) + 0.01, xcut=max(x[2] for x in b) + 0.01)


def plan_row(raw, types_re, dx, width, sides=SIDES, reach=REACH, set_key=False, grow=False, allow_long_hops=False, skip_refused=False):
    """plan row (the probed A2 form): core block shifted +dx / +dy inside the outline (leaf_grow.shift_row: pins stay), then the ft
    slots written onto the band as explicit plan sites (any generator realises them; set_key also writes partition_types.<t>.ft_band).
    dx None = per type, both axes, from the W / S band need (shift_need); a number = x shift only.  grow: a type whose shift does not
    fit first grows its outline E / N by whole 8.64 um steps (die plan event: E / N face pins move).  Refuses (ValueError) a type where
    the shift does not fit (grow off) or any multi-station ft slot is left out of the band.  -> report; raw is edited only when every
    type passes."""
    import re, copy
    import leaf_grow as LG
    import schema as S
    done, rep, how = {}, {}, {}
    names = [tn for tn, t in raw["partition_types"].items() if re.search(types_re, tn) and t.get("ft_slots") and not t.get("hard")]
    if not names:
        raise ValueError("no ft type matches %r" % types_re)
    work = copy.deepcopy(raw)
    grown = []
    for tn in names:
        LG.FT_MODE[0] = True
        t = work["partition_types"][tn]
        sx, sy = shift_need(t, width) if dx is None else (dx, 0.0)
        g = [0.0, 0.0]
        if grow:
            room = shift_room(t)
            g = [0.0 if s <= r + 1e-9 else math.ceil((s - r) / STEP - 1e-9) * STEP for s, r in zip((sx, sy), room)]
            if any(g):
                t = grow_outline(t, *g)
                grown.append(tn)
                work["partition_types"][tn] = t
        base = t
        if sx or sy:
            t = LG.shift_row(base, sx, **({"dy": sy} if sy else {}))
            bad = [x for x in LG.check_rows(base, t, tn) if "RASTER" not in x and not (sy and "y moved without --dy" in x)]   # outline unchanged by the shift
            if bad:
                raise ValueError("%s: shift check %s" % (tn, "; ".join(bad)))
        else:
            t = copy.deepcopy(base)
        t["ft_band"] = dict(width_um=float(width), sides=sides, reach_um=float(reach), **({"allow_long_hops": True} if allow_long_hops else {}))
        work["partition_types"][tn] = t
        how[tn] = dict(dx_um=sx, dy_um=sy, grow_um=g, outline_um=t["outline_um"])
    if grown:
        for tn, (ng, mp) in LG.retap_plan(work, None, grown).items():
            how[tn]["retapped"] = len(mp)
    model = S.Plan(copy.deepcopy(work))
    for tn in names:
        try:
            slots, led = band_type(model, tn, model.types[tn])
        except ValueError as ex:
            if not skip_refused:
                raise
            rep[tn] = dict(refused=str(ex)[:300]); continue
        kept = [r for r in led if r["form"] != "band"]
        if kept and skip_refused:
            rep[tn] = dict(refused="%d slot(s) not banded: %s" % (len(kept), "; ".join("%s %s" % (r["slot"], r.get("reason")) for r in kept))[:400]); continue
        if kept:
            raise ValueError("%s: %d slot(s) not banded: %s" % (tn, len(kept), "; ".join("%s %s" % (r["slot"], r.get("reason")) for r in kept)))
        work["partition_types"][tn]["ft_slots"] = slots
        if not set_key:
            work["partition_types"][tn].pop("ft_band", None)
        done[tn] = work["partition_types"][tn]
        rep[tn] = dict(how[tn], ledger=led)
    raw["partition_types"].update(done)
    return rep


def added_tap_keys(P):
    """{'partition_types.<t>.clock.added_taps[name=<n>]'}: the plan keys row_gate COMPOSEDROP compares (a retap renumbers / drops added taps)."""
    return {"partition_types.%s.clock.added_taps[name=%s]" % (tn, e.get("name")) for tn, t in P.get("partition_types", {}).items()
            for e in ((t.get("clock") or {}).get("added_taps") or [])}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    g = sp.add_parser("grow")
    g.add_argument("plan"); g.add_argument("out")
    g.add_argument("--types", required=True); g.add_argument("--width", type=float, default=40.0)
    g.add_argument("--sides", default=SIDES); g.add_argument("--report")
    s = sp.add_parser("survey")
    s.add_argument("plan"); s.add_argument("--types", required=True); s.add_argument("--width", type=float, default=40.0)
    r = sp.add_parser("row")
    r.add_argument("plan"); r.add_argument("out"); r.add_argument("report")
    r.add_argument("--types", required=True); r.add_argument("--dx", type=float, help="x shift only; omit = per type x and y from the band need"); r.add_argument("--grow", action="store_true")
    r.add_argument("--width", type=float, default=60.0); r.add_argument("--sides", default=SIDES); r.add_argument("--reach", type=float, default=REACH); r.add_argument("--set-key", action="store_true"); r.add_argument("--skip-refused", action="store_true", help="a type the band cannot place keeps its plan form (report refused) instead of failing the row"); r.add_argument("--allow-long-hops", action="store_true", help="hop budget advisory: add stations (cycles) until every hop fits")
    a = ap.parse_args(argv)
    import re
    P = json.load(open(a.plan))
    if a.cmd == "row":
        before = added_tap_keys(P)
        rep = plan_row(P, a.types, a.dx, a.width, a.sides, a.reach, a.set_key, a.grow, a.allow_long_hops, a.skip_refused)
        Path(a.out).write_text(json.dumps(P, separators=(",", ":")))
        Path(a.report).write_text(json.dumps(dict(rep, intended_drops=sorted(before - added_tap_keys(P))), indent=1) + "\n")
        print({k: len(v.get("ledger", [])) for k, v in rep.items()}); print("REFUSED", {k: v["refused"] for k, v in rep.items() if "refused" in v})
        return
    rep = {}
    for tn, t in sorted(P["partition_types"].items()):
        if not re.search(a.types, tn) or t.get("hard"):
            continue
        if a.cmd == "survey":
            rep[tn] = dict(outline=t["outline_um"], free=free_depth(t), grow=grow_needed(t, a.width), ft_slots=len(t.get("ft_slots") or []))
        else:
            rep[tn] = dict(grown=grow(t, a.width, a.sides), outline=t["outline_um"])
    if a.cmd == "grow":
        json.dump(P, open(a.out, "w"), indent=1)
    if getattr(a, "report", None):
        json.dump(rep, open(a.report, "w"), indent=1)
    print(json.dumps(rep, indent=1)[:4000])


if __name__ == "__main__":
    main()
